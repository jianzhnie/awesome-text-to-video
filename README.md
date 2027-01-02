<div align="center">

![Text-to-Video Banner](https://images.unsplash.com/photo-1485846234645-a62644f84728?w=1200&auto=format&fit=crop)

# Awesome-Text-To-Video [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated, visually-organized list of **Text-to-Video (T2V)** products, open-source models, research papers, datasets, and benchmarks.

</div>

---

## Table of Contents

- [What's New](#whats-new)
- [Commercial Text-to-Video Products](#commercial-text-to-video-products)
  - [Generative Text-to-Video Models](#generative-text-to-video-models)
  - [AI Avatar / Presenter Tools](#ai-avatar--presenter-tools)
  - [All-in-One Creative Platforms](#all-in-one-creative-platforms)
  - [Discontinued / Historical](#discontinued--historical)
  - [Featured Product Cards](#featured-product-cards)
  - [Related Tools](#related-tools)
  - [How to Choose](#how-to-choose)
- [Open-Source Models & Toolkits](#open-source-models--toolkits)
  - [Quick Start](#quick-start)
- [Research Papers](#research-papers)
  - [2026](#2026)
  - [2025](#2025)
  - [2024](#2024)
  - [2023](#2023)
  - [2022](#2022)
  - [Before 2021](#before-2021)
- [Datasets & Benchmarks](#datasets--benchmarks)
- [Contributing](#contributing)
- [License](#license)
- [References](#references)

---

## What's New

> **2026 Update**: The T2V landscape has shifted dramatically. OpenAI discontinued the consumer Sora app in early 2026, while open-source models (Wan 2.2, HunyuanVideo 1.5, LTX-2.3) and commercial alternatives (Runway Gen-4.5, Seedance 2.0, Kling 3.0, Veo 3.1) now dominate.
>
> *Data collected as of June 2026. Prices, features, and availability change quickly — always check the official website before making a decision.*

Key trends:
- **Native 4K** and synchronized audio are becoming standard.
- **Open-source models** now rival closed commercial systems.
- **Multi-shot storytelling** and character consistency are the new battlegrounds.
- **Inference acceleration** (sliding tile attention, token carving, caching) makes local generation feasible.

---

## Commercial Text-to-Video Products

### Closed-Source Platforms

#### Generative Text-to-Video Models

| Product | Maker | Best For | Max Output | Highlights | Link |
|---------|-------|----------|------------|------------|------|
| 🎬 **Runway Gen-4 / Gen-4.5** | RunwayML | Professional creators | 1080p (4K upscale) | `@reference` consistency, world-class physics, Aleph editing | [runwayml.com](https://runwayml.com) |
| 🐉 **Kling VIDEO 3.0** | Kuaishou | Native-audio / multi-shot workflows | Official product guide: 3–15 s | Earlier model with published documentation; current account availability not verified | [3.0 guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide) |
| 🐉 **Kling 4.0 (standard)** | Kuaishou | Multimodal-reference / keyframe workflows | Official product guide: 720p / 1080p / 4K, 3–30 s | Up to 10 keyframes; separate Flash mode supports 720p, 3–20 s. Specifications follow the product guides; model access varies by account and region | [4.0 guide](https://kling.ai/quickstart/kling-4-model-user-guide) · [MCP/CLI guide](https://kling.ai/app/mcp/guide) |
| 🔍 **Veo 3 / Veo 3.1** | Google DeepMind | 4K broadcast production | Native 4K | Scene extension, native audio + lip-sync | [deepmind.google](https://deepmind.google/technologies/veo/) |
| 🌱 **Seedance 2.0** | ByteDance | Multi-shot storytelling | 2K, 60 s multi-shot | 12 mixed inputs, native audio-video joint gen | [seedance.tv](https://www.seedance.tv) |
| ✨ **Luma Dream Machine** | Luma AI | Action / sports / physics | 4K | Realistic motion blur, fluid dynamics | [lumalabs.ai](https://lumalabs.ai) |
| 🎭 **Pika 2.5 / 3.0** | Pika Labs | Social / stylized content | 2K | Fast, cheap, strong style transfer | [pika.art](https://pika.art) |
| 🌀 **Hailuo AI** | MiniMax | Realistic humans / prompt adherence | 1080p, 10 s | Strong physical realism, #1 in China | [hailuoai.video](https://hailuoai.video) |
| 🌀 **MiniMax H3 (Third-Party)** | MiniMax3.org (independent) | Cinematic text/image/video/audio-reference generation | 2K | 768p/2K output and native audio; third-party platform, not an official MiniMax product | [minimax3.org](https://minimax3.org) |
| 🎬 **PixVerse V6** | PixVerse | Anime / stylized content | 1080p, 15 s | Character consistency engine, 20+ camera controls, native audio | [pixverse.ai](https://pixverse.ai/) |
| 🎥 **Vidu Q1/Q2** | Shengshu / Tsinghua | Highly consistent T2V | 1080p, 16 s | U-ViT backbone, subject consistency, 1080p generation | [vidu.com](https://www.vidu.com/) |
| 🔬 **Lumiere** | Google DeepMind | Research T2V / I2V / editing | 720p | Space-time U-Net, single-pass temporal generation | [lumiere-video.github.io](https://lumiere-video.github.io/) |
| 🎞️ **Seele TV** | Seele AI | Cinematic sequence workflows | Varies by selected model | Visual references, shot-level camera direction, and continuity-oriented video creation | [seele.tv](https://seele.tv) |
| 🎬 **Framera Odyssey 1 Ultra** | Framera AI | Finished one-minute films from one prompt | 1080p, 5–60 s | Writes multi-shot scenes, keeps characters consistent, native dialogue, sound and music, text-to-video and image-to-video API | [framera.ai](https://framera.ai) |

#### AI Avatar / Presenter Tools

| Product | Maker | Best For | Max Output | Highlights | Link |
|---------|-------|----------|------------|------------|------|
| 🧑‍💼 **Synthesia** | Synthesia | Corporate training / avatars | 1080p | 100+ avatars, 130+ languages | [synthesia.io](https://www.synthesia.io) |
| 🎤 **DeepBrain AI** | DeepBrain AI | Hyper-realistic avatars | 1080p | PPT-to-video, chroma key, native AI anchors | [deepbrain.io](https://www.deepbrain.io) |
| 🎥 **HeyGen** | HeyGen | AI avatars / translation | 1080p | 100+ avatars, multilingual voice clone, video translation | [heygen.com](https://www.heygen.com/) |
| 🏢 **Colossyan** | Colossyan | Corporate training / e-learning | 1080p | SCORM export, branching quizzes, dual-avatar scenes | [colossyan.com](https://www.colossyan.com/) |
| ⚡ **Elai.io** | Elai | Document-to-video automation | 1080p | URL/PPTX-to-video, 100+ languages, ~1.5 min rendering | [elai.io](https://elai.io/) |
| 🖼️ **D-ID** | D-ID | Talking photos / short outreach | 1080p | Animate any photo, live streaming API, cheapest entry | [d-id.com](https://www.d-id.com/) |
| 🗣️ **TalkPix** | TalkPix | Talking photos / pay-as-you-go | 1080p | Photo + script or own audio to lip-synced video, pets & objects, REST API + MCP, one-time credit packs (no subscription) | [talkpix.ai](https://www.talkpix.ai/) |
| 📺 **Hour One** | Hour One | Enterprise presentations | 1080p | Broadcast-ready virtual presenters, clean UI | [hourone.ai](https://hourone.ai/) |
| 🧑‍🏫 **Vidnoz AI** | Vidnoz | Budget avatar videos / training | 1080p | Cheap avatar generation, multilingual voiceovers | [vidnoz.com](https://www.vidnoz.com/) |
| 🎨 **Steve.AI** | Steve.AI | Animated explainer videos | 4K | Multiple animation styles, character library | [steve.ai](https://www.steve.ai/) |

#### All-in-One Creative Platforms

| Product | Maker | Best For | Max Output | Highlights | Link |
|---------|-------|----------|------------|------------|------|
| 🛠️ **Krea AI** | Krea | Model-agnostic access | Varies | Unified UI for Kling, Hailuo, Luma, Runway, Pika | [krea.ai](https://www.krea.ai) |
| 🌀 **Morphic / Morph Studio** | Morph Studio | All-in-one creative platform | Varies | 15+ models, canvas editing, custom model training | [morphic.com](https://www.morphic.com/) |
| ✂️ **InVideo AI** | InVideo | Social media / marketing | 1080p | 5000+ templates, AI script-to-video workflow | [invideo.io](https://invideo.io/) |
| 🎬 **YumCut** | YumCut | Self-hosted vertical shorts | 9:16 | Script, voice, visuals, captions, and automation API | [yumcut.com](https://yumcut.com/) · [GitHub](https://github.com/IgorShadurin/app.yumcut.com) |
| 🎩 **Magic Hour** | Magic Hour | Multi-format creative suite | 1080p | Face swap, talking photos, headshots, clothes swapper | [magichour.ai](https://magichour.ai/) |
| 🛒 **Creatify** | Creatify | UGC-style ad generation | 1080p | E-commerce focused, ad performance tracking | [creatify.ai](https://creatify.ai/) |
| **JenVid** | JenVid | AI image, video and lip sync studio/API | Varies by model | Seedance, Kling and Wan; prepaid credits, exact price before generation; MCP server + developer API | [jenvid.com](https://jenvid.com)  |
| **Nolyn** | Nolyn | TikTok product video ads | Unspecified | Remakes a reference TikTok with the seller’s product | [Product video generator](https://www.nolyn.ai/ai-product-video-generator) |
| 🎞️ **Vivideo** | Vivideo | Model-agnostic short-video creation | Varies | Unified access to multiple T2V/I2V models, synced audio, text- and image-to-video | [vivideo.ai](https://vivideo.ai) |
| 🎞️ **cv.cm/v (Cloud Clipboard AI Studio)** | Cloud Clipboard | Seedance-based video workflows | Varies | Queue-free Seedance 2.0, image generation, canvas, and short-drama agent | [cv.cm/v](https://cv.cm/v) |
| 🎞️ **Pixo** | Pixo | Story-driven / storyboard-to-film | Varies | Story idea → storyboard → scene-by-scene generation → finished video, agent-assisted editing | [pixo.video](https://pixo.video/) |
| 📣 **Advibly** | Advibly | On-brand ad creative (UGC / image / video) | Varies | Brand + product context drives generation; UGC and talking-actor ads, carousels, voiceover and music; agent-native via MCP | [advibly.com](https://advibly.com) |
| 📝 **videos.social** | videos.social | Content marketers / faceless drafts | Varies | Editable draft from blogs, PDFs, and prompts (script, scenes, voiceover); 1 free render; 1 credit = 1 render | [videos.social](https://videos.social/) |
| 📅 **Unsora** | Shipped Studio | Generating and scheduling social media content | Varies | Video via Kling, Veo 3.1, and Seedance 2.0, plus images, talking avatars, music, and voiceovers; schedules posts to YouTube, TikTok, Instagram, and other platforms; REST API, MCP server, and CLI | [tryunsora.com](https://tryunsora.com) · [GitHub](https://github.com/Shipped-Studio/unsora) |
| 📱 **MakeAIVideo** | MakeAIVideo | Short-form social video (TikTok / Reels / Shorts) | Varies | Prompt, script or photo to finished video: script, AI or stock scenes, AI voiceover in 24 languages, captions and music; posts to social platforms; agent-native via MCP | [makeaivideo.ai](https://makeaivideo.ai/) · [MCP server](https://github.com/makeaivideo-ai/mcp) |
| 🎭 **Katechon Arc** | Katechon | AI short dramas / video ads | Varies | Idea, script, novel, or product brief → characters, storyboards, video, and voice in one agent-guided studio; remote MCP server | [arc.katechon.technology](https://arc.katechon.technology) |
| 🎯 **aiMakeVideo** | aiMakeVideo | One-photo short-form video | Varies | Text/image-to-video plus image tools in one studio; 10 trend templates turn one photo into a 15 s 9:16 clip without a prompt; 9 UI languages | [aimakevideo.com](https://aimakevideo.com) |
| 🛍️ **Mutator** | Bitnook | Product videos for TikTok and Instagram | Varies | Starts from a product photo, a website or an app screenshot; short videos, photo slideshows and product photos; schedules to your own TikTok and Instagram; MCP server for agents | [mutator.app](https://mutator.app/) |
| **Sora2 Hub (Third-Party)** | Sora2 Hub (independent platform) | Multi-model video and image generation | Varies | Text-to-video and image-to-video with a shared credit balance; third-party platform, not an official OpenAI product | [sora2hub.org](https://sora2hub.org/) |
| **GrokVideo Studio (Third-Party)** | Grok Video Generator (independent) | Text-to-video and image-to-video | Varies | Uses the Grok Imagine API; 20 trial credits for new accounts; independent platform, not affiliated with or endorsed by xAI or X | [grokvideogenerator.dev](https://grokvideogenerator.dev/) |
| **PromptImage** | PromptImage | AI image and video creation | Varies | Multi-model image generation, text-to-video workspace, and a prompt library | [promptimage.cloud](https://promptimage.cloud/) |
| 🕺 **Pixwit** | Pixwit | Photo-to-video / meme dance effects | Varies | Freemium AI photo-to-video and meme dance effects; templates like Tiptoeing in My Jordans and Dime Dime Baby | [pixwit.ai](https://pixwit.ai) |
| 🥋 **PixelDojo** | PixelDojo | AI image and video studio / AI director for ads and short films | Varies | 80+ image and video models, plus Sensei, an AI director that makes full ads and short films; freemium | [pixeldojo.ai](https://pixeldojo.ai) |
| 📢 **pitchboom.io** | pitchboom | Motion-design video ads from a product URL or brief | 1080p (4K on eligible plans), up to 120 s | Script, editable storyboard, voice-over in 34 languages and a generated music bed; 16:9, 9:16, 1:1, 4:5 and 3:4, each recomposed rather than cropped; Free credits at sign-up, then paid plans from €30/month | [pitchboom.io](https://pitchboom.io) |
| 🧬 **RefVid** | RefVid | Consistent product / character video | 1080p, 30 s | Save a product or character once from 1–10 photos, then generate clips on Kling 4, Seedance 2.5 or Kling 3.0 Omni that keep the same label, face and outfit; up to 3 subjects per shot; free credits on sign-up | [refvid.com](https://refvid.com) |
| **H3 MiniMax (Third-Party)** | H3 MiniMax (independent) | Text-to-video and image-to-video with the MiniMax H3 model | 768P or 2K, 4–15 s | Independent web app for the MiniMax H3 video model: text-to-video and image-to-video clips of 4–15 seconds at 768P or 2K; free trial credits; not an official MiniMax product | [h3minimax.com](https://h3minimax.com/) |
| 🎞️ **Ideoy** | Ideoy | Photo-to-video meme templates | Varies by template | Turns a photo into short vertical meme videos using preset trend templates | [ideoy.ai](https://ideoy.ai) |
| **Ozil Goal AI (Third-Party)** | Ozil Goal AI (independent) | Photo-to-video football template | 14 s, vertical | Turns one photo into a goal-inspired clip; independent fan tool, not affiliated with Mesut Özil or any club, league, or competition | [ozilgoalaivideo.org](https://ozilgoalaivideo.org/) |
| 🧰 **NanoMaker AI Video** | NanoMaker | Browser text-to-video and image-to-video | Varies | Multi-model video studio (incl. Seedance); start from a prompt or photo under one subscription | [nanomaker.im/video](https://nanomaker.im/video/) |
| 🦗 **Cicadas.ai** | Cicadas.ai | Shorts/UGC multi-model compare | Varies | One credit balance across Kling, Veo, Seedance, Wan, Hailuo; price shown before each generate | [cicadas.ai](https://cicadas.ai) |
| 🎬 **Seedance Now (Third-Party)** | Seedance Now (independent) | Multi-model text-to-video and image-to-video | 1080p, up to 30 s | Seedance 2.5, Kling 4.0 and Wan 3.0 in one browser studio; no watermark; Free signup credits subject to current offer; independent platform, not affiliated with ByteDance | [seedancenow.com](https://seedancenow.com) |
| 🎥 **Cyanvid** | Cyanvid | Creators / marketers | Varies | Text/image-to-video with clear credit quotes before generate; multi-model studio | [cyanvid.com](https://cyanvid.com/) |
| **Vidney** | Vidney | Pet videos / family photo editing | Varies by model | Text/image-to-video and image editing in one browser workspace; one-time signup credits, paid plans | [vidney.ai](https://vidney.ai/) |
| 🎬 **ReelAI** | ReelAI | Short-form photo-to-video | Varies | Creates short AI videos from photos using ready-to-use templates; paid subscriptions | [tryreelai.com](https://tryreelai.com/) |
| 📋 **Shotboard** | Shotboard | Ad research and ad creative on Mac | Varies | Mac app (macOS 14+, Apple Silicon): Meta/TikTok ad search and script extraction from TikTok/YouTube/Instagram links, then images, video and voice with 100 media models (Veo 3.1, Sora 2, Kling, Seedance, ElevenLabs); bring your Claude or ChatGPT subscription and your own provider keys, no markup; freemium | [getshotboard.com](https://getshotboard.com) |
| 🎭 **Twistavo** | AZERIA IT | Character swap in real videos | Varies | Replaces a person in a real video using 1 to 4 photos; runs in the browser; paid plans; 1 free image or 1 free video after signup, no card, while the day's free videos last | [twistavo.com](https://twistavo.com) |
| 🎬 **Pavo AI** | Pavo | Short drama / social-clip stories | Varies by plan | AI video generator with text-to-video and image-to-video, scene-to-shot planning and a reusable cast so characters stay consistent across clips; free tier | [pavoai.app](https://pavoai.app/) |
| **MemeVibe** | MemeVibe | Photo-to-video meme templates | Varies by template | Create short dance, pet, holiday, or two-person clips from one or two photos | [memevibe.ai](https://memevibe.ai/) |
| 🪄 **SeedVideo AI (Third-Party)** | Seeddance.io (independent) | Multi-model text-to-video and image-to-video | Varies by model | Seedance 2.5 / 2.0, Kling 4.0, Veo 3.1 and MiniMax H3 for video, plus Seedream 5.5 and GPT Image 2.6 for images, in one browser workspace with a Canvas; free credits for new users; independent platform, not affiliated with ByteDance | [seeddance.io](https://www.seeddance.io) |
| 📣 **Starpop** | Starpop | UGC, static and video ad generation | Varies | Researches customer language and winning ads, then generates UGC, static and video ads for e-commerce, apps and SaaS; also available via MCP | [starpop.ai](https://starpop.ai) |
| 🕺 **Angry Dance** | Angry Dance | Single-photo dance & 2-step meme studio | Varies by model | Text/image-to-video workspace with Kling 2.5 Turbo, Muse Video and Nano Banana 2, plus photo-to-video dance and restyle presets; one-time credit packs, upfront credit quotes and refunds on failed generations | [angrydance.com](https://angrydance.com) · [Prompts](https://github.com/siuserxiaowei/ai-photo-to-video-prompt-recipes) |
| 📣 **Hermoso** | Hermoso | Image and video ads made from your AI agent | Varies | Claude, ChatGPT, Cursor and other agents use it over MCP, CLI or API to research competitors' ads, make image and video ads, and post and schedule them to social channels; free plan | [hermoso.ai](https://hermoso.ai/) |
| ✨ **Yovid** | Yovid | Free AI video generator with multiple models | Varies by model, up to 4K | AI video generator and AI image generator in one workspace: Seedance 2.5 / 2.0, Kling 4.0, Veo 3.1, Sora 2, MiniMax H3 / Hailuo 2.3 and Wan 3.0 for text-to-video, image-to-video and video-to-video, plus GPT Image 2.6, Seedream 5.5 and Nano Banana for images, under one credit balance; AI Canvas; one free clip with no sign-up, then free credits for new accounts | [yovid.ai](https://yovid.ai) |
| 🎬 **ClickPop** | ClickPop | AI filmmaking with a consistent cast | Varies by model | AI directing for scripts, shots, editing and scoring; consistent-character workflows and shot-level camera, lens and movement controls | [clickpop.ai](https://clickpop.ai) |
| 🐾 **Talking Pet App** | Talking Pet App | Talking or singing pet videos from one photo | 720p, up to 30 s | Upload a pet photo, then type the words, record or upload audio, or pick a song; the mouth is lip-synced to the sound; optional 9:16, no watermark; paid, from $4.99 per video, no free tier | [talkingpetapp.com](https://talkingpetapp.com/) |
| 🎭 **Dawnwood** | Dawnwood | AI vertical short drama series | 1080p, 9:16 | Novel, script or idea to a series: cast locked once, storyboarded shot groups, finished episodes with voices and music and the same characters across episodes; dubbing into 16 languages; remote MCP server and CLI; 250 free credits, no card | [dawnwood.ai](https://dawnwood.ai/) |
| 🛍️ **TinTin Video Ads** | TinTin | Product video ads for e-commerce sellers | 720p, 9:16, 10 or 15 s | 1 to 4 product photos to a vertical ad with a person on camera and lip-synced dialogue (English, Mandarin, Spanish); UGC selfie demo and mini-drama reversal formats; product kept true to the photos; editable AI storyboard; MP4 plus SRT captions; first ad free as a 5 s 480p watermarked preview | [tintin-x.com/video-ads](https://tintin-x.com/video-ads) |
| 💬 **Kleo AI** | Kleo AI | Creating video, pictures, voice and music by chat | 1080p clips (5–15 s); narrated films up to 5 min in 4K | Describe the shot in chat and Kleo proposes the model (Seedance 2.5, Kling 4.0, Wan 3.0, Nano Banana Pro) and settings with the exact credit price before anything runs; remote MCP server for Claude, ChatGPT and Cursor; free starter credits where available, then packs from EUR 5 | [kleooai.com](https://kleooai.com) |
| 🎭 **Imagera** | Imagera | Consistent characters across shots | Varies | Saved Character IDs keep one face or product identical across clips, AI Director plans multi-shot videos, many T2V/I2V models plus voice and music in one studio (paid) | [imagera.ai](https://imagera.ai) |
| **AlphaDrama** | AlphaDrama | AI vertical short drama series | 9:16 | Story or script to a vertical short drama series with the same locked characters across episodes; one-click Autopilot; 9 native languages; Seedance 2.5 30 s for $2.50-$3.33; plans from $19/mo (checked Dec 2026) | [getalphadrama.com](https://www.getalphadrama.com) |
| 🎥 **HappyWan Studio (Third-Party)** | HappyWan Studio (independent) | HappyWan text-to-video, image-to-video and video editing in the browser | 1080p, up to 45 s with audio | Runs the HappyWan model: start from text, a first or last frame, or up to 50 images, 10 videos and 10 audio clips as references; edit an uploaded clip or extend it forward or backward; the Generate button shows the exact price in credits, pay per video, no subscription; every example lists its prompt, credits and generation time; independent site, not affiliated with Alibaba | [happywan.stream](https://www.happywan.stream/) |
| 🎬 **Movoa** | Movoa | Text/image/script-to-video with native sound | Varies by model | MiniMax H3, Seedance 2.5 and Veo 3.1 Fast in one workspace, plus hosted Remote MCP; first clip free without sign-up. Paid plans include MiniMax H3 with no monthly clip cap (relaxed queue after the daily full-speed allowance); Seedance and Veo use separate fast credits | [movoa.ai](https://movoa.ai/video/script-to-video-ai) |
| 🎞️ **ImageToVideo** | ImageToVideo | Multi-model image-to-video & motion presets | 1080p, 9:16 & 16:9 | Live Kling 4.0 Flash, Veo 3.1, Seedance 2.5, and Grok 1.5 image-to-video with motion presets, a free 4s audio preview, and permanent packs from $4.90 (45 credits, no subscription) | [image-to-video.im](https://image-to-video.im/kling-4-5-alternative) |
| 🎭 **ActLike AI** | ActLike AI | Putting yourself into a trend clip from one photo | 480p / 720p; 1080p on web | Replaces the person in a trend clip or your own short video with a character from one photo; keeps the original motion, camera and sound; web studio plus iOS/Android apps; consent required for any face used; paid one-time web credit packs from $3.49, failed videos refunded | [actlikeai.video](https://actlikeai.video) |
| 🎙️ **SpokesX** | SpokesX | AI spokesperson & brand marketing videos | Varies by model | Brand spaces and reusable AIGC actors with consistent faces and voices; actor-led spokesperson videos from a script plus prompt-based video/image creation (Seedance, Veo, Nano Banana 2) with exact credit quotes before generation, pre-publish review, and local MP4 download; Starter at $49 billed monthly (10,000 credits/month; no free video generation), plus free no-login credit and script-timing calculators | [spokesx.com](https://www.spokesx.com/) · [Free Tools](https://www.spokesx.com/tools) |
| 🎬 **ViralMint** | ViralMint | Short videos from an idea, script or song | Varies by model | An AI director plans the shots, then renders with voiceover, word-by-word captions and music; price shown before each paid step; prepaid balance from $5, no subscription, small free daily allowance; also works from AI agents via MCP | [viralmint.net](https://viralmint.net/) · [GitHub (open-source edition)](https://github.com/openclaw-easy/ViralMint) |
| **GenMagic** | O-mega Enterprise, Inc. | Multi-model studio and unified API | Varies by model | Access 460+ video, image, voice, and music models pay-as-you-go from $5 with no monthly subscription ($0.50 free starter credit; failed renders refunded), including Muse Video 2, Seedance 2.6, Wan 3.0, HappyWan, Veo 3.1, Kling 4.5, Mischief 2, Nano Banana 3, and GPT Image 2.6. Includes an OpenAI-compatible REST API and remote MCP server. | [genmagic.co](https://genmagic.co) · [Where to Use](https://genmagic.co/where-to-use) · [Developers](https://genmagic.co/developers) |
| 🧩 **Viralio** | Viralio | Multi-model generation and short-form editing | Varies by model | Generate video, images and voice on one credit balance with costs shown upfront. Turn long videos into vertical clips with animated captions, or generate images and video from Claude via MCP. New accounts get 10 free credits without a card. | [viralio.ro](https://viralio.ro/en/) · [Claude connector](https://viralio.ro/en/claude) |
| **Everygen** | Everygen | Multi-model AI video and image generation | Varies by model | Seedance, Kling, Gemini Omni, MiniMax, Grok Imagine and Wan for video, plus Nano Banana, GPT Image and Seedream for images, in one account with per-model prices published; remote MCP server for Claude and ChatGPT; no free plan, Starter from $9/month billed annually | [everygen.ai](https://everygen.ai/) · [MCP server](https://everygen.ai/ai-video-mcp) |
| 🎬 **Mind Forge AI** | Mind Forge AI | Text-to-video and image-to-video studio | Varies by model | Compare credit costs before generating with MiniMax H3, Kling, Veo or Seedance. The free browser tool offers one 5-second clip with native audio and no watermark per network per UTC day, subject to shared limits. No signup required for the free tool. | [mindforgeai.app](https://mindforgeai.app/) · [Free Image-to-Video](https://mindforgeai.app/free-image-to-video) · [15-Model Cost Benchmark](https://github.com/cydiz/ai-video-cost-benchmark) |
| **Bonega.ai** | Clashware Sàrl | Short clips from text or a photo | Standard or 2K, 16:9 or 9:16 | Automatically selects third-party models and can extend generated or uploaded clips. A 5-second standard clip costs 21 credits. Payment is required before generation, with one-time credit packs available. | [bonega.ai](https://bonega.ai/en) · [How it works](https://bonega.ai/en/help/how-bonega-differs) · [Credit table](https://bonega.ai/bonega-video-credits.csv) |
| **PixGT** | PixGT | E-commerce product imagery and showcase videos | Product suites & short videos | Turns white-background product photos into commercial lifestyle scenes, virtual clothing try-on, model swaps, accessory try-on, and short showcase videos; enterprise Open API and Agent Skill available. | [pixgt.cn](https://www.pixgt.cn) · [GitHub Skills](https://github.com/pixgt-ai/pixgt-skills) |
| 🎭 **Genjutsu AI** | Genjutsu AI | Swapping a person or object in an existing video | 480p to 1080p, 4–30 s | Object Swap replaces one person, outfit or object with one from a photo and keeps the rest of the clip; Motion Transfer makes the character in a photo follow the moves in the clip; paid one-time credit packs from $4.99, no subscription; independent product, not affiliated with Higgsfield | [genjutsu.video](https://genjutsu.video/) · [AI character swap](https://genjutsu.video/ai-character-swap) |
| 🎬 **Seeli.ai** | Seeli | Conversational video planning and product ads | Up to 4K, depending on model | Plan and revise storyboards for free, lock the first frame of a shot and review credit costs before rendering with Seedance or HappyWan. One-time credit packs require no subscription. | [seeli.ai](https://seeli.ai/ai-video-director) |
| 🎬 **E-Labs** | E-Labs AI | Comparing text-to-video models and prices | Varies by model | Veo 3.1, Seedance 2.5, Wan 3.0, Hailuo H3 and Grok Imagine in one browser studio; public table of clip lengths, resolutions and prices; the price is shown before each generation; video is paid (prepaid balance or monthly plan) | [elabsai.com](https://www.elabsai.com/features/text-to-video/) |
| 🎬 **AI Short Drama Maker** | AI Short Drama Maker | Vertical short drama pre-production | 9:16 shot clips | Story idea or script to an editable shot list, character reference sheets, 9:16 video shots, voice lines and background music; freemium with one-time credit packs, first script free without an account | [aishortdramamaker.com](https://aishortdramamaker.com/) |
| 🎬 **aivd.ai** | aivd.ai | Multi-model AI video and image generation | Varies by model | Seedance 2.6, Seedance 2.5, Veo 3.1, Kling 4.5, Wan and more in one browser studio with pay-per-clip credit packs from $4.90 (no monthly subscription required), plus a free no-signup video cost calculator and live per-second pricing CSV | [aivd.ai](https://aivd.ai/) · [Pricing Benchmark](https://aivd.ai/ai-video-pricing) · [Pricing CSV](https://aivd.ai/ai-video-pricing.csv) |
| 🎬 **Looptake** | Looptake | Open-source video production for clips and series | Varies by model | Develop a brief into a script, cast, storyboard and edited video. Self-host with Docker (AGPL-3.0) using local models or your own provider keys, or use Looptake Cloud (50 credits per month on the free plan). Includes a REST API, CLI and MCP server. | [looptake.com](https://looptake.com/) · [GitHub](https://github.com/loruorg/looptake) |
| 🎬 **Luroa** | Luroa | Unlimited dual-engine AI video & image studio | 768p (4–15s, native sound) / 4K stills | GPT Image 2.6/2.5 + MiniMax H3 with synchronized voice & foley, first+last frame lock, Continue from Last Frame, flat-rate paid plans (zero credit counters), Hosted Remote MCP & OpenAPI 3.1 | [Pollo AI unlimited alternative](https://luroa.ai/vs/pollo) · [MCP](https://luroa.ai/api/mcp) · [GitHub](https://github.com/ck1387/luroa-animate-drawing-kit) |
| 🎬 **Clipanimo** | Clipanimo | One-photo trend effects and image-to-video | Varies | Photo to short video with sound; ready-made trend effects or a one-line motion prompt; credit cost shown before generating; one-time credit packs, no free video plan; free in-browser Spotify Canvas size converter; UI in English, Spanish, Portuguese and Chinese | [clipanimo.com](https://clipanimo.com) |
| 🎬 **ImgAI** | ImgAI | Animating product photos | Varies by model | Generate a still and reuse it as the opening frame of a clip. Supports text-to-video and optional end frames on compatible models. Sign-in and credits required. | [imgai.ai](https://imgai.ai/) |

#### Discontinued / Historical

| Product | Maker | Best For | Max Output | Highlights | Link |
|---------|-------|----------|------------|------------|------|
| ⚠️ ~~**Sora / Sora 2**~~ | ~~OpenAI~~ | ~~Photorealism~~ | ~~1080p–8K~~ | **Consumer app shut down March 2026** | ~~[openai.com/sora](https://openai.com/sora)~~ |
| ⚠️ ~~**Haiper**~~ | ~~Haiper~~ | ~~Fast creator clips~~ | ~~1080p~~ | **Consumer product shut down in 2026** | ~~[haiper.ai](https://haiper.ai/)~~ |

### Featured Product Cards

<div align="center">

<table>
<tr>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1536240478700-b869070f9279?w=600&auto=format&fit=crop" width="100%">
  <h3>Runway Gen-4.5</h3>
  <p>Ranked #1 on Artificial Analysis T2V benchmark (1,247 Elo). Native text-to-video with character-locking <code>@reference</code>.</p>
  <a href="https://runwayml.com">Try Runway →</a>
</td>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1514525253440-b393452e3723?w=600&auto=format&fit=crop" width="100%">
  <h3>Kling 3.0</h3>
  <p>Best-in-class motion quality, 66 free credits/day, and strong temporal consistency for cinematic content.</p>
  <a href="https://klingai.com">Try Kling →</a>
</td>
</tr>
<tr>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?w=600&auto=format&fit=crop" width="100%">
  <h3>Veo 3.1</h3>
  <p>First true native 4K T2V model with scene extension to 60+ seconds and synchronized lip-sync audio.</p>
  <a href="https://deepmind.google/technologies/veo/">Try Veo →</a>
</td>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1515634928627-2a4e0dae3ddf?w=600&auto=format&fit=crop" width="100%">
  <h3>Seedance 2.0</h3>
  <p>ByteDance's multi-shot native audio-video generator. Up to 12 mixed inputs, 60 fps, timeline prompting.</p>
  <a href="https://www.seedance.tv">Try Seedance →</a>
</td>
</tr>
<tr>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1552664730-d307ca884978?w=600&auto=format&fit=crop" width="100%">
  <h3>Colossyan</h3>
  <p>SCORM-compliant corporate training with branching quizzes, dual-avatar conversations, and 80+ languages.</p>
  <a href="https://www.colossyan.com/">Try Colossyan →</a>
</td>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=600&auto=format&fit=crop" width="100%">
  <h3>Magic Hour</h3>
  <p>Creative multi-format suite: face swap, talking photos, headshots, and clothes swapper for social content.</p>
  <a href="https://magichour.ai/">Try Magic Hour →</a>
</td>
</tr>
<tr>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1563089145-599997674d42?w=600&auto=format&fit=crop" width="100%">
  <h3>PixVerse V6</h3>
  <p>Specialized in anime and stylized content with character consistency, 20+ camera controls, and native audio.</p>
  <a href="https://pixverse.ai/">Try PixVerse →</a>
</td>
<td width="50%" align="center">
  <img src="https://images.unsplash.com/photo-1618005198919-d3d4b5a92ead?w=600&auto=format&fit=crop" width="100%">
  <h3>Morphic / Morph Studio</h3>
  <p>All-in-one creative platform with 15+ models, canvas-based editing, and custom model training for teams.</p>
  <a href="https://www.morphic.com/">Try Morphic →</a>
</td>
</tr>
<tr>
<td width="50%" align="center">
  <img src="https://yovid.ai/preview.png" width="100%">
  <h3>Yovid</h3>
  <p>Free AI video generator with Seedance 2.5, Kling 4.0, Veo 3.1, Sora 2, Hailuo and Wan under one credit balance. One free clip with no sign-up.</p>
  <a href="https://yovid.ai">Try Yovid →</a>
</td>
<td width="50%" align="center"></td>
</tr>
</table>

</div>

### Related Tools

| Tool | What it does | Link |
|------|--------------|------|
| **Podframes** | Generates two-host AI podcast videos with scripted dialogue, voices, lip-sync, and captions. | [github.com/Jellypod-Inc/podframes](https://github.com/Jellypod-Inc/podframes) |
| **LobbyClip** | Turns two photos of friends, couples or pets into short duo AI videos; paid per video without a subscription. | [lobbyclip.com](https://www.lobbyclip.com/) |
| **TubePrompter** | Converts existing videos into optimized text-to-video prompts for Sora, Veo, Runway, etc. | [tubeprompter.com](https://tubeprompter.com/) |
| **Vadoo AI** | AI shorts automation platform for faceless channels and social clips. | [vadoo.tv](https://vadoo.tv/) |
| **Omni-Rewriter** | Open agentic prompt-expansion harness for image/video model dialects (schema + validation + bounded repair; expand ≠ generate). | [github.com/WayneJin0918/Omni-Rewriter](https://github.com/WayneJin0918/Omni-Rewriter) |
| **BeatDesign** | Open-source, local-first AI media workbench combining a Canvas, short-form video editor, shared Assets, and MCP control for image and video workflows. | [github.com/BeatAPI/BeatDesign](https://github.com/BeatAPI/BeatDesign) |
| **minimax-h3-1000-prompts** | Curated index of the MiniMax H3 1K prompt dataset: 3-field prompt anatomy, 10 hand-picked reusable prompts, and a model comparison. Interactive atlas of all 1,000 clips. | [github.com/yangzhou-chaofan/minimax-h3-1000-prompts](https://github.com/yangzhou-chaofan/minimax-h3-1000-prompts) · [neta.art atlas](https://neta.art/use-cases/en/h3-1000-prompt-list) |
| **VideoCreate** | Splits a reference clip into timestamped shots with a per-shot sheet (subject, camera, motion, light, style, sound) and writes prompts adapted for Seedance, Kling 3.0, Wan 2.6 and Grok Imagine; includes a library of prompts tested on real generations. | [videocreate.org](https://videocreate.org/) |
| **PowerTokens Video Studio** | Open-source (MIT) Video Studio 1.23 (Windows, unsigned Mac Beta for Apple silicon and Intel, and web) for chat-to-video, AI planning on the Generate tab, and batch rendering: turns an Excel/CSV shot list into clips with Wan · Seedance · Kling · and more, adds a shared character sheet to every prompt, and resumes unfinished jobs by task ID. Seedance 2.0 Mini is the default model; credit and sign-in errors show top-up and re-login buttons. Requires a PowerTokens API key. | [github.com/PowerTokens/video-studio](https://github.com/PowerTokens/video-studio) |
| **VideoPrompt** | Free on-device AI prompt library & generators: 103 templates across 21 platforms, text/video/image → prompt (WebGPU, zero upload), 14 languages. Template library open-sourced (CC-BY-4.0) with a pip CLI. | [videoprompts.tools](https://videoprompts.tools/) · [github.com/yangchangjiang/videoprompts](https://github.com/yangchangjiang/videoprompts) |
| **ShortSmash** | Prompt-to-published short videos: AI script, neural voiceover in 50 languages, AI-verified stock footage, karaoke captions, one-click publish to 10 platforms. | [github.com/hydope/shortsmash](https://github.com/hydope/shortsmash) |
| **MakeMovie** | Self-hosted open-source AI video production platform: source text → script, storyboards, assets, I2V clips, voice cloning (local Qwen3-TTS), score, composed master with subtitles, and EDL/FCPXML handoff to Premiere Pro / DaVinci Resolve. | [github.com/DreamOfXM/makemovie](https://github.com/DreamOfXM/makemovie) |
| **OpenMontage Drama Studio** | Open-source (AGPL-3.0), self-hostable web studio that turns a one-line idea into a short drama, short-form video or e-commerce product clip through 7 editable stages (script, characters, scenes, props, storyboard & shots, voice, edit); Seedream for reference images and Seedance for shots, bring your own API keys (paid). | [github.com/charliewwdev/OpenMontage](https://github.com/charliewwdev/OpenMontage) · [openmontage.dtok.io](https://openmontage.dtok.io) |
| **VidFare** | Free tracker of AI video generation prices in dollars per second of output across APIs and credit plans (9 models, 10 platforms, re-checked daily); each price links to its vendor source; credit-plan conversions are marked as estimates. Includes a deals page with end dates and a credit-plan calculator. | [vidfare.com](https://vidfare.com/) · [github.com/SheepinBoots/clipcost](https://github.com/SheepinBoots/clipcost) |
| **Atlas Cloud** | Pay-as-you-go API platform that serves text-to-video and image-to-video models from several vendors (including Seedance, Kling, Wan, Veo, Vidu and Hailuo) behind one API key: submit an async generation request, then poll for the result. Also offers image, audio and LLM models. | [atlascloud.ai](https://www.atlascloud.ai) |
| **MuAPI** | Hosted API for text-to-video, image-to-video, and other generative-media workflows through a unified model catalog. | [muapi.ai](https://muapi.ai/) |
| **Giky API** | Hosted REST API for text-to-video and image-to-video tasks. Submit an asynchronous job from your backend, then poll by task ID. Generation uses prepaid credits and available settings vary by model. | [gikyapi.com](https://gikyapi.com/) |
| **ModelVid** | Prepaid text-to-video API with published rates by model, clip length and resolution. | [modelvid.com](https://modelvid.com/api-pricing) |
| **loopling** | Pay-as-you-go REST API for Seedance 2.5 / 2.5 Flash, Seedance 2.0 / Fast / Mini, HappyWan and MAGI-2 behind one API key: submit an asynchronous text-to-video or image-to-video generation, then poll by ID; billed per second of video from a prepaid balance. Also a ComfyUI node pack. | [loopling.ai/seedance](https://loopling.ai/seedance) · [github.com/loopling-ai/comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video) |
| **HaryAI** | Pay-as-you-go API for text-to-video and image-to-video, plus reference images where the model takes them, with Seedance 2.6 / 2.5 / 2.0, Kling 4.5 Preview, Wan 3.0 and HappyWan: submit an asynchronous task, then poll by ID; billed from a prepaid balance. Also a browser studio, a hosted MCP server and a ComfyUI node pack. | [haryai.com](https://haryai.com/en) · [github.com/haryai-com/comfyui-haryai](https://github.com/haryai-com/comfyui-haryai) |
| **Flatkey** | Pay-as-you-go API for text-to-video and image-to-video with Seedance 2.5 / 2.0, Kling 4.5 Preview / 4.0, MiniMax H3, Wan 3.0 and HappyWan: submit an asynchronous task, then poll by ID; billed per second of video from a prepaid balance. Also a browser studio, a hosted MCP server and ComfyUI nodes. | [flatkey.ai](https://flatkey.ai/) · [github.com/flatkey-ai/ComfyUI-Flatkey](https://github.com/flatkey-ai/ComfyUI-Flatkey) |
| **Phosphene** | Generates video from text and images locally on Apple Silicon Macs using MLX. | [github.com/mrbizarro/Phosphene](https://github.com/mrbizarro/Phosphene) |
| 🎤 **Barz Studio** | Browser lyric-video editor: timed captions and beat-reactive visuals from your own track; free 720 × 1280 WebM export, with optional automatic lyrics. | [barzvideo.com](https://barzvideo.com/) |
| **AgentCraft Video Prompts** | Free library of text-to-video prompts for Seedance 2.5, Kling 4.0, MiniMax H3, Wan 3.0, Veo and Gemini Omni, each shown with the clip it produced and credited to its creator; filter by model or use case, then copy. No sign-up. | [agentcraft.dev/en/prompts/video](https://agentcraft.dev/en/prompts/video/) |
| **MartLLM** (formerly UberLLM) | One API key for video models (Veo 3.1, Seedance 2.5, Kling 4.0, Wan 3.0, Vidu Q3, Hailuo 02 and others) through one OpenAI-style endpoint, `/v1/video/generations`: send a job, then poll it. The reply states the most the job can cost before it runs, and a video that fails is not billed. The same key also calls text, image and music models, and an MCP server lets AI agents make videos with it. | [martllm.com](https://martllm.com/) |
| **Prompt Generator** | Writes video prompts for Veo, Sora, Kling, Seedance and Runway with shot, camera, motion and light cues; free daily allowance (10 prompts a day without an account), paid plans from $9/month. | [trypromptgenerator.com](https://trypromptgenerator.com) |
| **CloudGPU** | GPUs rented by the minute for running open-source video models yourself (ComfyUI template, SSH, or a Jobs API that starts a GPU, runs one command and shuts it down), plus an OpenAI-compatible model API that includes text-to-video models. An MIT-licensed MCP server lets coding agents rent a GPU with a server-enforced spend cap. | [cloudgpu.app](https://cloudgpu.app) · [github.com/mrhy7176/cloudgpu-mcp](https://github.com/mrhy7176/cloudgpu-mcp) |
| **ImagineArt video API examples** | MIT example repositories for Seedance 2.5, Kling 4, MiniMax H3 and Magi 2 on ImagineArt’s API: curl, JavaScript and Python quickstarts, CLI/MCP links, example clips with prompts, and a shared-prompt comparison. Generation requires an ImagineArt account and paid credits. | [seedance-2.5-api](https://github.com/imagine-art/seedance-2.5-api) · [kling-4-api](https://github.com/imagine-art/kling-4-api) · [minimax-h3-api](https://github.com/imagine-art/minimax-h3-api) · [magi-2-api](https://github.com/imagine-art/magi-2-api) |
| **Vidmoat** | Hosted AI video editor: describe the edit in chat, review it on a multi-track timeline, and render MP4s; also reachable from Telegram and, for developers, a REST API and remote MCP server. | [vidmoat.com](https://www.vidmoat.com/) |
| **iArt** | Creates motion graphics videos from a text prompt, such as logo animations, kinetic typography and explainers; refine them through chat edits and export MP4. Free to start. | [iart.ai](https://www.iart.ai/) |
| **PennyCompute** | Prepaid pay-per-job video API: MiniMax H3 text-to-video and image-to-video (MP4 with stereo sound: 4–10 s at 480p or 4–5 s at 768p; $0.025 for a 5 s 480p fast clip), plus FFmpeg jobs to stitch, caption, transcode and mix the clips ($0.0075 per HD output minute). Submit a job, then poll or use a webhook; a free estimate endpoint, and failed, cancelled or expired jobs are not charged. H3 capacity is limited, so clips can queue. | [pennycompute.com](https://pennycompute.com/ai-video-generation-api) · [docs](https://pennycompute.com/docs) |
| **Apidly** | AI developer platform with a ready-made ComfyUI template for running open video models in the browser. | [apidly.com](https://apidly.com/) |
| **Wery** | Multi-agent creative workspace coordinating script/storyboard planning, image generation, multi-model video creation (Seedance 2.5, Kling, Veo, Runway), editing, and music inside one shared project context and asset library; free tier and paid plans. Companion standalone video utilities (AI Video Extender, Video to Anime, Subtitle Remover, 4K Upscaler) live on WeryAI. | [wery.ai](https://www.wery.ai/en) · [weryai.com](https://www.weryai.com/ai-video-extender) · [2026 Comparison](https://www.wery.ai/en/blogs/reviews/best-ai-image-video-generators-2026) |
| **ClipReap** | Browser-based free AI video clipper that turns long YouTube videos, Twitch VODs, and uploads into captioned 9:16 vertical clips using full-frame layouts (Title Bar, Blur Fill, Facecam Split) that preserve slides, podcasts, and HUDs; 1 free video/day up to 15 min without sign-up, plus an MIT-licensed FFmpeg vertical-clipping script & benchmark repo. | [freeaiclipper.com/youtube-clip-maker](https://freeaiclipper.com/youtube-clip-maker) · [github.com/xxrenzhe/ai-video-clipper-benchmark](https://github.com/xxrenzhe/ai-video-clipper-benchmark) |
| **Marly Studio** | Turns Twitch, Kick and TikTok recordings or uploaded videos into captioned 9:16 shorts. Review each clip and see why it was selected before exporting. Four hours of source video per week are free without signup, with a watermark on exports. | [marly.studio](https://marly.studio/) · [Sample Clips](https://marly.studio/sample) |
| **VideoTranslator.org** | Pay-as-you-go AI video subtitle translation, bilingual editor, and voice dubbing workspace for long-form videos up to 120 minutes / 2 GB across 31 languages. Export SRT/VTT/TXT or render burned-in/soft-muxed MP4s with non-expiring credit packs from $2 (1,200 credits; failed jobs are not charged), plus a 2-minute preview on longer uploads and a standalone SRT/VTT/ASS subtitle translator. | [videotranslator.org](https://videotranslator.org/) · [SRT Translator](https://videotranslator.org/tools/srt-translator) |
| **AI Video Edit Recipes** | Edits made to existing AI-made video clips with Riffkit on Seedance 2.0 / 2.5: outfit, hair color, beard, tattoo, spoken line, objects, product, person, pet, car, background, weather, day to night, anime look. Each gives the clip and setting, what changed and what slipped, and links to the full test; most have a side-by-side image. | [github.com/riffkit/ai-video-edit-recipes](https://github.com/riffkit/ai-video-edit-recipes) |
| **Kelyx AI Video Prompt Generator** | Builds a prompt and a negative prompt for one short clip from menus: the action, a look, the framing, one camera move, light and mood, for Sora, Runway, Kling, Veo and similar tools. Runs in the browser with templates (no AI model is called); free, no sign-up, no limit. | [kelyxai.com/tools/ai-video-prompt-generator](https://kelyxai.com/tools/ai-video-prompt-generator) |
| **HyperFrames** | HeyGen's open-source (Apache-2.0) framework for making video with AI agents: Claude Code, Codex or Cursor writes the video as HTML, CSS and JavaScript from a text prompt, and the CLI renders it to MP4 in headless Chrome. Also edits your own footage (captions, transcript cuts, titles and motion graphics). | [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · [hyperframes.heygen.com](https://hyperframes.heygen.com) |
| **Santa Says** | Turns a child's first name and one real thing they did this year into a short AI video of Santa saying it, with spoken audio in English, French, German, Italian or Spanish. The script is free to read and edit before a one-time payment; no subscription, account or photos. | [personalizedsantavideo.io](https://personalizedsantavideo.io/) |
| **Maestro by Ace Data Cloud** | Turns a brief and optional authorized references into a narrated, captioned video draft, with a separate status query and revisions linked to the source task. Uses a metered API. | [Maestro production guide](https://docs.acedata.cloud/en/guides/maestro/maestro_videos) |
| **Awesome HappyWan Prompts** | HappyWan video prompts paired with generated clips and links to the original authors. The repository uses CC BY 4.0. Individual prompts and media belong to their creators. | [github.com/genspark-ai/awesome-happywan-prompts](https://github.com/genspark-ai/awesome-happywan-prompts) |
| **APIPool** | Pay-as-you-go API for video models including Muse Video 2.0, Seedance 2.6, Kling and Veo. Jobs run as asynchronous tasks: submit, poll the task ID, then download. Failed generations are not charged. | [Muse Video 2.0](https://app.apipool.dev/models/muse-video-2) · [Seedance 2.6 720p vs 4K test](https://app.apipool.dev/blog/seedance-2-6-api-4k-vs-720p-review) |
| **HiAPI** | Unified pay-as-you-go multimodal API serving 150+ video, image, audio, and text models behind one API key — including Seedance 2.6 / 2.5 / 2.0-mini, Kling 4.5, Veo 3.1, HappyWan, PixVerse V7, and MiniMax H3. Includes an online Playground and a hosted Remote MCP server for AI agents. | [hiapi.ai](https://hiapi.ai) · [Docs](https://hiapi.ai/en/docs) · [MCP Server](https://hiapi.ai/en/mcp-server) |
| **AIGC Ultra Prompt** | Free browser-based AI video prompt studio, 30 visual storyboard blueprints (60 copy-paste prompts), and 6-model syntax converter covering HappyWan (Wan 4.0), FLUX 3.1 Video, Kling AI, Google Veo 3.1, Seedance 2.0, and Hailuo AI, with an MIT-licensed JSON prompt dataset and CLI validator. No sign-up. | [prompts.aigcultra.com](https://prompts.aigcultra.com) · [github.com/yygmind/aigc-ultra-video-prompts](https://github.com/yygmind/aigc-ultra-video-prompts) |
| **APIHot** | Prepaid video API for Seedance, HappyWan and MiniMax H3. Submit a text or image prompt, then poll the task ID for the video. The public price table separates rates by resolution and video input. | [Seedance 2.0 Mini pricing](https://apihot.ai/en/models/seedance-2-0-mini) · [Task status](https://apihot.ai/en/docs/task) |

---

### How to Choose

| Your Goal | Recommended Tool | Why |
|-----------|------------------|-----|
| Professional filmmaking / VFX | **Runway Gen-4.5** | Best creative control, reference consistency, Aleph editing |
| Best motion realism on a budget | **Kling 3.0** | Top-tier motion, generous free tier, native audio |
| 4K broadcast / cinematic scenes | **Veo 3.1** | Native 4K, scene extension, lip-sync audio |
| Multi-shot storytelling | **Seedance 2.0** | Unified audio-video generation, timeline prompting |
| Anime / stylized content | **PixVerse V6** | Character consistency, camera controls, native audio |
| Corporate training / LMS | **Synthesia / Colossyan** | SCORM, avatars, quizzes, multilingual |
| Avatar marketing videos | **HeyGen / D-ID** | Expressive avatars, fast generation, API access |
| Real-time creative exploration | **Krea AI** | 64+ models, sub-50ms feedback |
| Local / open-source deployment | **Wan 2.2 / HunyuanVideo 1.5** | Apache 2.0; Wan 2.2 offers a 5B model for 24 GB GPUs |

---

## Open-Source Models & Toolkits

<div align="center">

| Model | Preview | Org | Size | Code | Min VRAM | Best For |
|-------|---------|-----|------|------|----------|----------|
| **Wan 2.2** | <img src="https://opengraph.githubassets.com/1/Wan-Video/Wan2.2" width="160"> | Alibaba | 27B (14B active) / 5B | [![Wan](https://img.shields.io/github/stars/Wan-Video/Wan2.2?style=social)](https://github.com/Wan-Video/Wan2.2) | 24 GB (5B) | Open T2V/I2V, MoE models, speech-to-video support |
| **HunyuanVideo 1.5** | <img src="https://opengraph.githubassets.com/1/Tencent-Hunyuan/HunyuanVideo" width="160"> | Tencent | 8.3B | [![HunyuanVideo](https://img.shields.io/github/stars/Tencent-Hunyuan/HunyuanVideo?style=social)](https://github.com/Tencent-Hunyuan/HunyuanVideo) | ~14 GB | Fast iteration, efficient quality, bilingual |
| **LTX-Video / LTX-2.3** | <img src="https://opengraph.githubassets.com/1/Lightricks/LTX-Video" width="160"> | Lightricks | 22B | [![LTX-Video](https://img.shields.io/github/stars/Lightricks/LTX-Video?style=social)](https://github.com/Lightricks/LTX-Video) | ~8 GB | Real-time / 4K generation with native audio |
| **CogVideoX** | <img src="https://opengraph.githubassets.com/1/THUDM/CogVideo" width="160"> | THUDM / Zhipu AI | 2B / 5B | [![CogVideo](https://img.shields.io/github/stars/THUDM/CogVideo?style=social)](https://github.com/THUDM/CogVideo) | ~16 GB | ComfyUI ecosystem, LoRA support, beginners |
| **Open-Sora 2.0** | <img src="https://opengraph.githubassets.com/1/hpcaitech/Open-Sora" width="160"> | HPC-AI Tech | 11B | [![Open-Sora](https://img.shields.io/github/stars/hpcaitech/Open-Sora?style=social)](https://github.com/hpcaitech/Open-Sora) | ~24 GB | Full training pipeline, commercial-level quality |
| **Open-Sora-Plan 1.3** | <img src="https://opengraph.githubassets.com/1/PKU-YuanGroup/Open-Sora-Plan" width="160"> | PKU-YuanGroup | — | [![Open-Sora-Plan](https://img.shields.io/github/stars/PKU-YuanGroup/Open-Sora-Plan?style=social)](https://github.com/PKU-YuanGroup/Open-Sora-Plan) | Varies | Open reproduction of Sora capabilities |
| **Mochi 1** | <img src="https://opengraph.githubassets.com/1/genmoai/mochi" width="160"> | Genmo | 10B | [![Mochi](https://img.shields.io/github/stars/genmoai/mochi?style=social)](https://github.com/genmoai/mochi) | ~24 GB | Realistic physics and motion |
| **Step-Video-T2V** | <img src="https://opengraph.githubassets.com/1/stepfun-ai/Step-Video-T2V" width="160"> | StepFun | — | [![Step-Video](https://img.shields.io/github/stars/stepfun-ai/Step-Video-T2V?style=social)](https://github.com/stepfun-ai/Step-Video-T2V) | High | Large open-source T2V model series |
| **Stable Video Diffusion** | <img src="https://opengraph.githubassets.com/1/Stability-AI/generative-models" width="160"> | Stability AI | — | [![Stable Video Diffusion](https://img.shields.io/github/stars/Stability-AI/generative-models?style=social)](https://github.com/Stability-AI/generative-models) | ~16 GB | Image-to-video / video foundation model |
| **AnimateDiff** | <img src="https://opengraph.githubassets.com/1/guoyww/AnimateDiff" width="160"> | Tsinghua / CUHK | — | [![AnimateDiff](https://img.shields.io/github/stars/guoyww/AnimateDiff?style=social)](https://github.com/guoyww/AnimateDiff) | ~12 GB | Animate personalized T2I models without tuning |
| **Latte** | <img src="https://opengraph.githubassets.com/1/Vchitect/Latte" width="160"> | Shanghai AI Lab / NTU | — | [![Latte](https://img.shields.io/github/stars/Vchitect/Latte?style=social)](https://github.com/Vchitect/Latte) | ~16 GB | Early DiT-based latent diffusion for video |
| **SkyReels V1 / V2** | <img src="https://opengraph.githubassets.com/1/SkyworkAI/SkyReels-V2" width="160"> | SkyworkAI | 1.3B / 14B | [![SkyReels](https://img.shields.io/github/stars/SkyworkAI/SkyReels-V2?style=social)](https://github.com/SkyworkAI/SkyReels-V2) | ~16 GB | Human-centric V1; V2 uses diffusion-forcing for infinite-length film |
| **MAGI-1** | <img src="https://opengraph.githubassets.com/1/SandAI-org/MAGI-1" width="160"> | Sand AI | 4.5B / 24B | [![MAGI-1](https://img.shields.io/github/stars/SandAI-org/MAGI-1?style=social)](https://github.com/SandAI-org/MAGI-1) | Varies | Autoregressive chunk-based generation, up to 4M tokens context |
| **Waver 1.0** | <img src="https://opengraph.githubassets.com/1/FoundationVision/Waver" width="160"> | ByteDance | 12B | [![Waver](https://img.shields.io/github/stars/FoundationVision/Waver?style=social)](https://github.com/FoundationVision/Waver) | ~24 GB | Unified T2V/I2V/T2I, 1080p, Cascade Refiner |
| **VideoCrafter2** | <img src="https://opengraph.githubassets.com/1/AILab-CVC/VideoCrafter" width="160"> | Tencent AI Lab / CUHK | — | [![VideoCrafter](https://img.shields.io/github/stars/AILab-CVC/VideoCrafter?style=social)](https://github.com/AILab-CVC/VideoCrafter) | ~16 GB | High-quality T2V/I2V diffusion models |
| **ModelScope T2V** | <img src="https://opengraph.githubassets.com/1/ali-vilab/VGen" width="160"> | Alibaba / DAMO | — | [![VGen](https://img.shields.io/github/stars/ali-vilab/VGen?style=social)](https://github.com/ali-vilab/VGen) | ~16 GB | Early open diffusion T2V model (UNet3D) |
| **Allegro / Allegro-TI2V** | <img src="https://opengraph.githubassets.com/1/rhymes-ai/Allegro" width="160"> | Rhymes AI | ~3B | [![Allegro](https://img.shields.io/github/stars/rhymes-ai/Allegro?style=social)](https://github.com/rhymes-ai/Allegro) | ~9 GB (offload) | Apache 2.0 commercial use, Diffusers integration |
| **DynamiCrafter** | <img src="https://opengraph.githubassets.com/1/Doubiiu/DynamiCrafter" width="160"> | CUHK / Tencent AI Lab | — | [![DynamiCrafter](https://img.shields.io/github/stars/Doubiiu/DynamiCrafter?style=social)](https://github.com/Doubiiu/DynamiCrafter) | ~16 GB | (Text-)Image-to-video animation from still images |
| **I2VGen-XL** | <img src="https://opengraph.githubassets.com/1/ali-vilab/i2vgen-xl" width="160"> | Alibaba / DAMO | — | [![I2VGen-XL](https://img.shields.io/github/stars/ali-vilab/i2vgen-xl?style=social)](https://github.com/ali-vilab/i2vgen-xl) | ~16 GB | High-fidelity image-to-video with semantic understanding |
| **VideoComposer** | <img src="https://opengraph.githubassets.com/1/ali-vilab/videocomposer" width="160"> | Alibaba / DAMO | — | [![VideoComposer](https://img.shields.io/github/stars/ali-vilab/videocomposer?style=social)](https://github.com/ali-vilab/videocomposer) | ~16 GB | Compositional video synthesis with motion controllability |
| **Lumiere (unofficial)** | <img src="https://opengraph.githubassets.com/1/lucidrains/lumiere-pytorch" width="160"> | lucidrains | — | [![Lumiere PyTorch](https://img.shields.io/github/stars/lucidrains/lumiere-pytorch?style=social)](https://github.com/lucidrains/lumiere-pytorch) | N/A | PyTorch implementation of Google DeepMind's Lumiere |

</div>

### Quick Start

Get started with the most popular open-source models:

**Wan 2.2**
```bash
git clone https://github.com/Wan-Video/Wan2.2
cd Wan2.2
pip install -r requirements.txt
```

**HunyuanVideo 1.5**
```bash
git clone https://github.com/Tencent-Hunyuan/HunyuanVideo
cd HunyuanVideo
# Follow the official guide for sampling and I2V inference
```

**CogVideoX**
```bash
git clone https://github.com/THUDM/CogVideo
cd CogVideo
pip install -r requirements.txt
```

For detailed inference configs, LoRA fine-tuning, and ComfyUI workflows, see each repository's README.

---

## Research Papers

### 2026

- **Efficient Video Diffusion Models: Advancements and Challenges**, Shitong Shao. [[Paper](https://arxiv.org/abs/2604.15911)]
  - First comprehensive survey focused on efficient video diffusion: step distillation, efficient attention, model compression, caching/trajectory optimization.
- **Partition the Support, Reconstruct the Residual: Training-Free Sparse Attention for Video Generation and World Models**, Pardis Taghavi, Reza Langari, and Gaurav Pandey. [[Paper](https://arxiv.org/abs/2608.18484)] [[Project](https://pardistaghavi.github.io/SparsePR-website/)]
  - Training-free sparse attention using response-coupled partitioning and probe-fitted residual reconstruction, evaluated across four video generation and world models.
- **Controllable Video Generation: A Survey** [[Paper](https://arxiv.org/abs/2507.16869)]
  - Systematic review of pose-guided, structure-controlled, and other conditional video generation methods.
- **Survey of Video Diffusion Models: Foundations, Implementations, and Applications**, Yimu Wang et al. [[Paper](https://arxiv.org/abs/2504.16081)]
  - Comprehensive taxonomy of diffusion-based video generation, evaluation metrics, industry solutions, and training engineering.
- **UNIC: Unified In-Context Video Editing** [[Paper](https://arxiv.org/abs/2506.04216)]
- **BRITE: A Benchmark for Reliable and Interpretable T2V Evaluation on Implausible Scenarios** [[Paper](https://arxiv.org/abs/2605.00873)]
- **Runway Gen-4.5 Technical Report** — Runway (2026) [[Runway Help](https://help.runwayml.com/hc/en-us/articles/37327109429011-Creating-with-Gen-4-Video)]
- **ByteDance Seedance 2.0** — Global launch April 2026 [[Overview](https://resource.digen.ai/bytedance-seedance-2-0-global-release-2026/)]
- **LTX-2.3: Native 4K Video + Audio Generation** — Lightricks (March 2026) [[Project](https://github.com/Lightricks/LTX-Video)]
- **Motion-aware generative frame interpolation (MoG)** - SCIS 2026, Guozhen Zhang et al. [[Paper](https://link.springer.com/article/10.1007/s11432-025-4920-3)] [[arXiv](https://arxiv.org/abs/2501.03699)] [[Code](https://github.com/MCG-NJU/MoG-VFI)]
  - Image-conditioned generative interpolation between two boundary frames using intermediate-flow-guided latent/feature injection and selective spatial-layer fine-tuning.
- **On-Policy Codec Distillation for Efficient All-in-One Video Generation (CodecOPSD)**, Boyang Wang et al. [[Paper](https://arxiv.org/abs/2611.31184)] [[Code](https://github.com/Kiteretsu77/CodecOPSD)] [[Project](https://kiteretsu77.github.io/CodecOPSD_website/)]
  - Efficient all-in-one video and image generation: a video codec prunes the redundant condition tokens (reference images, reference videos, control videos), and a small LoRA trained via on-policy self-distillation keeps the model following every condition. Released for MiniMax-H3 Ref2VA and MiniMax-H3-Image.
- **MovieRoll: A Systematic Framework for Rolling Out Long-Form Videos**, Yunyang Ge et al. [[Paper](https://arxiv.org/abs/2611.21339)] [[Code](https://github.com/Tencent-Hunyuan/MovieRoll)] [[Project](https://tencent-hunyuan.github.io/MovieRoll/)]
  - Base-to-distilled streaming framework for minute-scale T2V and I2V video generation with single- and multi-event control, introducing Window-wise Teacher Forcing (WinTF), Hierarchical KV-Cache Compression (HieraKV, up to 78% cache reduction), and Cumulative Long Tuning with DMD (CuLT-DMD).

### 2025

- **Bridging Text and Video Generation: A Survey**, Nilay Kumar et al. [[Paper](https://arxiv.org/abs/2510.04999)]
  - Comprehensive survey on T2V evolution, DiT architectures, datasets, training recipes, and benchmarks.
- **Wan 2.2: Mixture-of-Experts Video Generation** — Alibaba (July 2025) [[Project](https://github.com/Wan-Video/Wan2.2)]
- **Wan: Open and Advanced Large-Scale Video Generative Models**, Alibaba. [[Paper](https://arxiv.org/abs/2503.20314)] [[Code](https://github.com/Wan-Video/Wan2.1)]
- **Training a Commercial-Level Video Generation Model in $200k** (Open-Sora 2.0) [[Paper](https://arxiv.org/abs/2503.09642)] [[Code](https://github.com/hpcaitech/Open-Sora)]
- **Step-Video-T2V Technical Report: The Practice, Challenges, and Future of Video Foundation Model**, Guoqing Ma et al. [[Paper](https://arxiv.org/abs/2502.10248)] [[Code](https://github.com/stepfun-ai/Step-Video-T2V)]
- **HunyuanVideo: A Systematic Framework For Large Video Generative Models**, Weijie Kong et al. [[Paper](https://arxiv.org/abs/2412.03603)] [[Code](https://github.com/Tencent-Hunyuan/HunyuanVideo)]
- **Fast Video Generation with Sliding Tile Attention**, Peiyuan Zhang et al. [[Paper](https://arxiv.org/abs/2502.04507)]
- **Training-Free Efficient Video Generation via Dynamic Token Carving** [[Paper](https://arxiv.org/abs/2505.16864)]
- **FastCar: Cache Attentive Replay for Fast Auto-Regressive Video Generation on the Edge** [[Paper](https://arxiv.org/abs/2505.14709)]
- **On-Device Sora: Enabling Training-Free Diffusion-Based Text-to-Video Generation for Mobile Devices** [[Paper](https://arxiv.org/abs/2502.04363)]
- **SkyReels-A2: Compose Anything in Video Diffusion Transformers** [[Paper](https://arxiv.org/abs/2504.02436)]
- **MotionCanvas: Cinematic Shot Design with Controllable Image-to-Video Generation** [[Paper](https://arxiv.org/abs/2502.04299)]
- **EasyControl: Adding Efficient and Flexible Control for Diffusion Transformer** [[Paper](https://arxiv.org/abs/2503.07027)]
- **MUG-V 10B: High-efficiency Training Pipeline for Large Video Generation Models** [[Paper](https://arxiv.org/abs/2510.17519)]
- **VBench-2.0: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness** [[Paper](https://arxiv.org/abs/2503.21755)] [[Code](https://github.com/Vchitect/VBench)]
- **Kandinsky 5.0: A Family of Foundation Models for Image and Video Generation** [[Paper](https://arxiv.org/abs/2511.14993)]
- **ARLON: Boosting Diffusion Transformers with Autoregressive Models for Long Video Generation** [[Paper](https://arxiv.org/abs/2410.20502)]
- **T2VTextBench: A Human Evaluation Benchmark for Textual Control in Video Generation Models** [[Paper](https://arxiv.org/abs/2505.04946)]
- **A Survey of AI-Generated Video Evaluation** [[Paper](https://arxiv.org/abs/2410.19884)]
- **Inference-Time Text-to-Video Alignment with Diffusion Latent Beam Search (DLBS)** - NeurIPS 2025, Yuta Oshima et al. [[Paper](https://arxiv.org/abs/2501.19252)] [[Code](https://github.com/shim0114/T2V-Diffusion-Search)] [[Project](https://sites.google.com/view/t2v-dlbs)]
  - Searches over diffusion latents at inference time to align text-to-video generation with calibrated rewards, without fine-tuning.

### 2024

- **Movie Gen: A Cast of Media Foundation Models**, Meta. [[Paper](https://arxiv.org/abs/2410.13720)]
- **Lumiere: A Space-Time Diffusion Model for Video Generation**, Google DeepMind. [[Paper](https://arxiv.org/abs/2401.12945)] [[Project](https://lumiere-video.github.io/)] [[Code](https://github.com/lucidrains/lumiere-pytorch)]
- **Vidu: A Highly Consistent, Dynamic and Skilled Text-to-Video Generator with Diffusion Models**, Shengshu / Tsinghua. [[Paper](https://arxiv.org/abs/2405.04233)] [[Code](https://github.com/shengshu-ai/vidu-skills)]
- **Allegro: Open the Black Box of Commercial-Level Video Generation Model**, Rhymes AI. [[Paper](https://arxiv.org/abs/2410.15458)] [[Code](https://github.com/rhymes-ai/Allegro)]
- **DynamiCrafter: Animating Open-domain Images with Video Diffusion Priors**, CUHK / Tencent AI Lab. [[Paper](https://arxiv.org/abs/2310.08465)] [[Code](https://github.com/Doubiiu/DynamiCrafter)]
- **Sora: A Review on Background, Technology, Limitations, and Opportunities of Large Vision Models**, Yixin Liu et al. [[Paper](https://arxiv.org/abs/2402.17177)]
- **VideoCrafter2: Overcoming Data Limitations for High-Quality Video Diffusion Models**, Haoxin Chen et al. [[Paper](https://arxiv.org/abs/2401.09047)] [[Code](https://github.com/AILab-CVC/VideoCrafter)]
- **CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer**, Zhuoyi Yang et al. [[Paper](https://arxiv.org/abs/2408.06072)] [[Code](https://github.com/THUDM/CogVideo)]
- **Latte: Latent Diffusion Transformer for Video Generation**, Xin Ma et al. [[Paper](https://arxiv.org/abs/2401.03048)] [[Code](https://github.com/Vchitect/Latte)]
- **VideoTetris: Towards Compositional Text-to-Video Generation** [[Paper](https://arxiv.org/abs/2406.04277)]
- **MagicTime: Time-lapse Video Generation Models as Metamorphic Simulators** [[Paper](https://arxiv.org/abs/2404.05014)]
- **T2V-CompBench: A Comprehensive Benchmark for Compositional Text-to-Video Generation** [[Paper](https://arxiv.org/abs/2407.14505)]
- **CPA: Camera-pose-awareness Diffusion Transformer for Video Generation** [[Paper](https://arxiv.org/abs/2412.01429)]
- **Open-Sora: Democratizing Efficient Video Production for All** [[Project](https://github.com/hpcaitech/Open-Sora)]
- **Open-Sora-Plan: Open-Source Reproduction of Sora** [[Project](https://github.com/PKU-YuanGroup/Open-Sora-Plan)]

### 2023

- **Stable Video Diffusion: Scaling Latent Video Diffusion Models to Large Datasets**, Andreas Blattmann et al. [[Paper](https://arxiv.org/abs/2311.15127)]
- **ModelScope Text-to-Video Technical Report**, Jiayu Wang et al. [[Paper](https://arxiv.org/abs/2308.06571)]
- **I2VGen-XL: High-Quality Image-to-Video Synthesis via Cascaded Diffusion Models**, Alibaba / DAMO. [[Paper](https://arxiv.org/abs/2311.04145)] [[Code](https://github.com/ali-vilab/i2vgen-xl)]
- **AnimateDiff: Animate Your Personalized Text-to-Image Diffusion Models without Specific Tuning**, Yuwei Guo et al. [[Paper](https://arxiv.org/abs/2307.04725)] [[Code](https://github.com/guoyww/AnimateDiff)]
- **Scalable Diffusion Models with Transformers (DiT)**, William Peebles & Saining Xie. [[Paper](https://arxiv.org/abs/2212.09748)] — Foundation for diffusion-transformer architectures used in Sora and successors.
- **Video Generation Models as World Simulators**, OpenAI (Sora technical report). [[Report](https://openai.com/index/video-generation-models-as-world-simulators/)]
- **Text-To-4D Dynamic Scene Generation**, Uriel Singer et al. [[Paper](https://arxiv.org/abs/2301.11280)] [[Project](https://make-a-video3d.github.io/)]

### 2022

- **Tune-A-Video: One-Shot Tuning of Image Diffusion Models for Text-to-Video Generation**, Jay Zhangjie Wu et al. [[Paper](https://arxiv.org/abs/2212.11565)] [[Project](https://tuneavideo.github.io/)] [[Code](https://github.com/showlab/Tune-A-Video)]
- **MagicVideo: Efficient Video Generation With Latent Diffusion Models**, Daquan Zhou et al. [[Paper](https://arxiv.org/abs/2211.11018)] [[Project](https://magicvideo.github.io/)]
- **Phenaki: Variable Length Video Generation From Open Domain Textual Description**, Ruben Villegas et al. [[Paper](https://arxiv.org/abs/2210.02399)]
- **Imagen Video: High Definition Video Generation with Diffusion Models**, Jonathan Ho et al. [[Paper](https://arxiv.org/abs/2210.02303)] [[Project](https://imagen.research.google/video/)]
- **Text-driven Video Prediction**, Xue Song et al. [[Paper](https://arxiv.org/abs/2210.02872)]
- **Make-A-Video: Text-to-Video Generation without Text-Video Data**, Uriel Singer et al. [[Paper](https://arxiv.org/abs/2209.14792)] [[Project](https://makeavideo.studio/)] [[Code](https://github.com/lucidrains/make-a-video-pytorch)]
- **StoryDALL-E: Adapting Pretrained Text-to-Image Transformers for Story Continuation**, Adyasha Maharana et al. [[Paper](https://arxiv.org/abs/2209.06192)] [[Code](https://github.com/adymaharana/storydalle)]
- **Word-Level Fine-Grained Story Visualization**, Bowen Li et al. [[Paper](https://arxiv.org/abs/2208.02341)] [[Code](https://github.com/mrlibw/Word-Level-Story-Visualization)]
- **CogVideo: Large-scale Pretraining for Text-to-Video Generation via Transformers**, Wenyi Hong et al. [[Paper](https://arxiv.org/abs/2205.15868)] [[Code](https://github.com/THUDM/CogVideo)]
- **Show Me What and Tell Me How: Video Synthesis via Multimodal Conditioning**, Yogesh Balaji et al. [[Paper](https://arxiv.org/abs/2203.02573)] [[Code](https://github.com/snap-research/MMVID)] [[Project](https://snap-research.github.io/MMVID/)]
- **Video Diffusion Models**, Jonathan Ho et al. [[Paper](https://arxiv.org/abs/2204.03458)] [[Project](https://video-diffusion.github.io/)]

### Before 2021

- **Transcript to Video: Efficient Clip Sequencing from Texts**, Ligong Han et al. [[Paper](https://arxiv.org/abs/2107.11851)] [[Project](http://www.xiongyu.me/projects/transcript2video/)]
- **GODIVA: Generating Open-DomaIn Videos from nAtural Descriptions**, Chenfei Wu et al. [[Paper](https://arxiv.org/abs/2104.14806)]
- **Text2Video: Text-driven Talking-head Video Synthesis with Phonetic Dictionary**, Sibo Zhang et al. [[Paper](https://arxiv.org/abs/2104.14631)]
- **TiVGAN: Text to Image to Video Generation With Step-by-Step Evolutionary Generator**, Doyeon Kim et al. [[Paper](https://ieeexplore.ieee.org/document/9171240)]
- **Conditional GAN with Discriminative Filter Generation for Text-to-Video Synthesis**, Yogesh Balaji et al. [[Paper](https://www.ijcai.org/Proceedings/2019/0276.pdf)] [[Code](https://github.com/minrq/CGAN_Text2Video)]
- **IRC-GAN: Introspective Recurrent Convolutional GAN for Text-to-video Generation**, Kangle Deng et al. [[Paper](https://www.ijcai.org/Proceedings/2019/0307.pdf)]
- **StoryGAN: A Sequential Conditional GAN for Story Visualization**, Yitong Li et al. [[Paper](https://ojs.aaai.org/index.php/AAAI/article/view/12233)] [[Code](https://github.com/yitong91/StoryGAN)]
- **Video Generation From Text**, Yitong Li et al. [[Paper](https://ojs.aaai.org/index.php/AAAI/article/view/12233)]
- **To create what you tell: Generating videos from captions**, Yingwei Pan et al. [[Paper](https://dl.acm.org/doi/10.1145/3123266.3127905)]

---

## Datasets & Benchmarks

### Datasets

| Dataset | Scale | Highlights | Link |
|---------|-------|------------|------|
| **WebVid-10M** | 10.7M clips | Large-scale text-video pairs scraped from the web | [m-bain/webvid](https://github.com/m-bain/webvid) |
| **InternVid** | 7M+ clips | High-quality video-text dataset with multimodal annotations | [OpenGVLab/InternVid](https://github.com/OpenGVLab/InternVid) |
| **HD-VILA-100M** | 100M clips | High-resolution long-form videos with dense captions | [microsoft/HQD](https://github.com/microsoft/HQD) |
| **Panda-70M** | 70M clips | Large dataset of high-quality video-caption pairs | [snap-research/Panda-70M](https://github.com/snap-research/Panda-70M) |
| **Vript** | 420K clips | Ultra-detailed captions (~145 words), shot type and camera movement | [Vript](https://github.com/mbzuai-oryx/Vript) |
| **MiraData** | 798K clips | Long-duration videos (avg 72s), 1080p, 318-word captions | [MiraData](https://github.com/mira-space/MiraData) |
| **OpenVid-1M** | 1M clips | High-quality, diverse scenarios, ~98-word captions | [OpenVid-1M](https://github.com/NJU-PCALAB/OpenVid-1M) |
| **CI-VID** | 1M clips / 717K seqs | Coherent interleaved text-video dataset | [CI-VID](https://github.com/I2-Multimedia-Lab/CI-VID) |
| **HD-VG-130M** | 130M clips | High-definition, watermark-free video-text pairs | [HD-VG-130M](https://github.com/daooshee/HD-VG-130M) |
| **VidProM** | — | Large prompt-gallery dataset for video generation | [VidProM](https://vidprom.github.io/) |

### Benchmarks

| Benchmark | Focus | Link |
|-----------|-------|------|
| **VBench / VBench-2.0** | Comprehensive video generation evaluation suite | [Vchitect/VBench](https://github.com/Vchitect/VBench) |
| **T2V-CompBench** | Compositional text-to-video generation | [T2V-CompBench](https://github.com/KaiyueSun98/T2V-CompBench) |
| **T2VTextBench** | Human evaluation of textual control in video generation | [T2VTextBench](https://github.com/T2VTextBench/T2VTextBench) |
| **ChronoMagic-Bench** | Metamorphic / time-lapse text-to-video evaluation | [ChronoMagic-Bench](https://github.com/PKU-YuanGroup/ChronoMagic-Bench) |
| **BRITE** | Reliable T2V evaluation on implausible scenarios | [arXiv:2605.00873](https://arxiv.org/abs/2605.00873) |
| **VideoEval** | Low-cost evaluation of video foundation models | [VideoEval](https://github.com/FlagOpen/FlagEval/tree/master/video) |
| **VideoScore2** | Think-before-you-score reward model / metric for generated video: visual quality, T2V alignment & physical consistency with chain-of-thought (ships VideoScore-Bench-v2) | [Paper](https://arxiv.org/abs/2509.22799) · [Code](https://github.com/TIGER-AI-Lab/VideoScore2) |
| **Awesome AI Video & Image Benchmarks (2026)** | 50 standardized cross-model prompts (JSON/CSV/Markdown), model spec matrix, and 5-axis rubric for evaluating Seedance 2.5, Kling 4.0, Veo 3.1, Niji 8, and GPT Image 2.5 | [WeryAI-Developer/awesome-ai-video-benchmarks](https://github.com/WeryAI-Developer/awesome-ai-video-benchmarks) |

---

## Contributing

Contributions are welcome! Please open a pull request to add new products, papers, models, datasets, or benchmarks. Keep entries concise and include both a paper link and a code/project link when available.

If you have any questions, feel free to contact [jianzhnie](https://github.com/jianzhnie).

---

## License

`Awesome-Text-To-Video` is released under the Apache 2.0 license.

---

## References

This list was compiled and updated using information from the following sources.

### Product Websites

- [OpenAI Sora](https://openai.com/sora)
- [Google DeepMind Veo](https://deepmind.google/technologies/veo/)
- [Runway](https://runwayml.com) • [Runway Help: Creating with Gen-4 Video](https://help.runwayml.com/hc/en-us/articles/37327109429011-Creating-with-Gen-4-Video) • [Runway Review 2026](https://aiunpacking.com/review/runway/)
- [Luma Dream Machine](https://lumalabs.ai)
- [Kling AI](https://klingai.com)
- [Hailuo AI](https://hailuoai.video)
- [Pika](https://pika.art)
- [Krea AI](https://www.krea.ai)
- [ByteDance Seedance](https://www.seedance.tv) • [Seedance 2.0 Global Release Guide](https://resource.digen.ai/bytedance-seedance-2-0-global-release-2026/) • [Seedance 2.0 Review](https://www.buildfastwithai.com/blogs/seedance-2-bytedance-ai-video-2026)
- [PixVerse](https://pixverse.ai/)
- [Morphic / Morph Studio](https://www.morphic.com/)
- [Hedra](https://www.hedra.com/)
- [Vidnoz AI](https://www.vidnoz.com/)
- [Steve.AI](https://www.steve.ai/)
- [Vidu](https://www.vidu.com/)
- [Lumiere Project Page](https://lumiere-video.github.io/)
- [Synthesia](https://www.synthesia.io)
- [HeyGen](https://www.heygen.com/)
- [DeepBrain AI](https://www.deepbrain.io)
- [Colossyan](https://www.colossyan.com/)
- [Elai.io](https://elai.io/)
- [D-ID](https://www.d-id.com/)
- [Hour One](https://hourone.ai/)
- [Creatify](https://creatify.ai/)
- [InVideo AI](https://invideo.io/)
- [Magic Hour](https://magichour.ai/)
- [videos.social](https://videos.social/)
- [Unsora](https://tryunsora.com)
- [Katechon Arc](https://arc.katechon.technology)
- [Pixwit](https://pixwit.ai)
- [RefVid](https://refvid.com)
- [Cicadas.ai](https://cicadas.ai)

### Open-Source Repositories

- [Wan 2.1](https://github.com/Wan-Video/Wan2.1)
- [HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)
- [CogVideo](https://github.com/THUDM/CogVideo)
- [Open-Sora](https://github.com/hpcaitech/Open-Sora)
- [Open-Sora-Plan](https://github.com/PKU-YuanGroup/Open-Sora-Plan)
- [LTX-Video](https://github.com/Lightricks/LTX-Video)
- [Mochi](https://github.com/genmoai/mochi)
- [Step-Video-T2V](https://github.com/stepfun-ai/Step-Video-T2V)
- [SkyReels-V2](https://github.com/SkyworkAI/SkyReels-V2)
- [MAGI-1](https://github.com/SandAI-org/MAGI-1)
- [Waver](https://github.com/FoundationVision/Waver)
- [VideoCrafter](https://github.com/AILab-CVC/VideoCrafter)
- [VGen / ModelScope T2V](https://github.com/ali-vilab/VGen)
- [Allegro](https://github.com/rhymes-ai/Allegro)
- [DynamiCrafter](https://github.com/Doubiiu/DynamiCrafter)
- [I2VGen-XL](https://github.com/ali-vilab/i2vgen-xl)
- [VideoComposer](https://github.com/ali-vilab/videocomposer)
- [Lumiere PyTorch](https://github.com/lucidrains/lumiere-pytorch)
- [AnimateDiff](https://github.com/guoyww/AnimateDiff)
- [Latte](https://github.com/Vchitect/Latte)

### Datasets, Benchmarks & Surveys

- [VBench](https://github.com/Vchitect/VBench)
- [T2V-CompBench](https://github.com/KaiyueSun98/T2V-CompBench)
- [T2VTextBench](https://arxiv.org/abs/2505.04946)
- [ChronoMagic-Bench](https://github.com/PKU-YuanGroup/ChronoMagic-Bench)
- [VideoEval](https://github.com/FlagOpen/FlagEval/tree/master/video)
- arXiv papers cited in the [Research Papers](#research-papers) section.
