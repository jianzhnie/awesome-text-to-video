"""离线回归：扫描失败、网络不确定性、覆盖范围与单 PR 选择。"""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    'scan_prs', Path(__file__).resolve().parents[1] / 'scripts' / 'scan_prs.py')
scan = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(scan)


def sample():
    return dict(number=99, title='Entry', author={'login': 'author'}, isDraft=False,
                mergeable='MERGEABLE', mergeStateStatus='CLEAN', isCrossRepository=True,
                maintainerCanModify=True, headRepositoryOwner={'login': 'author'},
                headRepository={'name': 'repo'}, headRefName='entry', headRefOid='abc', state='OPEN')


class ScanTests(unittest.TestCase):
    def test_network_uncertainty_is_not_dead(self):
        for code, exit_code, verdict in [('000', 28, 'unknown'), ('200', 18, 'unknown'),
                                         ('403', 0, 'soft'), ('429', 0, 'soft'),
                                         ('503', 0, 'unknown'), ('404', 0, 'dead'),
                                         ('200', 0, 'ok')]:
            with self.subTest(code=code, exit_code=exit_code), patch.object(
                    scan.subprocess, 'run', return_value=subprocess.CompletedProcess([], exit_code, code, '')):
                self.assertEqual(scan.check_url('https://example.org')[0], verdict)

    def test_read_failure_survives_json_and_exit_status(self):
        def read(cmd):
            if 'list' in cmd:
                return json.dumps([sample()])
            raise RuntimeError('API unavailable')
        output = io.StringIO()
        with patch.object(scan, 'run', side_effect=read), patch('sys.argv', [
                'scan', '--repo', 'owner/repo', '--json']), contextlib.redirect_stdout(output):
            self.assertEqual(scan.main(), 1)
        self.assertIn('API unavailable', json.loads(output.getvalue())[0]['errors'])

    def test_binary_or_renamed_source_cannot_hide_in_doc_diff(self):
        with patch.object(scan, 'run', side_effect=['+new documentation', 'README.md\nimage.bin\nrun.py\n']):
            result = scan.scan_pr('owner/repo', sample(), False)
        self.assertEqual(result['non_doc_files'], ['image.bin', 'run.py'])
        self.assertFalse(result['link_check_performed'])

    def test_skip_or_unknown_never_counts_as_clean(self):
        for unknown, skip in [(False, True), (True, False)]:
            pr = sample()
            if unknown:
                pr['mergeable'] = 'UNKNOWN'
            output = io.StringIO()
            with patch.object(scan, 'run', side_effect=[json.dumps([pr]), '+text', 'README.md']), \
                    patch('sys.argv', ['scan', '--repo', 'owner/repo'] + (['--no-link-check'] if skip else [])), \
                    contextlib.redirect_stdout(output):
                self.assertEqual(scan.main(), 0)
            self.assertIn('0/1', output.getvalue())

    def test_single_pr_uses_view_instead_of_limited_list(self):
        output = io.StringIO()
        with patch.object(scan, 'run', side_effect=[json.dumps(sample()), '+text', 'README.md']) as run, \
                patch('sys.argv', ['scan', '--repo', 'owner/repo', '--pr', '99', '--limit', '1', '--json']), \
                contextlib.redirect_stdout(output):
            self.assertEqual(scan.main(), 0)
        self.assertEqual(run.call_args_list[0].args[0][1:4], ['pr', 'view', '99'])
        self.assertEqual(json.loads(output.getvalue())[0]['head_sha'], 'abc')

    def test_empty_json_is_valid(self):
        output = io.StringIO()
        with patch.object(scan, 'run', return_value='[]'), patch('sys.argv', [
                'scan', '--repo', 'owner/repo', '--json']), contextlib.redirect_stdout(output):
            self.assertEqual(scan.main(), 0)
        self.assertEqual(json.loads(output.getvalue()), [])

    def test_tracking_removal_preserves_real_query_and_fragment(self):
        self.assertEqual(scan.strip_tracking(
            'https://example.org?a=1&utm_source=list&%72ef=x#install'),
            'https://example.org?a=1#install')


if __name__ == '__main__':
    unittest.main()
