# Changelog

All notable changes to PowerTokens Video Studio. Versions before 1.10 were released as "PowerTokens Wan".

## Unreleased

## [1.23](https://github.com/PowerTokens/video-studio/releases/tag/v1.23.0) - 2026-12-09

- **The Mac app now runs on both Apple silicon and Intel Macs.**

## [1.22](https://github.com/PowerTokens/video-studio/releases/tag/v1.22.0) - 2026-12-03

- **Seedance 2.0 Mini is the default model.** The model picker leads with Mini, matching the web app; Wan 3.0 stays available and older records still resume as Wan.
- **Top-up and re-login beside errors.** When chat, AI planning, script split, storyboard or batch hits a credit shortfall, a plain message and a Top up button open the in-app package picker; an expired sign-in shows Sign in again. Raw HTTP 401/402 text is no longer shown.
- **Quieter free chat.** A billing rejection on the free text model no longer exposes upstream billing detail.
- **Less analytics volume.** Session and surface events are reduced; payment and generation funnel events are unchanged.
- The Apple Silicon Mac app remains an unsigned Beta.

## [1.21](https://github.com/PowerTokens/video-studio/releases/tag/v1.21.0) - 2026-11-25

- **Generate credit gate.** Generate stays disabled when the estimated cost exceeds the signed-in balance, with a tip that can open in-app top-up. The prompt can be cleared, and Chat history is persisted.
- **Top-up sign-in reconfirm.** The plan picker opens first; if sign-in is needed, the dialog asks for confirmation before login and can resume the intended package after return.
- **Official $5 package id 35.** The fixed $5 plan uses official package 35. Custom amounts, including 5, stay on package 33. The payment body is still `{amount, package_id, payment_channel}`.
- **Payment outcomes and model attribution.** Paid or cancelled checkout is recorded even after the dialog closes. Model-invocation requests send `X-Client`; payment APIs do not.
- **Login key ownership and confirmation.** Logout removes login-issued API keys. Chat and Generate login gates ask for confirmation first and classify auth failures more clearly.
- Analytics cover the credit gate, prompt Clear (including Chat 清空对话), chat plan-ready and need-login, and top-up reconfirm, without prompts, balances, order numbers, or checkout URLs.
- The Apple Silicon Mac app remains an unsigned Beta.


## [1.20](https://github.com/PowerTokens/video-studio/releases/tag/v1.20.0) - 2026-11-19

- **Official PayPal checkout.** In-app top-up can open the official PayPal checkout page.
- **Payment failure diagnostics.** The payment funnel records package and channel choices, opening checkout, create failures (VALIDATION or UNKNOWN), and a successful return to the app, without amounts, order numbers, or checkout URLs.
- **Country-only location.** New usage events can be broken down by country. The app no longer turns GeoIP off; city, coordinates, and IP are still omitted, and earlier events cannot be backfilled.
- **AI planning from Generate.** A “let AI help me plan” control on the Generate tab opens Chat with the current prompt. Applying a plan card fills the Generate form and highlights the fields that changed.
- **Web-style header and tabs.** Header account controls use stadium pills aligned with the web chrome. The main tab strip follows the current web notebook tabs: equal width, `#c5ddd6` borders, a selected tab in `#eaf6f2` with a 2px `#53b2a5` underline, and a hover tint.
- The Apple Silicon Mac app remains an unsigned Beta.

## [1.19](https://github.com/PowerTokens/video-studio/releases/tag/v1.19.0) - 2026-11-17

- **Funnel and credit analytics on Windows and Mac.** Adds login sources, repeat and after-success tracking, per-job cost (`quota_spent`), and update-check events.
- The Apple Silicon Mac app remains an unsigned Beta.

## [1.18](https://github.com/PowerTokens/video-studio/releases/tag/v1.18.0) - 2026-11-12

- **Checkout packages.** Default to the recommended fixed $5 preset (5000 credits); keep $20 and $50, retain Custom for a typed amount, and remove $200.

- **Feedback email.** Keep the tips-card link and add `service@powertokens.ai` email links to the persistent desktop footer and beside payment history / invoices.

- **Delisted text model.** `seed-1-6-flash-250715` is being taken off the official PowerTokens catalog. Chat and Batch **From script** now share four models, in order: `glm-4.7-flash` (free default), `deepseek-flash`, `MiniMax-M2.7`, `glm-5.3-flash`. A saved selection of the removed model falls back to `glm-4.7-flash`.

- **In-app update check.** On startup the desktop app checks the latest GitHub release in the background (at most once every 24 hours). If a newer version is available, a non-blocking banner offers Download or Later. Windows saves the official EXE to the Downloads folder and can quit to open it; macOS downloads the official arm64 DMG and can open the installer. If a download fails after the user asked for it, the banner offers a retry. Network errors during the silent check are not shown. This is the first version that can check for later releases from inside the app; already-installed 1.17 and earlier still need a one-time manual download of 1.18.

## [1.17](https://github.com/PowerTokens/video-studio/releases/tag/v1.17.0) - 2026-11-12

- **Unsigned macOS Beta (Apple Silicon).** The Mac package is a public unsigned Beta. There is no Apple Developer ID signature and no notarization, and none is planned until an Apple Developer account exists. The window title shows **v1.17 Beta**. Gatekeeper blocks a downloaded copy until you right-click the app and choose **Open**, or use **System Settings → Privacy & Security → Open Anyway**. The same note is in `GATEKEEPER.txt` inside the `.dmg`. The packaged app does not need Python. Windows EXE scripts and workflows are unchanged. The Mac build workflow still does not create a GitHub Release by itself.
- **Mac and English tab labels.** English, Spanish, and Portuguese tab names are shorter so all six tabs fit on a typical Mac window. On macOS, history and batch copy shortcuts use Command (and the on-screen hint says Command, not Ctrl).
- **macOS folders and open.** App data is `~/Library/Application Support/PowerTokensWan`. New videos default to `~/Movies/PowerTokensVideoStudio`. Open-folder actions use the macOS `open` command. Windows still uses `%LOCALAPPDATA%\PowerTokensWan`, `Videos\PowerTokensVideoStudio`, and `os.startfile`.
- **Remember key on macOS** writes the key pool to the login Keychain for the current user. Windows still uses DPAPI. The checkbox copy follows the system you are on.
- First launch follows the macOS UI language (`AppleLanguages`) as well as the Windows display language. The Mac window font stays PingFang SC.
- **Mac preview builds on pull request.** The **Build macOS app** workflow now also runs on a pull request that touches Mac packaging or desktop platform files, on the `macos-15` Apple Silicon runner, and smoke-launches the packaged app with a throw-away data folder. It still does not publish a GitHub Release.
- **Mac acceptance on CI.** The same workflow now runs a longer acceptance pass on the Mac runner: real login-Keychain write/read/update/delete with an isolated dummy item, EN/ZH tab screenshots, bundled ffmpeg frame extraction, and a clearly labeled local HTTPS simulation of generate/poll/download. It does not perform a real PowerTokens login or a paid generation. A Windows unit-test workflow covers DPAPI and native Tk regressions on the same pull request.
- **Optional anonymous usage analytics (PostHog).** After a first-run consent choice, the app can send allowlisted events. Consent defaults to unset (no identifiers, no queue, no traffic) until the user accepts or declines; consent is still required. Prompts, API keys, tokens, media, email, and raw errors are never sent. Shipped events are tagged `environment=production`. Automatic save after a successful generate is `generation_success`, not `video_download`. The Mac package uses the same consent prompt and event set as Windows. Release Mac builds bake the public capture token the same way the Windows EXE does.
- Desktop events in this release: session duration (`session_end` with duration and active time), `billing_click` (opens the official site; this is not a payment confirmation), login start / fail / logout, surface opens, key verify, language, and `input_mode` (`t2v` or `i2v`). Chat still records Send vs a completed model reply (`chat_submit` / `chat_success` / `chat_failed`, no message text), plus generation start/success/failure and an explicit download-from-link.
- The companion web 1.17 release also records an add-to-home-screen offer, click, accepted, and a later standalone launch, plus clicks on the desktop-download CTA. iOS add-to-home-screen cannot be confirmed at add time (no `accepted` event there). There is no social-share feature to instrument on either client.

## [1.16](https://github.com/PowerTokens/video-studio/releases/tag/v1.16.0) - 2026-11-09

- **Chat and From script text models.** Dropped `qwen3-max` (the chat endpoint does not serve it). Chat and Batch **From script** share five models: `glm-4.7-flash` (free default), `seed-1-6-flash-250715`, `deepseek-flash`, `MiniMax-M2.7`, `glm-5.3-flash`. A saved choice of the removed model falls back to `glm-4.7-flash`.
- **Sign in when nothing is saved.** Chat Send, Generate, Compare, and Batch start open PowerTokens login when there is no OAuth session and the key pool is empty. The draft stays, and pasting a key is not the main next step. On the Generate tips card, Sign in stays the accent button; Already have a key? is a quiet link to API Key → Advanced.
- **A saved key is enough.** Chat, Generate, Compare, and Batch still run from any key in the pool, with or without an OAuth session. Signed in with an empty pool opens API Key → Advanced and does not start login again.

## [1.15](https://github.com/PowerTokens/video-studio/releases/tag/v1.15.0) - 2026-11-06

- **Signup and OAuth force the Video Studio UTM suite.** Desktop jumps to PowerTokens signup, OAuth authorize, API key register, and the quota-tip link now force `utm_source=videostudio&utm_medium=app&utm_campaign=video-studio` (`utm_content=app.signup` or `app.oauth_authorize`). An ad last-touch can no longer replace those fields; click ids still forward. Billing is unchanged. GitHub release, EXE, and template URLs stay without UTM.

## [1.14](https://github.com/PowerTokens/video-studio/releases/tag/v1.14.0) - 2026-11-03

- **Desktop Chat tab (对话).** New main tab next to Generate: talk with a text model to refine what to shoot, then **Fill Generate** (prefill the single-clip form) or **Split to batch** (reuse storyboard split into Batch preview). Five shared text models: `glm-4.7-flash` (free default), `seed-1-6-flash-250715`, `deepseek-flash`, `MiniMax-M2.7`, `glm-5.3-flash`. Batch **From script…** uses the same five options.
- **Chat action row layout.** Send / Clear / Fill Generate / Split to batch use the shared Flow layout (no pack/grid clash on narrow windows).

## [1.13](https://github.com/PowerTokens/video-studio/releases/tag/v1.13.0) - 2026-11-03

- **Desktop OAuth sign-in (PKCE).** Header **Sign in with PowerTokens** opens the system browser (`powerbaze_desktop_v1`, loopback callback). On success, userinfo default key goes into the key pool, name + credits show in the header, and the app lands on **Generate**.
- **OAuth authorize UTM (required).** Authorize URL carries last-touch UTM (defaults `videostudio` / `app` / `video-studio`) plus `utm_content=app.oauth_authorize`. First/last touch persist in local `utm.json`.
- **Credits chip → billing with product-forced UTM.** Header credits open powertokens.ai billing with forced `utm_source=videostudio&utm_medium=app&utm_campaign=video-studio&utm_content=app.billing`; click ids still forward.
- **Key verification matches web.** Advanced paste **Verify & save** (`GET /v1/models`) before writing the pool.
- **Download jump (web).** Public Windows downloads should go through `https://powertokens.github.io/video-studio-web/download.html` so inbound UTM is captured before the EXE redirect (see web companion + `BUILD-NOTES.md`).

- **Seedance 2.0 + Mini in catalog** (merged via #3). Model picker includes Seedance 2.0, Seedance 2.0 Fast, and Seedance 2.0 Mini alongside 2.5.
- **Docs: promo prices called out.** README (EN/ZH) and `使用说明.md` show Seedance 2.0 Fast **−50%** (~~$0.121~~ → $0.061/s) and Mini **−60%** (~~$0.076~~ → $0.031/s), checked 2026-10-21 against live model pages. No invented promos for other models.

- **Community files.** Added `CONTRIBUTING.md` (bug reports, running from source on Windows, tests, pull requests), `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1), `SECURITY.md` (private reporting, keeping API keys out of public posts), issue forms for bugs and feature requests with links to Discord and the docs, and a pull request template.
- **README showcase.** A gallery of sample clips with the prompts that produced them.
- **README: using the MCP server with AI assistants.** Setup for Claude Desktop and Cursor, the four tools, and how API keys are passed.
- **Docker image and Glama listing for the MCP server.** New `Dockerfile` (Python 3.12 slim, `pip install mcp`, runs `mcp_server.py` over stdio as a non-root user; videos go to `/videos`) and `glama.json` (maintainer `PowerTokens`) so the server can be listed and checked on [Glama](https://glama.ai/mcp/servers). The server starts and lists its tools without an API key. The READMEs show how to build and run the image. The desktop app and the EXE are unaffected.
- **MCP server works with MCP Python SDK 2.x.** SDK 2.x renamed `FastMCP` to `MCPServer` (`mcp.server.mcpserver`), so `mcp_server.py` failed to start with `ModuleNotFoundError: No module named 'mcp.server.fastmcp'` after a plain `pip install mcp`. It now uses `MCPServer` when available and falls back to `FastMCP` on 1.x; the four tools (`check_key`, `estimate_cost`, `generate_video`, `resume_video`) and their parameters are unchanged. The READMEs now say `pip install mcp` instead of pinning `mcp<2`. The desktop app and the EXE are unaffected.

## [1.12](https://github.com/PowerTokens/video-studio/releases/tag/v1.12) - 2026-10-05

- **Multi-model generation.** Choose Wan 3.0 (default), Wan 3.0 Prime, Seedance 2.0 Fast, Seedance 2.5 or kling v3 in the desktop app, CLI (`--model`) and MCP (`model` on `generate_video` / `estimate_cost`). A short bilingual description under the model picker explains best use and limits.
- **Single-video UX.** Advanced media/seed fields fold into **高级设置 / Advanced** (collapsed by default) so **生成视频** stays on the first screen. Neutral prompt examples; Wan blurb no longer leads with short-drama; subtitle is “Multi-model AI video generation”.
- **Batch wording and product template.** Shared-description field renamed; batch intro is “generate many videos from a spreadsheet”; new product sample templates alongside the short-drama ones.
- **Continue from previous clip.** Optional Batch / From-script checkbox chains rows: N+1 uses N’s last frame as the next opening frame (Seedance/Kling via embedded image; Wan tries a data URL — live-key verify). Sequential submit; downloads stay concurrent. Resume never resubmits a saved task ID. Windows EXE bundles `imageio-ffmpeg` (**~70–80 MB** larger) so frame extraction works without a system install. Chain is **off by default**; the handoff frame is taken ~0.5s before the end and saved as `<clip>_chain_frame.jpg` beside the video.
- **First-run tips.** Three-step onboarding on the Generate tab (dismissible; reopen from **Tips**). Links to the API Key tab and the PowerTokens API Keys page. In-app links use `utm_medium=app`; README links use `utm_medium=oss`.
- **English UI pass.** Shortened awkward labels and truncation-prone strings across tabs and dialogs.
- **From script (Batch only).** Optional **从剧本生成 / From script…** builds clip prompts via PT chat (`glm-4.7-flash` free default). Loads into the batch preview. CLI: `pt_wan.py storyboard`.
- **Key pool exhaustion.** Keys that return quota / expired / rate-limit errors (HTTP 402 / 429 and related messages) are marked exhausted for the run; the next key is tried. A Task ID already returned is never resubmitted. If every key is exhausted, the batch pauses with a clear message. The API Key tab tip links to PowerTokens key limits.
- **Compare models.** New Compare tab / `pt_wan.py compare --models a,b,c` / MCP `compare_videos`: one prompt to 2–3 models, per-model auto-snap notices, combined cost estimate, side-by-side results, outputs as `name_model-short.mp4` under a `compare/` folder, and a shared `compare_id` in History.
- **Auto-adjust on model switch.** Duration, resolution and aspect ratio snap to the nearest values the new model supports, with a short notice. Batch import rows with unsupported params stay unsubmitted and show a clear per-row warning with suggested values (legacy templates keep working).
- **`list_models`.** CLI `--list-models` / `list-models` subcommand and an MCP `list_models` tool return IDs, display names and descriptions.
- Optional `Model` column in Excel / CSV batch import; sample templates use a generic `Prompt` column (legacy `Wan 3.0 Prompt` still accepted).
- Cost estimates follow each model's list price; the existing Wan 3.0 limited-time discount logic through 2026-10-07 is unchanged.

## [1.11](https://github.com/PowerTokens/video-studio/releases/tag/v1.11) - 2026-09-30

- **English interface.** The whole app (all tabs, dialogs, status messages, batch states, the CLI and the MCP tool descriptions) is now available in English as well as Chinese. Switch with the **中文 / English** toggle in the top-right corner; it applies immediately (your prompt, keys and imported batch are kept) and is remembered in `%LOCALAPPDATA%\PowerTokensWan\settings.json`. On first launch the app uses Chinese when the Windows display language is Chinese, English otherwise. The Chinese wording is unchanged.
- English subtitle "Wan 3.0 batch video generation"; the discount badge reads "Wan 3.0 limited-time discount until Oct 7" and still hides itself after 2026-10-07.
- **English duration detection**: "10s", "10 sec", "10 seconds", "a ten-second clip", "total length 15s", "15 seconds total", "make a 12s video", and shot timelines such as "0-3s", "0s-3s" or "00:00-00:03". The same priority applies as before (stated total > duration at the start > other standalone duration > end of the shot timeline; clamped to 2–30 s). Timecode timelines ("00:00-00:03 …") and "0秒-3秒" style ranges now also work in Chinese prompts. Decades such as "1980s" or "the 80s" are not mistaken for durations.
- **English spreadsheets**: batch import accepts English column headers (`Wan 3.0 Prompt` / `Prompt`, `Duration (s)` / `Duration` / `Length`, `Resolution`, `Aspect ratio` / `Ratio`, `Title` / `Name`, `ID`) and duration cells such as "8 sec". New English sample `short-drama-batch-template.xlsx`; **Save sample template…** on the Batch import tab saves the sample in the current interface language (both samples are bundled in the EXE).
- A shared character setting written in English is added as "[Series characters] … [This episode] …"; anything containing Chinese keeps the original 【全剧固定人物设定】 labels. The batch identity is computed the same way for both, so re-importing an existing batch never resubmits finished rows.
- Batch table columns widen to fit their headings.
- CI: a **UI screenshots** job launches the app in both languages on the Windows runner (dummy key, throw-away data folder), captures every tab and reports any clipped button or label (`tools/capture_screenshots.py`). The build job checks that both sample spreadsheets are bundled.
- English screenshots in README.md; the Chinese screenshots in README.zh-CN.md are refreshed for 1.11 (showing the language toggle).

## [1.10](https://github.com/PowerTokens/video-studio/releases/tag/v1.10) - 2026-09-30

Fixes after the first 1.10 build:

- Main tabs: the selected tab (生成视频, 批量导入, 任务记录 / 恢复, API Key) no longer shrinks and drops below the others. The clam theme's own selected-tab padding (6 4 6 2) overrode ours; all tab states now use the same padding (20×12) and font, and the selected tab stands out only by its teal text on a light-teal background.
- Prompt duration detection: a total at the start of the prompt ("16秒，16:9横屏…"), "时长：16秒" or "total 16s" is now used even when the prompt also contains shot ranges ("0-5秒 … 10-16秒"). Previously such prompts were refused. With only shot ranges, the duration is taken from the end of the timeline and the hint says so. Values outside 2–30 s are clamped with a note. Conflicting totals are still refused.
- The recognition hint now reads e.g. "已识别：16 秒 · 16:9".
- The Wan 3.0 discount ($0.04/s 720P, $0.08/s 1080P) is applied through 2026-10-07 (local date). From 2026-10-08 the desktop, batch and CLI estimates switch to the regular price ($0.10 / $0.20), the "原价" note disappears and the discount badge is hidden. The badge reads "Wan 3.0 限时折扣至 10 月 7 日".

- Renamed to **PowerTokens Video Studio**; subtitle "Wan 3.0 视频批量生成". EXE is now `PowerTokensVideoStudio.exe`.
- Redesigned interface (light theme, cards, responsive two-column layout, wrapping action buttons).
- Official PowerTokens logo in the header, as the window icon and as the EXE icon.
- Batch table rows are colored by status (completed / running / failed / pending).
- Cost estimates use the current PowerTokens Wan 3.0 price (checked 2026-09-30) and show the regular price during the discount.
- The API address is defined once (`API_BASE`) and can be overridden with the `POWERTOKENS_API_BASE` environment variable (HTTPS only). The API Key is only ever sent to that host.
- User-Agent is now `PowerTokensVideoStudio/1.10`; the MCP server is named `powertokens-video-studio`.
- Default output folder for new videos is `Videos\PowerTokensVideoStudio`. The data folder `%LOCALAPPDATA%\PowerTokensWan` is unchanged, so existing task records and saved keys keep working.
- Wording: "停止等待" replaces "停止本地等待"; the media note mentions image / video / audio links.
- Added MIT license, English and Chinese READMEs, and a rewritten user guide.
- Tests read and write files as UTF-8, so the suite passes on Windows.

## 1.9

- Optional shared character setting for batch imports (added in front of every episode prompt; remembered per spreadsheet).
- "Register / get API Key" button that opens the PowerTokens website.
- Unified cost estimate across desktop, CLI and MCP.
- Three-episode sample spreadsheet `短剧批量示例模板.xlsx`.

## 1.8

- Status queries always use the key that submitted the task.
- In batches, a task whose status query returns HTTP 403 is set aside and queried once more with its original key after the other rows finish. A second 403 pauses the row; it is never resubmitted.

## 1.7

- Multi-select and copy Task IDs (Ctrl+C, "copy selected", "copy all") in the history and batch tables.
- When a finished task returns `metadata.url`, the video is downloaded from that link automatically.

## 1.6

- Recognizes `completed`, `succeeded` and `success` as finished states.
- Failed status queries (429, 5xx, network errors, missing status) are counted and retried with 10 / 20 / 40 / 60 s backoff; after 6 consecutive failures polling pauses and the Task ID is kept.

## 1.5

- Resuming a download no longer discards the partial file when switching to a direct video link; the 64 KB overlap is compared before appending.
- "Resume from video link" in the task history page.

## 1.4

- Resumable downloads (`.part` file, HTTP Range, ETag / Last-Modified / size checks).
- Separate download concurrency (1–4) for batches.

## 1.3

- Storyboard-aware duration detection ("总时长" and "生成一段 10 秒" outrank shot ranges such as 0-2秒).
- Batch import from `.xlsx` / `.csv` with bounded concurrency, key rotation, pause / resume and CSV export.

## 1.2

- Every new request sends `generate_audio: true` (native audio).

## 1.1

- Any key format accepted; pasted `Bearer` prefixes, quotes and invisible characters are cleaned.
- Duration and aspect ratio can be detected from the prompt.

## 1.0

- First Windows desktop release: single video generation, task history and resume by Task ID.
- Task IDs are saved before polling; uncertain submissions are never retried automatically, and keys are switched only after an explicit rejection before a Task ID exists.
- Streamed downloads in 1 MB chunks with MP4 header and length checks; the API Key is not sent to other hosts or across redirects.
