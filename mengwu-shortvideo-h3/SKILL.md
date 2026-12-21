---
name: mengwu-shortvideo-h3
display_name: 萌物短视频分镜与 H3 提示词
display_name_en: Mengwu Short Video Storyboard & H3 Prompts
description: 为萌物/自有 IP 角色（自有参考图固定角色，如软软、熊宝）生成互动短视频分镜与 MiniMax H3 Ref2VA 提示词，支持剧情向与卡点舞/蹦迪音乐驱动型两种模式。当用户要求制作萌物/玩偶/吉祥物短视频、写分镜、写 H3 提示词，或要求卡点舞、蹦迪、打碟、踩点视频、节奏卡点类创意，或反馈角色被换、语速异常、念出角色名、多生肢体、道具数量错乱、剧情不连贯等问题时，应使用本 skill。内含六轮实测迭代固化的十条硬规则及音乐驱动型模板。
description_zh: 为萌物/自有 IP 角色生成互动短视频分镜与 MiniMax H3 Ref2VA 提示词，支持剧情向与卡点舞/蹦迪音乐驱动型两种模式，内含十条硬规则与音乐驱动型模板。
description_en: Generate interactive short-video storyboards and MiniMax H3 Ref2VA prompts for mascot / fixed-reference characters, supporting both narrative and music-driven dance modes, with ten hard rules and a music-driven template.
category: writing
version: 1.1.0
author: WorkBuddy
agent_created: true
---

# 萌物互动短视频分镜与 H3 提示词

## Overview

把「角色参考图 + 创意关键词」变成可直接生成的萌物互动短视频：先出 30 秒分镜稿，再按 H3 Ref2VA 六段式改写成每条 10 秒的提示词。核心价值在于把实测踩过的坑固化成硬规则，避免同类错误反复出现。

支持两种模式，**先判断再做**：
- **剧情向（默认）**：对白 + 因果转折驱动，如分饼干、雨中共伞、飞升恐高。
- **音乐驱动型**：音乐 + 节拍驱动，对白极简，如卡点舞、蹦迪、打碟。走 `references/music-driven-template.md`。

## When to Use

- 用户要做萌物 / 玩偶 / 吉祥物 / 自有 IP 角色的互动短视频。
- 用户要写分镜稿、H3 提示词，或要把分镜改成 H3 提示词。
- 用户要求卡点舞、蹦迪、打碟、DJ、踩点 / 跟拍视频、节奏感强的创意。
- 用户反馈生成结果有问题：角色被换、语速忽快忽慢、念出角色名、多出手脚、道具数量错乱、剧情转折突兀、台词语义不通。

## Workflow

### 1. 锚定角色（先做，不能跳）

- 确认每个角色的**参考图引用句柄**，本用户固定为 `@王软软`（软软，画面左）、`@熊宝`（熊宝，画面右）。
- 角色的外貌、体型比例、颜色、服装、五官**完全由参考图定义**，提示词里禁止添加任何外观形容词（cream-white、chibi、brown 等）。
- 道具、动作、场景属于外加元素，写成 `added as a held prop` / `added as a scene prop`，与角色本身严格区分。

### 1.5 判断模式（新增）

- 出现「卡点 / 蹦迪 / 打碟 / DJ / 踩点 / 跟拍 / 节奏」等关键词 → **音乐驱动型**，加载 `references/music-driven-template.md`，按其中骨架走。
- 否则 → **剧情向**，按下面默认流程走。
- 两种模式都遵守十条硬规则；音乐驱动型额外遵守模板里的五条专用规则。

### 2. 写分镜稿

- 默认 30 秒 = 3 镜 × 10 秒，9:16 竖屏。
- 每镜写清：景别/运镜、画面内容、台词、音效/BGM。
- **剧情向**：设计前先过一遍「剧情因果」和「道具连贯」：转折必须有因果，道具有几条、状态怎么变要能跨镜对上。
- **音乐驱动型**：改为过「音乐节拍」和「动作重复型」：先定 BPM 和重拍位置，逐镜标注哪拍做什么动作，动作用重复型降低崩坏。
- 输出文件命名：`<角色名>_<主题>_30秒分镜.md`（带主题名，保留历史创意，不要覆盖旧的）。

### 3. 改写成 H3 提示词

- H3 单次生成上限 15 秒，30 秒必须拆成 3 条独立 10 秒提示词。
- 用 Ref2VA 全参考六段式，顺序固定：`subject_definitions` → `summary` → `retention_analysis` → `detailed_description` → `overall_soundscape` → `non_diegetic_music`。
- 详细格式见 `references/h3-ref2va-format.md`；音乐驱动型用 `<Audio 1>` 绑定音乐轨、逐拍标注动作，见 `references/music-driven-template.md`。
- 输出文件命名：`<角色名>_<主题>_H3提示词.md`。

### 4. 自检

生成前逐条对照 `references/hard-rules.md` 的十条硬规则。该清单是**规则唯一来源**，后续规则改动只改那一个文件。
音乐驱动型再加对照 `references/music-driven-template.md` 的五条专用规则与自检清单。

### 5. 同步

分镜稿与 H3 提示词两处内容（台词、道具状态、剧情）必须一致；改一处就同步另一处。

## 十条硬规则速查

规则详情、错误/正确对照、根因见 `references/hard-rules.md`（**唯一改动入口**）。

1. **引用句柄**：用 `@` 句柄绑定参考图，禁止改成 `<Picture N>` 等其他标签。
2. **角色锚定**：外貌体型颜色服装五官全交参考图，不加任何外观形容词。
3. **不可朗读**：声明 `@` 句柄与尖括号标签为非口播标识，仅 `<d>...</d>` 内文字发声。
4. **语速自然**：音色只写音调质感，语速统一 `at a natural conversational pace`，运镜 `at a moderate pace`。
5. **防多生肢体**：每角色恰好两只爪、每爪一个动作，双手分时动作写清楚。
6. **道具唯一连贯**：全程唯一道具，从容器取出后容器即空，跨镜状态延续。
7. **剧情因果**：转折要能被前情解释，禁止为笑点插入无因果动作（如无端打喷嚏）。
8. **掰开分食**："分着吃"= 掰成两半各拿一半，不是整块递来递去。
9. **台词通顺**：每句台词要能自洽，写完回读一遍排除语义坏句。
10. **对白锁轨**：先生成并听审锁定音色 sample，再让画面对齐声音，不要反过来。

## Resources

### references/hard-rules.md
十条硬规则的详细说明、错误/正确对照与根因。**规则改动的唯一入口**——不要把规则细节复制到 SKILL.md，改规则只改这个文件。

### references/h3-ref2va-format.md
H3 Ref2VA 六段式格式规范、标签规则、时长约束与标准模板骨架。H3 规范本身有变化时改这里。

### references/music-driven-template.md（音乐驱动型）
卡点舞 / 蹦迪 / 打碟类的专用模板：与剧情向的差异对照、五条专用规则、`<Audio 1>` 用法、逐拍标注写法、重复型动作设计、六段式骨架与降级方案。**新增或调整音乐驱动型规则时改这里。**
