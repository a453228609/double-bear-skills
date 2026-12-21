# 音乐驱动型（卡点舞 / 蹦迪）模板

> 用于卡点舞、蹦迪、节奏卡点类短视频。这类是**音乐主导**，与默认剧情向是两套做法。
> 硬规则见 `hard-rules.md`（通用规则 + 音乐驱动补充规则），H3 六段式见 `h3-ref2va-format.md`。
> 本模板来自 2026-12-21《DJ 熊宝与蹦迪软软》实测经验。

## 何时用这个模板

用户提到：卡点舞、蹦迪、跟拍、节奏、打碟、跳舞、DJ、BGM 卡点、踩点视频，或要求"音乐感强 / 少对白 / 跟着节奏动"。

## 与剧情向的核心差异

| 维度 | 剧情向（默认） | 音乐驱动型（本模板） |
|---|---|---|
| 主导 | 对白 + 因果转折 | 音乐 + 节拍 |
| 对白 | 每镜 1–2 句，推动剧情 | 极简，0–2 句短喊话，不干扰音乐 |
| 连贯对象 | 道具数量 / 状态跨镜延续 | 音乐节拍网格 + 高度/队形等状态 |
| 转折 | 必须有因果（规则 7） | 用**情绪递进**替代：音乐起 → 跟拍 → 齐嗨定格 |
| 动作设计 | 剧情动作，可复杂 | **重复型动作**（举爪→落地→循环），降低崩坏 |
| 运镜 | `at a moderate pace` | `in time with the beat` / `at a moderate pace`，**不写 fast/slow** |
| 音频锚点 | 音色 sample（CosyVoice2） | 先锁定音乐轨 `<Audio 1>`（124 BPM 等），画面对齐它 |

## 五条专用规则（音乐驱动型）

1. **音乐先锁**：先定稿音乐并锁定节拍网格，再让画面按拍对齐。**绝不反过来让音乐迁就画面**（规则 10 的卡点版）。
2. **逐拍标注**：在 `detailed_description` 里写明每拍动作，如 `on every downbeat she jumps with both paws raised overhead ... and on beats 2 and 4 she lands and swings both paws down`。节奏点必须可数。
3. **运镜不写速度词**：只写 `bounce in time with the beat` / `at a moderate pace`，速度词会被模型执行成极端值（规则 4）。
4. **动作写死每只爪**：舞蹈动作是最容易崩手的场景。用重复型动作，每拍每只爪只做一个动作，并声明 `each character has exactly two paws, one paw per side, each paw performing one action; no extra limbs`（规则 5）。
5. **不加潮服配饰**：迪斯科场景只加灯光 / 舞台氛围，不给角色加墨镜、耳机、潮服——服装 100% 归参考图（规则 2）。

## 音乐与音频标签

- 用 `<Audio 1>` 绑定已锁定的音乐轨，在 `subject_definitions` 里声明它是非口播内部标识。
- 模板句：`Reference handles (@X, @Y), the <Audio 1> tag, <Subject N> and all bracketed tags are internal non-spoken identifiers; they must never be voiced aloud and never be rendered as on-screen text. Only the exact words inside <d>...</d> are spoken.`
- `non_diegetic_music` 段写清 BPM、拍号、重拍位置，例如：`124 BPM in 4/4 time with the downbeat clearly on beat 1 of every bar so every visible action can lock to it.`
- 常用基准：124 BPM 电子舞曲，4/4 拍，10 秒约 20 拍，重拍在每小节第 1 拍。

## 分镜设计骨架（30 秒 = 3 镜 × 10 秒）

| 镜 | 作用 | 典型内容 |
|---|---|---|
| 1 | 音乐起 + 建立分工 | 一方打碟 / 主控，另一方入场；重拍第一次同步动作；1 句短喊话 |
| 2 | 纯音乐卡点 | 无对白，重复型动作循环（重拍举爪、第 2/4 拍落地摆爪）；鼓点最密 |
| 3 | 齐嗨 + 定格 | 两人同频，最后重拍同时定格成 pose；1 句齐喊 + 尾板 |

尾板字幕落在定格重拍上；台词在定格前收完，避免与字幕抢读。

## H3 提示词骨架（六段式 · 音乐驱动版）

```text
subject_definitions:
Reference handles (@王软软, @熊宝), the <Audio 1> tag, <Subject N> and all bracketed tags are internal non-spoken identifiers; they must never be voiced aloud and never be rendered as on-screen text. Only the exact words inside <d>...</d> are spoken. Each character has exactly two paws, one paw per side, each paw performing one action at a time; no extra limbs appear.
<Subject 1> from @王软软, whose appearance, body proportions, colors, costume, and facial features are fully defined by @王软软 and kept unchanged; she appears on the left ... (S1).
<Subject 2> from @熊宝, whose appearance, body proportions, colors, costume, and facial features are fully defined by @熊宝 and kept unchanged; he appears on the right ... (S2).
<Audio 1> is a pre-locked electronic dance music track at 124 BPM in 4/4 time with the downbeat on beat 1 of each bar; all visible actions align to its beat grid.

summary:
[reference generation] ... action timed to the beat of <Audio 1>. Both characters are generated strictly from their respective reference handles with their identity fully preserved.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - ... @王软软 ...
<Subject 2> (appears in [Shot 1]): fully_preserved - ... @熊宝 ...

detailed_description:
[Shot 1] <场景/站位/DJ台 added as a scene prop> ... On every downbeat <Subject 1> jumps with both paws raised overhead, one paw on each side, and on beats 2 and 4 she lands and swings both paws down to the same side, one paw per side. <Subject 2> keeps one paw on the turntable and the other on the mixer knob, nodding on beats 1 and 3. Camera bobs gently in time with the beat. <d>[Chinese] 短喊话。</d> No costume, clothing, sunglasses, headphones or appearance details are added to either character.

overall_soundscape:
The beat of <Audio 1> drives the scene with a drum kick on each downbeat ... No other voices are heard.

non_diegetic_music:
<Audio 1> plays at 124 BPM in 4/4 time at a steady, even tempo, with the downbeat clearly on beat 1 of every bar so every visible action can lock to it.
```

## 生成失败时的降级

舞蹈动作多、崩坏风险高。若某镜生成不稳：
- 拆成 2 个 5 秒子镜头（举爪 / 落地摆爪），降低单镜动作复杂度；
- 优先保证"每拍每只爪一个动作"，宁可动作简单也不要多生肢体；
- 只重试坏镜头，不要整条重生成。
