# 萌物短视频十条硬规则（唯一改动入口）

> 这些规则来自六轮实际生成后的纠错迭代。每条含【规则】【错误写法】【正确写法】【根因】。
> **后续规则调整只改本文件**，不在 SKILL.md 或其他文件复制规则细节。

---

## 规则 1：引用句柄用 `@`，禁止改成 `<Picture N>`

- **规则**：用用户的工具原生支持的 `@` 句柄绑定参考图。本用户固定 `@王软软` = 软软、`@熊宝` = 熊宝。
- **错误写法**：`<Subject 1> from <Picture 1>` / `fully defined by <Picture 1>`
- **正确写法**：`<Subject 1> from @王软软` / `fully defined by @王软软 and kept unchanged`
- **根因**：用户的生成工具原生识别 `@` 句柄。曾误判为无效语法改成 `<Picture N>`，导致角色被换，用户明确纠正"换回我的@引用，我的工具能识别"。**遇到角色漂移先怀疑参考图本身（清晰度、是否单角色），不要改引用语法。**

## 规则 2：角色形象 100% 交给参考图

- **规则**：外貌、体型比例、颜色、服装、五官完全由参考图定义，禁止自行添加或脑补。
- **错误写法**：`a cream-white chibi character with brown ears`
- **正确写法**：`<Subject 1> from @王软软, whose appearance, body proportions, colors, costume, and facial features are fully defined by @王软软 and kept unchanged`
- **根因**：多次擅自给角色设定颜色和体型被用户纠正。用户角色形象是固定的，任何文字描述都是覆盖风险。道具/动作/场景是外加元素，用 `added as a held prop` / `added as a scene prop` 与角色本体严格区分。

## 规则 3：`@` 句柄与尖括号标签不可朗读

- **规则**：每条提示词开头声明 `@` 句柄和所有尖括号标签是内部非口播标识，绝不朗读或显示为文字；只有 `<d>...</d>` 里的内容发声。正文只用 `<Subject N>`，不出现中文角色名。
- **错误写法**：正文写 `<Subject 1> 从 @王软软 接过饼干`（模型会把"王软软"念出台词）
- **正确写法**：
  - 开头声明：`Reference handles (@王软软, @熊宝), <Subject N> and all bracketed tags are internal non-spoken identifiers; they must never be voiced aloud and never be rendered as on-screen text. Only the exact words inside <d>...</d> are spoken.`
  - 正文：`@王软软` 只在 subject_definitions 和每镜首次锚定时出现，表演段落一律 `<Subject 1>` / `<Subject 2>`。
- **根因**：第二镜曾把"王软软"念成台词，因引用标记被当成可朗读文本。

## 规则 4：语速与运镜统一自然

- **规则**：音色只描述音调与质感（偏高/偏低、柔和/憨厚），语速统一 `at a natural conversational pace`，运镜统一 `at a moderate pace`。
- **错误写法**：`quick voice` / `slightly slow voice` / `fast speed push-in` / `low speed pull-back`
- **正确写法**：`speaks with a soft, bright voice at a natural conversational pace` + `a gentle push-in at a moderate pace`
- **根因**：速度词被模型当成指令执行成极端值，出现语速忽快忽慢、动画忽快忽慢。

## 规则 5：防多生肢体

- **规则**：声明每个角色恰好两只爪、每只爪只做一个动作；双手参与的动作要分步骤写清每只爪的任务；另一只爪保持空闲时要写明 `stays completely free`。
- **错误写法**：`takes the cookie with both paws, then scratches his head`（模型理解成两只手拿饼干 + 一只手挠头 = 三只手）
- **正确写法**：`receives the cookie with both paws and breaks it into two halves; keeps one half in her right paw and extends the other with her left paw` + `takes the offered half with one paw while his other paw stays completely free`
- **根因**：熊宝曾生成三只手（一只挠头、两只拿饼干）。模糊的"双手+另一只手"句式会诱导多生肢体。

## 规则 6：道具唯一且状态跨镜连贯

- **规则**：全片只有一个关键道具时，每条提示词都声明 `the only cookie in the scene`；从容器取出后容器立即变空，且后续所有镜头容器保持空、道具状态延续。
- **错误写法**：每镜都写 `with one cookie left in the box`（盒子反复有饼干）
- **正确写法**：
  - 镜 1 结尾：`lifts out that single cookie, so the box is now visibly empty. The cookie never leaves his paw after this moment.`
  - 镜 2/3：`the box sits open and empty on the mat, untouched since the cookie was taken out` + `the same single cookie`
- **根因**：三镜分开生成时模型各自初始化场景，导致饼干在盒子/爪子间乱跳。

## 规则 7：转折必须有因果

- **规则**：每个反转/意外都要能被前情解释；禁止为制造笑点插入与主题无因果的动作。
- **错误写法**：熊宝无端打喷嚏把饼干喷飞（喷嚏只为制造飞饼干的笑点，与"分享"无关，还导致下一幕接饼干突兀）
- **正确写法**：软软盯着饼干咽口水 → 熊宝"你不是减肥吗？"戳穿 → 软软承认想吃 → 掰开分食。转折由人物动机驱动。
- **根因**：用户反馈"打喷嚏要表达什么？"——无因果的动作会让剧情断裂。设计剧情先问"这个转折由什么引发"。

## 规则 8："分着吃"= 掰开两半

- **规则**：分享一块食物的场景，默认动作是掰成两半各拿一半，不是整块递来递去。
- **错误写法**：软软接住整块饼干转手递给熊宝，全程一块整饼干。
- **正确写法**：`breaks it cleanly into two equal halves with one firm, crisp motion: the original cookie is gone and exactly two equal halves remain, both coming from that same cookie. She keeps one half in her right paw and extends the other half... Each character holds exactly one half.`
- **根因**：用户反馈"分着吃不应该是软软掰开一半儿给熊宝吗？"——掰开是分享的直觉表达。

## 规则 9：台词逐句自洽

- **规则**：每句台词写完回读一遍，确认语义通顺、符合说话人处境；中文对白逐字放进 `<d>[Chinese] ...</d>`，不翻译不改写（除非用户要求）。
- **错误写法**："一起吃才是两块嘛"（一块饼干怎么变两块）
- **正确写法**："分着吃才香嘛。" / "一人一半，谁也别减肥！"
- **根因**：语义坏句会直接暴露 AI 痕迹，且让剧情逻辑崩塌。

## 规则 10：先锁音轨再让画面对齐

- **规则**：先把全部对白生成、听审、锁定音色 sample，再让画面去对齐声音；不要让对白追画面。
- **正确流程**：`scene-dialogue` 结构化为分句脚本 → CosyVoice2 生成音色 A/B sample 并听审锁定 → 分句生成对白音轨 → Wan2.2-S2V 逐镜生成 → FFmpeg 拼接/字幕/混音。
- **根因**：本地生成链路的正确顺序，音画对齐成本最低。

---

## 规则变更记录

| 日期 | 变更 | 来源 |
|---|---|---|
| 2026-12-19 | 建立十条规则 | 六轮实测迭代复盘 |
| 2026-12-19 | 规则 1 定稿为 `@` 句柄（曾误改为 `<Picture N>` 后回退） | 用户明确纠正 |
