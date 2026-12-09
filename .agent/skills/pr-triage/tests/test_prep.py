"""用临时 Git 仓库验证准备脚本；不访问或修改真实 GitHub PR。"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'prep-fork-pr.sh'


class PrepTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.git('init', '-b', 'main')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.org')
        self.file = self.repo / 'README.md'
        self.file.write_text('base\n')
        self.git('add', '.')
        self.git('commit', '-m', 'base')
        self.git('checkout', '-b', 'feature')
        self.file.write_text('feature\n')
        self.git('commit', '-am', 'feature')
        self.head = self.git('rev-parse', 'HEAD').stdout.strip()
        self.git('checkout', 'main')
        self.file.write_text('main changed\n')
        self.git('commit', '-am', 'main')
        self.remote = self.root / 'remote.git'
        self.git('clone', '--bare', str(self.repo), str(self.remote))
        self.git('--git-dir', str(self.remote), 'update-ref', 'refs/pull/7/head', self.head)
        # origin 故意与 --repo 不同；显式 URL 通过 Git 配置映射到本地 bare 仓库。
        self.git('remote', 'add', 'origin', '/does-not-exist')
        binary = self.root / 'bin'
        binary.mkdir()
        gh = binary / 'gh'
        gh.write_text('#!/bin/sh\nif [ "$1" = auth ]; then exit 0; fi\ncat "$PR_FIXTURE"\n')
        gh.chmod(0o755)
        fixture = self.root / 'pr.json'
        fixture.write_text(json.dumps(dict(number=7, title='Entry', state='OPEN',
            headRefName='feature', headRefOid=self.head, baseRefName='main',
            isCrossRepository=True, maintainerCanModify=True, mergeable='CONFLICTING',
            mergeStateStatus='DIRTY', headRepositoryOwner={'login': 'author'},
            headRepository={'name': 'repo'})))
        self.env = dict(os.environ, PATH=f'{binary}:{os.environ["PATH"]}',
            PR_FIXTURE=str(fixture), GIT_CONFIG_COUNT='1',
            GIT_CONFIG_KEY_0=f'url.{self.remote}.insteadOf',
            GIT_CONFIG_VALUE_0='https://github.com/owner/repo.git')

    def git(self, *args, check=True):
        return subprocess.run(['git', *args], cwd=self.repo, capture_output=True,
                              text=True, check=check)

    def prep(self, *args):
        return subprocess.run(['bash', str(SCRIPT), '7', '--repo', 'owner/repo', *args],
                              cwd=self.repo, env=self.env, capture_output=True, text=True)

    def test_existing_branch_is_preserved(self):
        self.git('branch', 'pr-prep/7')
        original = self.git('rev-parse', 'pr-prep/7').stdout
        result = self.prep()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(self.git('rev-parse', 'pr-prep/7').stdout, original)
        self.assertEqual(self.git('branch', '--show-current').stdout.strip(), 'main')

    def test_conflict_then_abort_keeps_branch(self):
        result = self.prep()
        self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
        self.assertEqual(self.git('branch', '--show-current').stdout.strip(), 'pr-prep/7')
        self.assertEqual(self.prep('--abort').returncode, 0)
        self.assertEqual(self.git('rev-parse', 'HEAD').stdout.strip(), self.head)
        self.assertEqual(self.git('branch', '--show-current').stdout.strip(), 'pr-prep/7')
        self.assertNotEqual(self.git('rev-parse', '-q', '--verify', 'MERGE_HEAD', check=False).returncode, 0)

    def test_abort_does_not_touch_unrelated_merge(self):
        self.assertNotEqual(self.git('merge', 'feature', check=False).returncode, 0)
        merge_head = self.git('rev-parse', 'MERGE_HEAD').stdout
        self.assertEqual(self.prep('--abort').returncode, 1)
        self.assertEqual(self.git('rev-parse', 'MERGE_HEAD').stdout, merge_head)

    def test_ready_branch_prints_exact_head_destination(self):
        ancestor = self.git('rev-parse', 'feature^').stdout.strip()
        self.git('--git-dir', str(self.remote), 'update-ref', 'refs/heads/main', ancestor)
        result = self.prep()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('https://github.com/author/repo.git', result.stdout)
        self.assertIn('pr-prep/7:refs/heads/feature', result.stdout)
        self.assertEqual(self.git('rev-parse', 'HEAD').stdout.strip(), self.head)

    def test_status_is_read_only(self):
        self.assertEqual(self.prep('--status').returncode, 0)
        self.assertEqual(self.git('branch', '--show-current').stdout.strip(), 'main')
        self.assertNotEqual(self.git('show-ref', '--verify', 'refs/heads/pr-prep/7', check=False).returncode, 0)


if __name__ == '__main__':
    unittest.main()
