# PowerTokens Video Studio

[English](README.md) | **简体中文**

免费开源 Video Studio **1.23**（[Windows 桌面端](../../releases/latest)、未签名、Apple 芯片和 Intel 芯片通用的 Mac Beta 应用，以及[网页版](https://powertokens.github.io/video-studio-web/)），支持 **Wan · Seedance · Kling 等** — 对话出片、AI 构思、Excel/CSV 批量、模型对比、分镜、应用内充值、安全恢复。

![演示：Wan 3.0 生成的片段](docs/images/demo.gif)

PowerTokens Video Studio 通过 [PowerTokens](https://powertokens.ai/zh-Hans?utm_source=github&utm_medium=oss&utm_campaign=video-studio) API 生成视频，适合需要一次生成大量片段（例如短剧分集），并希望中断后能恢复、不重复付费的用户。

如果觉得 Video Studio 有用，欢迎给本仓库点星，并关注 [@PowerTokens](https://github.com/PowerTokens)。

### 支持的模型

| 显示名 | 模型 ID | 限时折扣 / 公示价（无视频输入） | 文档 / 价格 |
|---|---|---|---|
| Wan 3.0 | `wan3.0-video` | — | [模型页](https://powertokens.ai/zh-Hans/models/wan3.0-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/ali/wan3.0-video-generation?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Wan 3.0 Prime | `wan3.0-video-prime` | — | [模型页](https://powertokens.ai/zh-Hans/models/wan3.0-video-prime?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/ali/wan3.0-video-generation?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Seedance 2.0 | `dreamina-seedance-2-0-260128` | 按分辨率约 $0.069–$0.778/s | [模型页](https://powertokens.ai/zh-Hans/models/dreamina-seedance-2-0-260128?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/byteplus/dreamina-seedance-2-0-text-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Seedance 2.0 Fast | `dreamina-seedance-2-0-fast-260128` | **限时 −50%** · ~~$0.121~~ → **$0.061**/s · ~~$5.6~~ → **$2.8**/百万 tokens | [模型页](https://powertokens.ai/zh-Hans/models/dreamina-seedance-2-0-fast-260128?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/byteplus/dreamina-seedance-2-0-fast-text-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Seedance 2.0 Mini | `dreamina-seedance-2-0-mini-260615` | **限时 −60%** · ~~$0.076~~ → **$0.031**/s · ~~$3.5~~ → **$1.4**/百万 tokens | [模型页](https://powertokens.ai/zh-Hans/models/dreamina-seedance-2-0-mini-260615?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/byteplus/dreamina-seedance-2-0-mini-text-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Seedance 2.5 | `dreamina-seedance-2-5-260628` | — | [模型页](https://powertokens.ai/zh-Hans/models/dreamina-seedance-2-5-260628?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/byteplus/dreamina-seedance-2-5-text-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| MiniMax H3 | `MiniMax-H3` | — | [模型页](https://powertokens.ai/zh-Hans/models/MiniMax-H3?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/minimax/minimax-h3/text-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Hailuo 2.3 | `MiniMax-Hailuo-2.3` | — | [模型页](https://powertokens.ai/zh-Hans/models/MiniMax-Hailuo-2.3?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/minimax/minimax-hailuo-2.3-text-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| Vidu Q4 Preview | `viduq4-preview` | — | [模型页](https://powertokens.ai/zh-Hans/models/viduq4-preview?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/vidu/viduq4-preview-image-to-video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |
| kling v3 | `kling-v3` | — | [模型页](https://powertokens.ai/zh-Hans/models/kling-v3?utm_source=github&utm_medium=oss&utm_campaign=video-studio) · [API](https://docs.powertokens.ai/zh-Hans/zmodelVideo/kling/kling-v3-text2video?utm_source=github&utm_medium=oss&utm_campaign=video-studio) |

> **限时折扣（核对日期 2026-10-21）：** Seedance 2.0 Fast **−50%**、Seedance 2.0 Mini **−60%**（模型页划线原价 + 现价）。上表其余模型当前无该促销。应用内估算按现价；实际扣费以 PowerTokens 账单为准。

在桌面端选择模型，CLI 使用 `--model`，MCP 工具传入 `model`，或在批量表格中增加可选的 `模型` / `Model` 列。各模型允许的时长、分辨率和画面比例不同；不合法的组合会在提交前被拒绝。

## 功能

- **支持中英文界面切换**：右上角「中文 / English」一键切换，立即生效并自动记住；首次启动跟随 Windows 显示语言，在 macOS 上跟随系统界面语言。
- **适用场景**：短剧分集批量生产（仍是核心用例）；也可做产品展示、口播与社交短视频。
- **接上一段**：批量导入可勾选，用上一段最后一帧作为下一段首帧（Seedance/Kling 用内嵌图片，Wan 需 live Key 验证）。Windows 与 Mac 安装包都内置截帧组件（Windows 上约增大 70–80 MB）。
- **对话**（独立页签，与「生成视频」并列）：用文本模型把拍什么聊清楚，再点「填进生成」（填入单条生成表）或「拆成批量」（拆进批量预览）。四个文本模型：`glm-4.7-flash`（免费默认）、`deepseek-flash`、`MiniMax-M2.7`、`glm-5.3-flash`。
- **生成页 AI 构思：** 在「生成视频」页点击「不会写？让 AI 帮我构思」，会带着当前提示词打开对话。应用方案后会填回生成表，并高亮有改动的字段。
- **从剧本生成**（仅批量导入页）：粘贴剧本或提纲，用同一套四个文本模型拆成多条提示词，载入预览表后再生成（免费默认 `glm-4.7-flash`）。
- **模型对比**：同一提示词发给 2–3 个模型（「模型对比」页、CLI `compare`、或 MCP `compare_videos`），并排查看状态并打开最好的文件。输出保存在 `compare/` 子目录，文件名为 `名称_模型简称.mp4`。
- **模型选择**：Wan 3.0、Wan 3.0 Prime、Seedance 2.0、Seedance 2.0 Fast（**−50%**）、Seedance 2.0 Mini（**−60%**）、Seedance 2.5、MiniMax H3、Hailuo 2.3、Vidu Q4 Preview、kling v3。时长 / 分辨率 / 比例控件会随模型切换。
- **单条生成**：提示词、时长、分辨率与比例（限制随模型变化），可选首帧、尾帧及参考图片 / 视频 / 音频链接和随机种子（视模型支持）；可从中英文提示词识别时长与比例；支持音频的模型默认开启原生音频。
- **Excel / CSV 批量生成**：一行一条，支持中英文表头，可选 `模型` / `Model` 列。旧模板仅有 `Prompt` 或旧表头 `Wan 3.0 Prompt` 仍可用。限定并发（生成 1–8、下载 1–4），按状态显示行颜色，可导出结果 CSV。
- **连续剧集的全剧人物设定**：一段人物设定自动加在每集 Prompt 前，保持人物一致。
- **按任务 ID 恢复**：轮询前先保存任务 ID；恢复只查询和下载，不会重新提交。
- **断点续传下载**：`.part` 临时文件，HTTP Range，并校验交界内容和文件大小。
- **Key 池**：可添加多个 Key，批量时按行轮换首选 Key。
- **不重复扣费**：只有在尚未获得任务 ID 且提交被明确拒绝时才换 Key；超时、5xx、结果不明确时都不会自动重试。
- **Key 加密保存**：默认只在内存中。Windows 上勾选记住后使用 DPAPI，绑定当前 Windows 账户；macOS 上写入登录钥匙串，只有当前 macOS 用户能读取。
- **应用内充值：** 登录后，顶栏积分入口会打开应用内结账。可选择套餐或输入自定义金额，支持信用卡和 PayPal；付款完成后积分会在应用内刷新。历史订单和发票仍会打开官网账单页。
- **应用内检查更新：** 启动时在后台检查 GitHub 最新 Release（最多每天一次）。如果有新版本，横幅提供「下载」或「稍后」。
- 可选命令行（`pt_wan.py`）和 MCP 服务（`mcp_server.py`）。

## 界面预览

| 生成视频 | 批量导入 | API Key |
|---|---|---|
| ![生成视频页](docs/images/screenshot-generate.png) | ![批量导入页](docs/images/screenshot-batch.png) | ![API Key 页](docs/images/screenshot-apikey.png) |

## 效果展示

以下片段均由本工具调用 Wan 3.0 生成，除裁剪并转为 GIF 外未做任何剪辑。点击展开可查看对应的完整提示词。

<table>
<tr>
<td align="center" valign="top"><img src="docs/images/showcase-seal.gif" width="220" alt="海边婚礼上的海豹"><br><sub><b>海边婚礼上的海豹</b></sub></td>
<td align="center" valign="top"><img src="docs/images/showcase-shopping.gif" width="220" alt="金毛逛超市"><br><sub><b>金毛逛超市</b></sub></td>
<td align="center" valign="top"><img src="docs/images/showcase-canyon.gif" width="220" alt="峡谷里的后院"><br><sub><b>峡谷里的后院</b></sub></td>
</tr>
<tr>
<td colspan="3" align="center" valign="top"><img src="docs/images/showcase-locker.gif" width="480" alt="更衣室走廊对白（英文台词、口型同步）"><br><sub><b>更衣室走廊对白（英文台词、口型同步）</b></sub></td>
</tr>
</table>

<details>
<summary>提示词：海边婚礼上的海豹</summary>

```text
生成一段10秒、9:16竖屏、1080P、24fps的超写实短视频。整体必须像真实手机或现场设备拍到的偶发事件，不要广告片感，不要3D动画感，不要卡通质感。使用自然光、真实材质、自然运动模糊、轻微手持抖动、自动曝光变化、偶尔对焦搜索和真实环境噪音。画面模拟1990年代末到2000年代初家庭DV/VHS：低分辨率、CCD噪点、轻微隔行扫描、过曝高光、自动白平衡漂移、明显手抖。节奏：0-2秒必须立刻出现最反常画面形成钩子；2-7秒让核心行为持续升级；7-10秒完成反转或围观者反应，结尾不要淡出。 主体与事件：低清海边婚礼录像，一只海豹爬到第一排。结尾爆点：新人亲吻时它用鳍连续拍打像在鼓掌。人物和动物动作必须符合真实物理规律，比例、阴影、接触关系、重力、毛发/皮肤/衣物运动都要可信。避免字幕、避免水印、避免品牌Logo。
```

</details>

<details>
<summary>提示词：金毛逛超市</summary>

```text
Subject: fluffy 6 month golden retriever puppy, tiny plain blue work apron, mini plastic kids shopping cart
Action: walking steadily pushing cart, suddenly freeze, sniff hard repeatedly, press wet nose on frosted glass, clear drool drip slowly down chin, flatten ears back, paw reach quietly for freezer handle
Environment: bright wide american warehouse supermarket aisle, stacked solid yellow cheese blocks inside glass freezer, blurred grocery shelves in background
Camera: eye level with puppy, vertical frame, close tracking shot
Motion: smooth follow movement, slow to complete stop when puppy freezes, hold static close up on drooling face for 3 seconds
Lighting: soft even overhead supermarket fluorescent, warm gentle highlight on cheese blocks
Texture: fluffy thick dog fur, frosted cold freezer glass, matte plastic cart, glossy drool
Emotion: serious dutiful at first, then overwhelmed hungry craving, silly adorable embarrassment
Style: cinematic warm realistic tiktok style, natural lighting, soft focus background
Avoid: no text, no watermark, no logos, no brand names, no UI screenshots, no human faces
Story: 系迷你员工围裙的小金毛正经推着儿童购物车沿货架巡走 → 路过冷柜时突然急刹停住，鼻头疯狂抽动嗅空气 → 扒住冷柜玻璃盯着码齐的芝士块，透明口水顺着下巴慢慢拉长滴落 → 耳朵唰地贴平脑袋，肉垫爪子偷偷伸向冷柜门把手
Audio: 温柔憋笑的青年女声，前半段压着平稳语气，看见口水时破功发出轻轻噗嗤笑，背景混超市滚轮声、隐约广播白噪音，配轻快软萌钢琴小旋律
```

</details>

<details>
<summary>提示词：峡谷里的后院</summary>

```text
10-second vertical photorealistic cinematic construction timelapse. A narrow canyon surrounded by towering red rock walls is transformed into a hidden backyard retreat. Real builders carry timber through the canyon, construct a raised deck, pergola, small plunge pool, stone fire pit and outdoor seating between the cliffs. Water fills the pool as sunset illuminates the canyon walls. Final shot: the builder sits beside the pool while warm light reflects off the red rocks. Sound design: timber impacts, drilling, stone placement, water pouring, fire crackling and canyon wind. No narration, no music. Final text: "Would you build a backyard inside a canyon?"
```

</details>

<details>
<summary>提示词：更衣室走廊对白（英文台词、口型同步）</summary>

```text
Cinematic 16:9 photorealistic American youth-drama scene, approximately 16 seconds long.

SETTING
Public athletic center corridor outside the locker rooms: cool fluorescent lights, painted concrete walls, metal lockers in soft background blur, wooden bench, scuffed floor, distant gym echo. Dry air, no steam, no shower. Daytime interior.

CHARACTERS
@male_lead: early 20s, handsome, damp hair freshly towel-dried, dark hoodie, sweatpants, towel over one shoulder, natural skin texture, photoreal face.
@female_lead: early 20s, casual jacket, fitted top, full-length pants, natural skin and hair, still faintly self-conscious but composed.

0-4 SECONDS
@female_lead waits by the lockers, arms loosely crossed. Footsteps approach. @male_lead enters frame from the locker-room door, stopping a polite distance away. Eye-level medium two-shot.
@female_lead (English, lip-synced, controlled): "Who's in the bet. Names."
@male_lead hesitates, jaw tight, eyes flicking away then back.

4-9 SECONDS
Preserve screen direction. Subtle handheld. Shallow depth of field.
@male_lead: "Kade. Miles. Jace. And… Tyler."
At "Tyler," @female_lead's eyes harden; she blinks once, absorbing the insult of being wagered on.
Background stays hallway lockers—no bathroom fixtures.

9-13 SECONDS
@female_lead (flat, quiet resolve): "Saturday. Midnight. They don't get a kiss."
@male_lead: "What do they get."
@female_lead's mouth almost curves—not a smile of joy, a plan: "A story. The one where their bet dies in public."

13-16 SECONDS
She walks past him down the corridor. Camera tracks her briefly, then pans to @male_lead turning after her, concerned, following at a half-step. No kiss. No shower. No intimate framing.

AUDIO & STYLE
Stabilized handheld, natural motion blur, shallow DOF. Clear English dialogue lip-synced. No music—only hallway ambience, distant gym thud, footsteps. Photoreal youth drama. No text, no watermark, no logos, no beauty filter, no CGI look.
```

</details>

## 快速开始（无需 Python）

1. 从 [Releases](../../releases/latest) 页面或[下载页](https://powertokens.github.io/video-studio-web/download.html)下载桌面应用：
   - **Windows：** `PowerTokensVideoStudio.exe`。EXE 没有代码签名，Windows SmartScreen 可能提示“Windows 已保护你的电脑”，点击「更多信息」→「仍要运行」。
   - **macOS（Apple 芯片和 Intel 芯片通用，未签名 Beta）：** `PowerTokensVideoStudio-macOS-arm64.dmg`。打开磁盘映像，把 `PowerTokensVideoStudio.app` 拖到「应用程序」。此安装包未签名、也未公证，窗口标题带有 **Beta**。第一次打开时，请右键该 App 并选择「打开」，或到「系统设置 → 隐私与安全性」点击「仍要打开」。
2. 点击顶栏「登录 PowerTokens」，默认 API Key 与积分会自动填入。需要手动粘贴时，到「API Key → 高级」。
3. 在「生成视频」写提示词、在「对话」聊拍什么，或在「批量导入」导入表格。

附带三集示例表格：`短剧批量示例模板.xlsx` / `产品批量示例模板.xlsx`（英文：`short-drama-batch-template.xlsx` / `product-batch-template.xlsx`）。在「批量导入」页可分别保存「短剧示例模板」与「产品示例模板」。列：`标题`、`时长(秒)`、`分辨率`、`画面比例`、`提示词` / `Prompt`（仅提示词列必填；旧表头 `Wan 3.0 Prompt` 仍可用）。可选 `模型` / `Model` 列接受模型 ID 或显示名。

### 命令行

```bash
python pt_wan.py estimate -d 5 -r 720p --model wan3.0-video
python pt_wan.py generate -p "一只猫在草地上奔跑" -d 5 -r 720p --model dreamina-seedance-2-0-fast-260128 -o out.mp4
python pt_wan.py compare --models wan3.0-video,dreamina-seedance-2-5-260628,kling-v3 -p "一只猫在草地上奔跑" -d 5 -r 720p -o ./out
python pt_wan.py storyboard --script outline.txt --out rows.xlsx --duration 8 --text-model glm-4.7-flash
```

可用 `--model` 指定模型。更多媒体参数见 `python pt_wan.py generate -h`。

## 登录 / 获取 API Key

大多数用户点击顶栏「登录 PowerTokens」（OAuth + PKCE）即可，默认 Key 与积分会自动填入。登录后，顶栏积分入口会打开应用内充值（信用卡或 PayPal），付款完成后积分会在应用内刷新。手动粘贴仍在「API Key → 高级」（[PowerTokens API Keys](https://powertokens.ai/zh-Hans/api-keys?utm_source=github&utm_medium=oss&utm_campaign=video-studio)）。

按量付费，无需手机号，一个 Key 可调用全部模型。

## 从源码运行

需要 Windows 和 Python 3.11+（安装时保留 Tcl/Tk，并勾选 “Add python.exe to PATH”），无需第三方库。双击 `Start.bat`，或运行 `python app.py`。

## 在 AI 助手中使用（MCP）

`mcp_server.py` 是一个小型 [MCP](https://modelcontextprotocol.io) 服务，可让 Claude Desktop、Cursor 等 AI 助手直接为你生成视频。它与桌面端使用同一套引擎（通过 `pt_wan.py` 调用），每个任务 ID（及其模型）都会保存，中断后恢复原任务而不是重新提交。AI 助手可使用这些工具：

用 `npx skills add PowerTokens/video-studio` 安装给编程助手用的 skill。

| 工具 | 作用 |
|---|---|
| `check_key` | 显示已配置的 API Key 数量（脱敏）以及服务是否就绪，不会访问接口。 |
| `estimate_cost` | 按 `duration_s`、`resolution` 和可选 `model` 估算费用。 |
| `generate_video` | 提交 `prompt`，可选 `duration_s`、`resolution`、`model` 和 `output` 保存路径；等待结果（最长约 1 小时）并下载 MP4。 |
| `resume_video` | 按 `task_id` 用原 Key（`key_index`，从 1 开始，默认 1）查询并下载已有任务到 `output`，不提交新生成。 |

工具说明和返回信息跟随工具的界面语言设置（中文或英文）。

**环境要求：** 需在源码目录中用 Python 3.11+ 运行（EXE 不包含 MCP 服务），并安装 MCP Python SDK（1.x 和 2.x 均可）：

```bash
pip install mcp
```

**API Key：** MCP 服务需要 PowerTokens API Key（[在此创建](https://powertokens.ai/zh-Hans/api-keys?utm_source=github&utm_medium=oss&utm_campaign=video-studio)）。通过环境变量 `POWERTOKENS_API_KEY` 传入；多个 Key 可用 `POWERTOKENS_API_KEYS`，以英文逗号分隔。两者都未设置时，使用 `python pt_wan.py config --add-key` 保存的 Key。桌面端保存的 Key 不会共享给 MCP 服务。

**配置 AI 助手：** 在 Claude Desktop（`claude_desktop_config.json`）或 Cursor（`~/.cursor/mcp.json`，或项目内的 `.cursor/mcp.json`）中添加：

```json
{
  "mcpServers": {
    "powertokens-video-studio": {
      "command": "python",
      "args": ["C:\\path\\to\\video-studio\\mcp_server.py"],
      "env": {
        "POWERTOKENS_API_KEY": "your-powertokens-api-key"
      }
    }
  }
}
```

请填写本仓库副本中 `mcp_server.py` 的完整路径；如果 `python` 不在 PATH 中，请填写 `python.exe`（或虚拟环境中 Python）的完整路径。macOS / Linux 上使用 `python3` 和类似 `/Users/you/video-studio/mcp_server.py` 的路径。修改配置后重启 AI 助手。Key 会保存在该配置文件中，请妥善保管。

**Docker：** 仓库中的 `Dockerfile` 只运行 MCP 服务（stdio，不含桌面端）：

```bash
docker build -t powertokens-video-studio-mcp .
docker run -i --rm -e POWERTOKENS_API_KEY=你的-powertokens-api-key -v "$PWD/videos:/videos" powertokens-video-studio-mcp
```

在 AI 助手配置中使用 `"command": "docker"`，参数与上面的 `run` 相同（保留 `-i`）。视频保存在容器内的 `/videos`，请挂载一个文件夹到此处，并使用 `/videos/scene1.mp4` 这样的输出路径。未配置 Key 时服务也能启动并列出工具，`check_key` 会显示尚未配置 Key。

提示：

- 建议让助手使用绝对路径作为 `output`，例如 `C:\Videos\scene1.mp4`；未指定时，视频会以 `wan_<id>.mp4` 保存在服务的工作目录中。
- 如果生成中断或超时，请让助手用任务 ID 调用 `resume_video`，而不是重新生成，这样同一任务只计费一次。

## 构建 EXE

在 Windows 上运行 `Build-EXE.bat`：创建构建环境、安装 PyInstaller、运行测试，生成带 PowerTokens 图标、已打包 `assets` 目录的 `dist\PowerTokensVideoStudio.exe`。

GitHub Actions 工作流 **Build Windows executable**（`.github/workflows/build-windows.yml`）会在推送 `v*` 标签或手动触发时构建同一个 EXE。该工作流没有改动。

## 构建 Mac 应用

在 Apple Silicon Mac 上运行 `./Build-Mac.sh`。脚本会创建构建环境、安装 PyInstaller、运行测试，并生成一个未签名的 universal2 应用，Apple 芯片和 Intel 芯片都能运行：

- `dist/PowerTokensVideoStudio.app`
- `dist/PowerTokensVideoStudio-macOS-universal.dmg`
- `dist/PowerTokensVideoStudio-macOS-universal.app.zip`

同时会写出内容完全相同的 `dist/PowerTokensVideoStudio-macOS-arm64.dmg` 和 `dist/PowerTokensVideoStudio-macOS-arm64.app.zip`，旧的下载链接仍然可用。

脚本不能在 Linux、Windows 或 Intel Mac 上构建。Intel Mac 运行的是同一份 universal2 安装包，只是不在 Intel Mac 上构建。**没有 Apple Developer ID 签名，也没有公证。** 不要添加签名证书来假装已经签名。PyInstaller 可能会加上临时的 ad-hoc 签名，以便 Apple Silicon 能启动程序；从网络下载后，Gatekeeper 仍会拦截。

第一次打开下载的应用时，任选一种方式：

1. 在 Finder 中右键（或按住 Control 点击）`PowerTokensVideoStudio.app`，选择「打开」，再确认一次「打开」。
2. 先尝试打开一次，然后到「系统设置 → 隐私与安全性」，点击「仍要打开」。

同样的说明会写入 `dist/GATEKEEPER.txt`，并放进磁盘映像。

GitHub Actions 工作流 **Build macOS app**（`.github/workflows/build-macos.yml`）在 `macos-15` Apple Silicon 运行器上执行。当 pull request 改动了 Mac 打包或桌面平台相关文件时，会在合并前构建一份未签名的预览包。同一份任务也可通过 **workflow_dispatch** 手动触发，或在推送 `v*` 标签时运行。构建完成后会用临时数据目录启动打包好的应用（不使用真实凭证，也不发起付费 API 调用）以确认可以打开，再上传 `.dmg`、`.zip` 和 Gatekeeper 说明。它只上传构建产物，**不会**创建 GitHub Release，也不修改 Windows EXE 工作流。这个工作流文件进入默认分支之后，Actions 页面才会出现手动运行入口。Linux 或 Windows 运行器无法生成这个二进制，不要用假的包代替。

网页版的[下载页](https://powertokens.github.io/video-studio-web/download.html)已同时提供 Windows 安装包和这个 Mac Beta 的 `.dmg`。

## 费用

费用由 PowerTokens 按所选模型、时长与分辨率计费。工具按界面上标注的检查日期时的公示价估算，实际扣费以 PowerTokens 账单为准。最新价格请查看上方[支持的模型](#支持的模型)链接。

## 安全说明

- API Key 只发送到配置的 API 主机（默认 `https://api.powertokens.ai`），跳转时会移除，不会发送到 CDN / 存储域名。
- 任务记录只保存 Key 指纹（SHA-256 前 16 位）和末 4 位，不保存完整 Key。
- 桌面端 Key 默认只在内存中。Windows 上勾选记住后用 DPAPI 加密；macOS 上写入登录钥匙串。其他系统只在本次运行中保留。
- **CLI 配置以明文保存 Key。** `python pt_wan.py config --add-key` 会把 Key 不加密地写入 Windows 的 `%LOCALAPPDATA%\PowerTokensWan\cli-config.json`，或 macOS 的 `~/Library/Application Support/PowerTokensWan/cli-config.json`（也可由 `PT_WAN_CONFIG` 指定）。在 Windows 上无法限制文件权限。建议使用环境变量 `POWERTOKENS_API_KEY` / `POWERTOKENS_API_KEYS`，并且不要把该文件提交到版本库。
- 带签名的视频下载链接会保存在本机任务记录中，下载完成后清空；如果下载一直没有完成，链接会保留，但链接本身会过期。
- 如需通过其他 HTTPS 网关访问，可设置 `POWERTOKENS_API_BASE`（仅限 HTTPS）。

Windows 上本机数据位于 `%LOCALAPPDATA%\PowerTokensWan`，macOS 上位于 `~/Library/Application Support/PowerTokensWan`（沿用旧版目录名，Windows 上已有记录可继续使用）。新视频默认保存在 Windows 的 `Videos\PowerTokensVideoStudio`，macOS 的 `~/Movies/PowerTokensVideoStudio`。

## 故障排查

**状态查询返回 HTTP 403？**
工具会继续用提交该任务的原 Key 查询，并尝试任务的下载地址。批量时该行先暂缓，其余行处理完后再用原 Key 查询一次。工具不会因 403 删除 Key。若持续出现，请在 PowerTokens 控制台查看该任务，稍后从任务记录继续。

**生成超时？**
每个任务本地最多等待 1 小时，到时会再尝试一次下载；无论结果如何都会保留任务 ID。在「任务记录 / 恢复」页选中任务，点击「继续查询选中任务」即可。请不要直接重新生成，以免重复扣费。

**点了「停止等待」，任务取消了吗？**
没有。只是停止本机等待，任务仍在云端继续并可能计费，可在任务记录里找回。

**批量行显示「提交结果未知」？**
工具无法确认任务是否已创建，因此不会自动重新提交。请在 PowerTokens 控制台找到该任务 ID，选中该行后点击「关联已有任务 ID」。

完整说明见 [使用说明.md](使用说明.md)，版本历史见 [CHANGELOG.md](CHANGELOG.md)。

## 常见问题

### 为什么有的文件名还写着 Wan？

内部名称如 `pt_wan.py` 与数据目录 `%LOCALAPPDATA%\PowerTokensWan` 为兼容已有安装、任务记录与已保存 Key 而保留。产品名称为 PowerTokens Video Studio。


### 可以为每个 API Key 限制花费吗？

可以。在 [API Keys](https://powertokens.ai/zh-Hans/api-keys?utm_source=github&utm_medium=oss&utm_campaign=video-studio) 页可为每个 Key 设置额度和到期时间。本工具的 Key 池中，某个 Key 额度用完或过期后会自动换下一个；已经拿到任务 ID 的提交不会再次扣费。

### PowerTokens Video Studio 是什么？

PowerTokens Video Studio **1.23** 是一款免费开源（MIT）的桌面工具，支持 Windows，以及未签名的 Mac（Apple 芯片和 Intel 芯片通用），另有[网页版](https://powertokens.github.io/video-studio-web/)，通过 PowerTokens API 批量生成 AI 视频。支持 Seedance 2.0 Mini（**−60%**）、Wan 3.0、Wan 3.0 Prime、Seedance 2.0 / Fast（**−50%**）、Seedance 2.5、MiniMax H3、Hailuo 2.3、Vidu Q4 Preview、kling v3 等，以及对话出片、生成页 AI 构思、Excel / CSV 批量导入、模型对比、分镜、应用内充值、应用内检查更新、按任务 ID 恢复，并避免重复扣费。
### 可以用 Excel 表格批量生成视频吗？

可以。在「批量导入」页导入 Excel 或 CSV 文件，一行对应一条视频；只有 `提示词` / `Prompt` 列是必填的（旧表头 `Wan 3.0 Prompt` 仍可用），中英文表头均可识别。可选 `模型` / `Model` 列按行指定模型。生成并发可设为 1–8，结果可导出为 CSV。

### 做 AI 短剧时，如何让多集的人物保持一致？

填写全剧人物设定：同一段人物设定会自动加在每集提示词前面，让每一行都使用相同的角色。附带的三集示例表格可以直接参考格式。

### 生成中断了，会重复扣费吗？

只要选择恢复而不是重新生成，就不会。轮询前会先保存任务 ID，恢复时只查询和下载原任务；只有在尚未获得任务 ID 且提交被明确拒绝时才会换 Key，超时和 5xx 错误都不会自动重试。

### 能在 Claude Desktop、Cursor 等 AI 助手里生成视频吗？

可以。`mcp_server.py` 是一个 MCP 服务（已[收录于 Glama](https://glama.ai/mcp/servers/PowerTokens/video-studio)），为 Claude Desktop、Cursor 等支持 MCP 的助手提供 `check_key`、`estimate_cost`、`generate_video`、`resume_video`、`list_models` 和 `compare_videos` 这些工具。可在源码目录用 Python 3.11+ 并执行 `pip install mcp` 后运行，也可使用仓库中的 `Dockerfile`（详见[在 AI 助手中使用（MCP）](#在-ai-助手中使用mcp)）。

### 支持 macOS 或 Linux 吗？

Windows 可以，Apple 芯片和 Intel 芯片的 macOS 也可以。Mac 安装包是未签名的 `.app`，放在 `.dmg` 里（同时提供一份 `.zip`），没有经过公证。从网络下载后，Gatekeeper 会拦截第一次打开：请在 Finder 中右键该 App 并选择「打开」，或到「系统设置 → 隐私与安全性」点击「仍要打开」。安装包本身不需要安装 Python。没有 Linux 桌面安装包。浏览器里还有[网页版](https://powertokens.github.io/video-studio-web/)。MCP 服务可在 macOS、Linux 上用 Python 3.11+ 运行，也可在任意系统上通过 Docker 运行。

### 如何获取 PowerTokens API Key？模型怎么计费？

在 [PowerTokens](https://powertokens.ai/zh-Hans/api-keys?utm_source=github&utm_medium=readme&utm_campaign=faq) 注册并创建 Key 即可，一个 Key 可调用平台上的所有模型，支持信用卡或 PayPal 付款（见[快速入门](https://docs.powertokens.ai/zh-Hans/guides/powertokens-quickstart?utm_source=github&utm_medium=readme&utm_campaign=faq)）。计费因模型而异，请查看[支持的模型](#支持的模型)链接获取最新价格与 API 说明。

## 开发

```bash
python -m unittest discover -s tests -v
```

测试使用模拟响应，不会调用真实接口。界面测试在 Windows 上运行，其他系统可设置 `PT_GUI_TESTS=1`。

## 许可证与社区

MIT，见 [LICENSE](LICENSE)。

**商标说明：** MIT 许可证仅适用于代码。PowerTokens 名称和 Logo 是 PowerTokens 的商标，不在授权范围内。如需 fork 或再发布本项目，请使用其他名称和 Logo，并且不要暗示其为 PowerTokens 官方产品。

问题与反馈：[Discord](https://discord.gg/JtgtRdhJVS) 或 [Issues](../../issues)。

作者：[@uselesssoso](https://github.com/uselesssoso)，由 [PowerTokens](https://powertokens.ai/zh-Hans?utm_source=github&utm_medium=oss&utm_campaign=video-studio) 出品。
