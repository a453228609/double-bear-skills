# 复盘：《一碗饭》30 秒国风水墨 AI 短片（2026-12-26）

> 一句话结论：全程本地跑通「MOSS-Image 精确控位首帧 → MiniMax H3 I2VA 逐镜生成 → PyAV 合成」链路，成片无硬伤；最大的时间成本不在生成，而在**首帧连贯性反复**和**提示词与实帧逐句对齐**。

## 1. 项目档案

| 项 | 内容 |
|---|---|
| 片名 / 时长 | 《一碗饭》/ 30.0s，5 镜 × 6s，无台词、无字幕 |
| 成片规格 | 960×544、24fps、720 帧、H.264 + AAC，RMS 0.067 / peak 0.81 |
| 故事 | 老人每日给流浪猫留一碗饭 → 午后空碗猫望巷口 → 三日后雨昏照旧放饭、空巷 → 雾起花猫带小猫回来、鼻尖轻推 → 老人再添一只小碗，两碗两猫，始终没有伸手去碰 |
| 画风 | 纯黑灰水墨 + 宣纸留白，唯一彩色是粗陶碗沿一线朱红 |
| 本机环境 | FreeVideo 引擎 0.7.10，8188 端口，RTX 3070 8GB；qwen3vl_32b_minimax_h3_nvfp4_awq 文本编码器 + int8_convrot 缓存 + 4 步 turbo LoRA |
| 生成链路 | 100% 本地，未调用云端生图/生视频 |
| 实测耗时 | MOSS-Image 1344×768 约 4–5 分钟/张；H3 I2VA 960×544 6s light 约 5–6 分钟/段；5 帧 + 5 段 + 多轮重出约 55 分钟 |

## 2. 目标与实际对照

| 目标 | 实际 | 评价 |
|---|---|---|
| 30 秒国风水墨，不跑偏成彩铅/3D | 5 段全程纯墨色，仅碗沿朱红 | 达成；靠首帧锁定 + 强约束词 |
| 站位、道具数量跨镜一致 | 定稿后一致（两碗两猫、白胸白爪、黑布鞋） | 达成；但重出了 4 张首帧 |
| 叙事有转折，不靠台词 | 猫带小猫回来 + 鼻尖一推，情绪落在「不伸手碰」 | 达成；四处时间跳跃用留白过渡标明 |
| 无字幕乱码、无畸形手脚 | 抽帧复核无硬伤 | 达成；审核规则前置起了作用 |

## 3. 版本迭代（完整轨迹）

| 版本 | 改了什么 | 结果 | 下一步 |
|---|---|---|---|
| s01 v1 | 默认图像模型 + 首版水墨提示词 | 偏彩铅插画（黄叶、红门），树冠占掉留白 | 收紧为纯墨、无叶枯枝 |
| s01 v2 | 强化「仅黑灰墨 + 碗沿朱红」 | 纯墨达标，但人/猫挤在左侧 | 改用 MOSS-Image 布局 JSON |
| s01–s05 MOSS v1 | `moss-image-sft` + `compile_layout` 精确框位 | 站位、纸色、光向统一；s04 猫无白胸，s05 老人鞋/腰带不连贯且多出第三只碗 | 按审核重出 s04/s05 |
| s04 v2 | 补白胸白前爪 | 与 s01/s02/s05 一致 | 定稿 |
| s05 v2 | 改黑布鞋、去腰带 | 鞋与 s01 一致，仍多出第三只碗 | 拆成两个独立碗框 |
| s05 v3 | 明确 `exactly two coarse clay bowls` + 两个独立 object 框 | 两碗准确、猫与老人连贯 | 定稿 |
| H3 take1 ×5 | 按 FreeVideo 规范重写 5 段提示词，固定种子 | 5 段水墨未跑偏，动作轻慢，无字幕乱码 | 后期合成 |
| 成片 v1 | 5 段裁 6s 拼接 + 合成古琴/箫 + 响度归一 | 30.0s / 720 帧；复核指出硬切时间跳跃难读 | 加留白过渡 |
| 成片 v2 | 四处切点加 0.33s 宣纸留白 | 时间省略清晰，卷轴感更强 | 交付 |

## 4. 分阶段踩坑与修复

### 4.1 环境探测
- 8188 端口是 FreeVideo 的 ComfyUI 服务，不是独立 ComfyUI；CLI 入口在 `FreeVideo-engine/launcher/source/<版本>/freevideo.cmd`，更稳的是直接调用统一 Python 的 `-m freevideo_engine.agent.cli --root <engine>`。
- 必须先跑 `status` / `guide` / `capabilities` / `schema` 拿到真实规格，别凭记忆猜参数；`--root` 含空格时必须整体加引号，否则 JSON 输出为空。
- 本机没有独立 ffmpeg/ffprobe；合成与检查全部用统一 Python 环境里的 PyAV 18 + numpy + PIL。

### 4.2 首帧出图（MOSS-Image）
- 默认图像模型会把「水墨」画成彩铅/淡彩插画。有效写法是 `ONLY black ink and diluted grey ink washes on paper... sole touch of color`，并指定 `bare old locust tree`（无叶），避免树冠吃掉留白。
- 纯文字百分比控位（「38% 处」）不稳定，改用 MOSS 布局 JSON：`summary.caption` 描述整幅，`items` 给每个主体 `[left, top, right, bottom]` 比例框，由 `moss_layout.compile_layout` 转成 `abs_centralized / yxyx`。
- **同模型多主体计数必须拆框**：把「两只碗」写进一个框里，MOSS 会额外再生成一只；拆成两个独立 object 框 + 首句写 `Exactly two ...` 才准确。
- 跨镜外貌锚点要写进每一张的 caption（白胸白前爪、黑布鞋、无腰带），否则模型在单张生成时会自行换装。
- 正文必须内置解剖学约束与 `No text, no watermark, no logo, no signature`（无独立 negative_prompt 框）。

### 4.3 H3 视频提示词（FreeVideo 规范）
- 结构固定三段、空行分隔：`[Shot 1]` 对齐句 + `integrated_multimodal_description` / `overall_soundscape` / `non_diegetic_music: N/A`；结构化部分英文；末尾保留 `No subtitles, no on-screen text.`
- **提示词必须跟实帧逐句对齐**：MOSS 出图后实测坐标、朝向、手的位置再改。例：镜 4 实帧是花猫「朝右看小猫」，提示词若写「朝左」会让模型硬转向。
- 固定镜头只写一种运镜；单镜一主动作，动作按 `0–2s / 2–4s / 4–6s` 分段写时序，避免「lift his gaze」这类已抬头还要求再抬的重复指令。
- 避免否定句召唤具体物体：用「the bluestone steps hold the empty bowl and the cat」代替「only the bowl and the cat remain」。风格否定词（not 3D）可省略，靠首帧锁定。

### 4.4 审核机制
- 提交前做了两轮独立只读审核（故事/分镜层 + 图文一致性层），共抓出：左右坐标重叠、碗「已放好/正在放」自相矛盾、一镜多动作、猫朝向不符、第三只碗、老人鞋与腰带不连贯。
- 每段 H3 生成约 5–6 分钟，审核的投入产出比极高；成片后另做一次「第一次看片」的独立复核，才定下留白过渡。

### 4.5 后期合成（PyAV 18）
- `decode(video=0)` 会消耗整包流，之后再 `decode(audio=0)` 取不到音频；用单次 `decode()` 按 `av.VideoFrame` / `av.AudioFrame` 分派。
- `AudioResampler.resample(frame)` 要传 `AudioFrame`、返回值可能是 list；`resample(None)` 取尾包；`AudioFrame.from_ndarray` 需 C-contiguous 数组且 `format="fltp"`。
- 片段式时间跳跃（次日/三日后/雨停）用 0.33s 宣纸留白过渡（淡入纸色再淡出）比硬切更易读懂，也强化卷轴感。
- 保留 H3 原生环境声，叠加合成古琴/箫（D 大调五声音阶），软限幅 `tanh(mix*2.1)*0.92` 后 RMS 0.067 / peak 0.81。

## 5. 已固化为 skill 的规则

以上可迁移部分已沉淀为 `ink-shortfilm-local-h3`（见本仓库同名目录），包含：端到端工作流、MOSS 布局规范、FreeVideo H3 提示词结构、本机环境命令与实测耗时、PyAV 后期避坑，以及泛化后的脚本与示例布局。

## 6. 下次可改进（本次未解决）

1. 粗陶碗高矮与朱红碗沿粗细在逐帧生成间有轻微手绘浮动，属 MOSS 逐张生成的正常差异；若要完全统一，可对同一道具尝试图生图参考或后期局部修帧。
2. 镜 5 小猫最终贴近大碗而非小碗，情绪落点仍在「两碗两猫」，但若要精确落点需增加一镜或放慢动作。
3. 动作流畅度与主观听感无法靠抽帧确认，交付时仍需人工播放确认。
4. 4–5 分钟/张与 5–6 分钟/段是 3070 8GB 的实测值；换卡或换质量档后需重新跑 `plan` 估时。
