---
name: ink-shortfilm-local-h3
display_name: 国风水墨短片本地实拍（MOSS + H3）
display_name_en: Local Ink-Wash Short Film Pipeline (MOSS-Image + MiniMax H3)
description: 在本机 FreeVideo 引擎上，用 MOSS-Image 布局 JSON 精确控位出首帧、MiniMax H3 I2VA 逐镜生成视频、PyAV 完成拼接配乐与检查，端到端制作国风水墨 AI 短片。当用户要求做水墨/国风/宣纸风 AI 短片、用本地 H3 生成多镜头故事短片、要求精确控制首帧站位与道具数量、或反馈水墨跑偏成彩铅/3D、道具多生、跨镜服装/形象不连贯、时间跳跃难读、PyAV 合成取不到音频时，应使用本 skill。内含 RTX 3070 8GB 实测参数、MOSS 布局规范、FreeVideo H3 提示词结构、两轮审核流程与可复用脚本。
description_zh: 本机 MOSS-Image + MiniMax H3 端到端制作国风水墨短片，含精确控位、逐句对齐、审核与 PyAV 后期。
description_en: End-to-end local Chinese ink-wash short film pipeline with MOSS-Image layout control, MiniMax H3 I2VA, review gates, and PyAV post-production.
category: video
version: 1.0.0
author: WorkBuddy
agent_created: true
---

# 国风水墨短片本地实拍（MOSS-Image + MiniMax H3）

## Overview

把「故事创意」变成可直接交付的 30 秒国风水墨 MP4，全程跑在本机 FreeVideo 引擎上，不调用云端生图/生视频。核心价值来自《一碗饭》实测：把**精确控位、跨镜连贯、提示词与实帧对齐、审核闸门、PyAV 后期踩坑**固化为可复用的流程和脚本，避免同类错误反复出现。

与已有 skill 的分工：
- `ai-video-director` 负责故事与镜头的导演方法论；
- `h3-prompt-writing` / `freevideo` 负责 H3 提示词与引擎调用规范；
- 本 skill 负责**本机落地执行**：MOSS 布局控位、实帧校准、批量提交、后期合成与验收。
- 若涉及自有 IP 角色（`@王软软`、`@熊宝`），形象 100% 由参考图定义，禁止添加外貌/体型/服装形容词，沿用 `@` 引用句柄，且 `@` 句柄不可朗读或显示为文字。

## When to Use

- 用户要做国风 / 水墨 / 宣纸留白风格的 AI 短片或绘本动画。
- 用户明确要求「本地 H3」「FreeVideo 本地生成」或需要多镜头 I2VA 批量出片。
- 用户要求精确控制首帧里人物/道具的站位、数量、朝向。
- 用户反馈：水墨跑偏成彩铅/3D/淡彩、道具多生（如两只碗画成三只）、猫/人跨镜换装、提示词与画面朝向打架、时间跳跃看不懂、PyAV 抽不出音频。

## Workflow

### 1. 探测本机环境（先做，不得跳过）

运行 `scripts/fv_cli.py status`，确认 8188 端口、Python 环境、模型与 LoRA 就绪；再跑 `guide` / `capabilities` / `schema` 拿到真实字段与规格。`--root` 含空格时必须整体加引号。本机无独立 ffmpeg/ffprobe，全部视频处理用统一 Python 环境的 PyAV。详见 `references/local-env.md`。

### 2. 定故事、分镜与光色表

默认 30 秒 = 5 镜 × 6 秒，16:9，无台词、无字幕。每镜写清：景别/固定机位、主体比例位置、单一主动作、环境动态、光色、镜间承接。跨镜锚点（服装、鞋、猫花纹、碗数与碗沿细节）单独列一张表，后续每张首帧都要复述。

### 3. 写 MOSS-Image 布局 JSON 出首帧

- 用 `assets/layout_example.json` 作模板，每个主体一个独立 `item` 与 `[left, top, right, bottom]` 比例框；调用 `scripts/moss_prompt.py` 编译成 MOSS 提示词。
- 水墨强约束见 `assets/ink_style_block.txt`；解剖学约束与 `No text, no watermark, no logo, no signature` 必须写进正文。
- 多主体计数必须拆框 + 首句写 `Exactly N ...`；跨镜外貌锚点逐张复述。
- 用 `scripts/fv_cli.py generate-image --model moss-image-sft --width 1344 --height 768` 出图并下载，逐张用 ViewImage 核对。详见 `references/moss-layout-guide.md`。

### 4. 审核闸门一：故事与提示词

提交 H3 前做一次**独立只读审核**：复述故事、追问道具来源与动作因果、查左右坐标重叠、查「已放好/正在放」类自相矛盾、查一镜多动作、查否定句召唤物体。审核发现问题先改提示词再提交。

### 5. 按实帧校准 H3 提示词并提交

- 按 FreeVideo 三段式结构写：`[Shot 1]` 对齐句 + `integrated_multimodal_description` / `overall_soundscape` / `non_diegetic_music: N/A`，结构化部分英文，末尾保留 `No subtitles, no on-screen text.`
- **逐句对齐实帧**：出图后实测坐标、朝向、手的位置，再改提示词；固定镜头只写一种运镜；动作按 `0–2s / 2–4s / 4–6s` 分段写时序。详见 `references/freevideo-h3-prompt.md`。
- 审核闸门二：把 5 张首帧与 5 段提示词一起交给独立只读审核，逐条对 positions / 数量 / 朝向 / 服装 / 道具。
- 用 `scripts/fv_cli.py generate` 逐镜提交（固定 seed 便于复现），每段生成后抽 8 帧做联系表检查。

### 6. 后期合成与验收

运行 `scripts/post_assemble.py`：裁齐每段 6s、在切点加 0.33s 宣纸留白过渡标明时间省略、保留 H3 原生环境声并叠加合成古琴/箫、软限幅归一；同时输出每 2 秒一帧的抽帧总表。再做一次「第一次看片」的独立复核。PyAV 18 的具体避坑见 `references/pyav-postprod.md`。

### 7. 记录与复盘

把版本表（每版改了什么 / 结果 / 下一步）、实测耗时、已知小问题写进项目 `log.md` 与 `review/report.md`，可复用经验回填到本 skill。

## Hard Rules（速查）

1. 首帧决定视频风格：默认模型必出彩铅/淡彩，必须写「仅黑灰墨 + 唯一彩色」，并指定无叶枯枝护住留白。
2. 多主体拆框：同一类物体（碗、人、猫）各占独立 `item` 框，数量写 `Exactly N`。
3. 跨镜锚点逐张复述：白胸白爪、黑布鞋、无腰带这类细节漏写一张就会漂移。
4. 提示词跟实帧走，不跟想象走：朝向、位置、手的位置以生成的图片为准。
5. 固定镜头单一运镜、单镜一主动作，动作写时序，避免重复指令。
6. 不写「没有 X / 只有 X」这类会召唤 X 的否定句；用正面陈述替代。
7. 两段高成本生成前各设一次独立只读审核；每段 H3 出片后抽帧核对。
8. 时间跳跃用宣纸留白过渡，不裸硬切。
9. PyAV 18 用单次 `decode()` 按帧类型分派；`AudioResampler.resample` 传 `AudioFrame`、兼容 list 返回与 `None` 尾包；`from_ndarray` 输入需 C-contiguous。
10. 交付时说明无法靠抽帧确认的项目（动作流畅度、主观听感）。

## Resources

| 文件 | 用途 |
|---|---|
| `references/moss-layout-guide.md` | MOSS-Image 布局 JSON 规范、坐标编译、实测坑 |
| `references/freevideo-h3-prompt.md` | FreeVideo H3 I2VA 三段式结构与逐句对齐规则 |
| `references/local-env.md` | 本机路径自动发现、CLI 命令、实测耗时 |
| `references/pyav-postprod.md` | PyAV 18 合成、留白过渡、配乐与避坑 |
| `scripts/fv_cli.py` | FreeVideo CLI 封装（status / guide / upload / generate-image / generate / download） |
| `scripts/moss_prompt.py` | 由布局 JSON 编译 MOSS-Image 提示词 |
| `scripts/post_assemble.py` | 多段拼接 + 留白过渡 + 配乐混音 + 抽帧总表 |
| `scripts/contact_sheet.py` | 单段/成片抽帧联系表与切点检查 |
| `assets/layout_example.json` | 布局定义示例（可直接复制改） |
| `assets/ink_style_block.txt` | 水墨风格 + 解剖学强约束块 |

## 调用话术示例

```text
用本地 H3 做一支 30 秒国风水墨短片：一个老人每天给流浪猫留一碗饭，有一天猫带来了一只小猫
```

```text
按 ink-shortfilm-local-h3 的流程，把这段话做成 5 镜水墨短片，首帧站位用 MOSS 布局控一下
```
