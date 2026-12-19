# H3 Ref2VA 提示词格式规范

> 用于把分镜稿改写成 MiniMax H3 全参考模式提示词。规范本身变化时改这个文件；创作硬规则见 `hard-rules.md`。

## 基本约束

- H3 单次生成上限 **15 秒**。30 秒分镜拆成 **3 条独立 10 秒提示词**，生成后在 FFmpeg 里拼接。
- 每条提示词都要绑定全部参考图句柄（本用户：`@王软软`、`@熊宝`）。
- 六个 section 顺序固定：`subject_definitions` → `summary` → `retention_analysis` → `detailed_description` → `overall_soundscape` → `non_diegetic_music`。
- section 说明文字用英文；对白和画面文字保留中文。
- 对白放进 `<d>[Chinese] ...</d>`，说话人 ID 全片固定：软软 = `(S1)`，熊宝 = `(S2)`。
- `[Shot 1]` 无时间戳；后续镜头用 `[Shot N] At MM:SS.mmm, ...`。

## 标签体系

| 标签 | 含义 |
|---|---|
| `<Subject N>` | 从参考资产抽象出、可在目标视频中复用的可见内容 |
| `<Picture N>` | 作为关键帧/构图锚点的参考图 |
| `<Video N>` | 提供剪辑源、续接起点或整体时序结构的参考视频 |
| `<Audio N>` | 被复制或引用的音频信号 |

本用户用 `@` 句柄绑定角色（见 `hard-rules.md` 规则 1），`<Subject N>` 在正文指代角色。`@` 句柄与尖括号标签均为非口播内部标识。

**注意**：`<Picture N>` 在本 skill 中不是角色绑定手段（用户工具不认），仅当你明确知道目标平台支持时才可作为关键帧锚点使用。

## retention 关系标记

- 可见内容：`fully_preserved` / `partially_preserved` / `attribute_transfer` / `weak_reference`
- 音频：`fully_copy` / `partially_copy` / `reference` / `weak_reference`

本用户角色一律 `fully_preserved`，措辞用 `fully defined by @X and kept unchanged`。

## 六段模板骨架

```text
subject_definitions:
Reference handles (@王软软, @熊宝), <Subject N> and all bracketed tags are internal non-spoken identifiers; they must never be voiced aloud and never be rendered as on-screen text. Only the exact words inside <d>...</d> are spoken. Each character has exactly two paws; each paw performs one action at a time and no extra limbs appear.
<Subject 1> from @王软软, whose appearance, body proportions, colors, costume, and facial features are fully defined by @王软软 and kept unchanged; she appears on the left side of the frame and speaks with a soft, bright, slightly higher-pitched voice at a natural conversational pace (S1).
<Subject 2> from @熊宝, whose appearance, body proportions, colors, costume, and facial features are fully defined by @熊宝 and kept unchanged; he appears on the right side of the frame and speaks with a warm, gentle, slightly lower-pitched voice at a natural conversational pace (S2).

summary:
[reference generation] The target video shows <Subject 1> from @王软软 on the left and <Subject 2> from @熊宝 on the right ... Both characters are generated strictly from their respective reference handles with their identity fully preserved.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - appearance, body proportions, colors, costume, and facial features are fully defined by @王软软 and kept unchanged.
<Subject 2> (appears in [Shot 1]): fully_preserved - appearance, body proportions, colors, costume, and facial features are fully defined by @熊宝 and kept unchanged.

detailed_description:
The target video is a bright, playful slice-of-life animation in a soft comedic style, rendered vertically in 9:16 with warm natural daylight.
[Shot 1] A medium shot ... <Subject 1> from @王软软 ... <Subject 1> (S1), speaking with a soft, bright voice at a natural conversational pace ... says: <d>[Chinese] 台词。</d> ...

overall_soundscape:
Soft outdoor ambience continues throughout. ...

non_diegetic_music:
A light xylophone melody at 90 BPM plays at a gentle, even tempo ...
```

## 自检清单（生成前逐条过）

- [ ] 六段顺序正确，section 名无拼写错误
- [ ] `@` 句柄绑定正确（软软=@王软软，熊宝=@熊宝），全片一致
- [ ] 开头有"非口播标识"声明
- [ ] 角色定义无外观形容词、无速度词
- [ ] 每个镜头角色首次出现用了完整 `from @X` 锚定
- [ ] 中文对白逐字保留在 `<d>[Chinese] ...</d>`，说话人 ID 正确
- [ ] 道具状态跨镜连贯、数量唯一
- [ ] 双手动作无歧义（对照 hard-rules 规则 5）
- [ ] 剧情转折有因果（对照规则 7）
- [ ] 台词语义通顺（对照规则 9）
- [ ] 分镜稿与提示词的台词、道具、剧情一致
