# 同款复刻模板（参考视频 → 自有角色）

> 用户丢来一段参考视频，要求「用我的角色做个同款」。这类是**结构复刻**：
> 保留原片的构图、道具、动作时间线与文字节奏，只把主体换成自有 IP 角色。
> 硬规则见 `hard-rules.md`；H3 六段式见 `h3-ref2va-format.md`。
> 本模板来自 2026-12-31《软软熊宝跨年 2027》实测（参考片 4do6ySCWRoWspql1.mp4，14.92s，720×1280）。

## 何时用这个模板

用户说：做个同款、复刻这个、照这个拍一个、用我的角色来一版。

## 第一步：拆原片（先解析，不跳）

用 ffmpeg 做三件事，缺一不可：

- **流信息**：时长、分辨率、帧率、音轨；用 AudioTranscribe 判断有没有人声（返回空 = 纯 BGM，走无对白路线）。
- **时间线**：`fps=1` 抽帧拼联系表（`tile=8x2`）看全局；关键动作处 2fps 抽帧看细节；`fps=1` 逐帧对动作起止点。
- **水印检查**：四角各裁 360×160 放大看（没有才说明原片干净，我们的成片也必须干净）。

产出一张**时间线表**（时间 → 动作 → 道具状态，精确到 0.5 秒），并分三类：
主体（换角色）／场景道具（保留）／文字（沿用或改写）。

## 第二步：角色映射

看每个主体在原片里的**功能位**（谁做动作、谁反应），再映射自有角色：

| 原片功能位 | 映射 | 例（跨年 2027） |
|---|---|---|
| 动作位（上台沿、主动方） | 熊宝 | 趴台沿、双爪吊丝带放下「7」 |
| 反应位（台下、互动方） | 软软 | 坐右下、伸手拱走「6」、结尾眯眼笑 |

- 角色外貌、体型比例、颜色、服装、五官 100% 归参考图（规则 2），一个字都不写。
- 引用方式随工具切换：本地 H3 用 `@` 句柄（规则 1）；云工具（ImageGen / VideoGen）用 `image 1` / `image 2`，按传入顺序。
- 参考图路径固定：软软=粉 `image-20261130-202102-01.jpg`，熊宝=棕 `image-20261130-202902-01.jpg`（都在 `FreeVideo/ComfyUI/output/freevideo-image/`）。
- **画风冲突处理**：原片是 3D 毛绒棚拍、角色是 2D 插画 → **把场景统一到角色画风**，绝不把角色改成 3D（那等于改角色）。首帧提示词写 `matching the art style of the two characters in image 1 and image 2`。
- **站位**：既有习惯是软软偏左、熊宝偏右；竖屏上下构图常与原片冲突（本次熊宝在上偏左、软软在下右）。同款优先保留原片构图，但要在交付里写明。

## 第三步：选路线（二选一，工具层不能混）

| 路线 | 工具 | 适用 | 代价 |
|---|---|---|---|
| **A 首尾帧（默认）** | ImageGen 出首帧 → ImageGen 编辑出尾帧 → VideoGen 首尾帧 | 结构清晰、中间动作可推断 | 成片景别略推近；中间态靠提示词写 |
| B 参考视频 | VideoGen（reference_images + reference_videos）或本地 H3 `<Video 1>` | 动作复杂、需要逐拍复刻 | 原片角色容易串进画面，主体漂移风险高 |

铁律：**frames（first/last）与 references（images/videos）不能在同一次调用里混用**，二选一。

## 第四步：首帧提示词（ImageGen 编辑模式，images=[软软, 熊宝]）

按顺序写，缺一个都会出问题：

1. **画风 + 画幅**：`Create a vertical 9:16 ... in a soft, clean 2D digital-illustration style ... matching the art style of the two characters in image 1 and image 2.`
2. **场景（位置 + 占比，不写模糊词）**：
   - `A fluffy white shelf ledge runs horizontally across the frame at about 42 percent from the top`
   - `In the softly blurred upper-right background hangs a string of glowing warm fairy-light bokeh`
   - `Leave the top quarter of the frame as quiet empty warm wall space, for a title to be added later.`
3. **每个角色的站位 + 动作 + 朝向**：`the character from image 2 lies on its tummy leaning over the ledge, both front paws resting on the ledge edge, looking down at the floor below.`
4. **道具**：`a small kraft-paper gift box tied with a red-and-white gingham ribbon bow` / `a small pine cone`
5. **画面文字**：`four chubby rounded glossy dark-red glitter digits reading 2026 ... about one quarter of the frame height`
6. **角色锚定句**（规则 2 原文）：`keep exactly their appearance, body proportions, colors, costume and facial features as defined by image 1 and image 2, unchanged.`
7. **解剖约束**：`Each character has exactly two arms, two hands, two legs and two feet; no extra or missing limbs; no deformed hands.`
8. **收尾**：`No watermark, no logo, no signature, no caption, no UI elements. The only text is the digits 2026.`

## 第五步：尾帧（基于首帧编辑）

只列「要改的 2–4 件事」，开头结尾各一句锁死其余：

- 开头：`Edit this image, keeping the entire scene, layout, both characters and the illustration style exactly the same. Change only these things:`
- 逐条列：数字变换（`2026 → 2027`，`the 7 has a small red satin ribbon bow tied at its top`）；花字落下（`elegant flowing calligraphic lettering in dark red, centered in the upper empty wall area, reading Happy New Year ♡`）；表情变化（`closed crescent eyes`）。
- 结尾：`Everything else stays identical. No watermark, no logo, no caption, no signature. The only text is 2027 and Happy New Year ♡.`

## 第六步：视频提示词（首尾帧模式）

VideoGen 的 prompt 写「从首帧到尾帧的连续变化」，不是重写画面：

1. 第一句锁镜头：`A single static locked-off camera shot, vertical 9:16 ... Animate continuously from the first frame to the last frame in one smooth take.`
2. `Opening state:` 复述首帧里有什么（角色位置、数字、道具、光）。
3. `Action, in order:` 短横线逐条写时间线，每条一个因果：拱走 6 → 放下 7 → 拼成 2027 → 花字淡入 → 结尾定格。
4. 每个动作写清爪的分工（规则 5）：`reaches out one hand and gently nudges ...` / `using both paws he slowly lowers ...`
5. 文字出现时机：`As the 7 settles, ... softly fades in at the top center of the frame.`
6. 结尾：`Hold this final pose to the end.`
7. 收尾约束：`Camera stays perfectly still ... no watermark, no logo, no captions, no subtitles, no UI overlay; the only lettering is 2026 becoming 2027 and Happy New Year ♡.`
8. 参数：duration = 原片时长向上取整（上限 15s）、aspect 9:16、resolution 768P（原片 720p 足够，2K 更贵）。

## 风格配方：奶油暖调 · 节日萌物（跨年/新年系列）

复刻同款时直接沿用这套视觉设定：

| 元素 | 写法 |
|---|---|
| 画风 | 2D 柔光插画，细腻渐变 + 轻描边，与角色画风一致（不是 3D 毛绒） |
| 色板 | 奶油米色/暖白为主，深红作唯一强调色（数字、丝带、花字） |
| 场景 | 毛绒白色台沿横贯画面约 42% 高度；台面=软毛地面；右上虚化背景挂暖黄串灯散景 |
| 道具 | 牛皮纸礼物盒 + 红白格子丝带蝴蝶结 + 松果；红丝带吊着数字（带蝴蝶结） |
| 数字 | 圆胖手绘感、深红闪粉立体数字，占画面高度约 1/4，立在左下地面 |
| 花字 | 深红细线条手写体，居中置顶，带一个空心小爱心 ♡ |
| 质感 | 暖光、浅景深、轻微辉光；镜头全程锁定不动 |

## 实测坑（必须避开）

1. **ImageGen 编辑大 PNG 会爆栈**：1536×2688 PNG（4.5MB）传给 ImageGen 编辑会报 `Maximum call stack size exceeded`（不扣积分）。先转 JPG quality 92（≈600KB）再传，一次成功。
2. **首尾帧模式景别会略推近**：成片比首帧更满更紧（人物更大、下沿数字更贴底）。可接受；要贴原景别需在提示词强调 `keep the wide framing of the first frame` 或改用路线 B。
3. **中间过程必须写进提示词**：只给首尾帧不写过程，模型会让数字原地变形；必须把中间态（6 滚出画面、7 吊在丝带上、丝带在爪里）逐条写出来。
4. **花字别在第一帧就出现**：首帧留白 + 尾帧才加字 + 视频里 `fades in` 指定时机。
5. **音轨要检查**：MiniMax H3 默认自带音乐；生成后测每秒 RMS 确认有声、结尾收干净。想静音要显式处理。
6. **验收三件套**：① `fps=1` 联系表看动作顺序与文字；② 四角 384×160 裁切查水印/角标；③ 逐帧看手（拱的手、吊丝带的双爪）有没有多生或缺失。
7. **本地 FreeVideo 没起时**：`FreeVideo-engine/agent/endpoint.json` 里的端口可能已过期，curl 无响应 → 直接走云工具，别反复重试本地。
8. **积分预算先报**：ImageGen 约 5–10/张；VideoGen 约 50–100/5s，15s ≈ 150–300。一条流程（1 首帧 + 1 尾帧 + 1 条 15s）≈ 160–320 积分，重跑视频再 +150–300。生成前先告诉用户。

## 自检清单（生成前逐条过）

- [ ] 已拆出时间线表（到 0.5s），角色映射表写明功能位
- [ ] 首帧：9:16 + 画风统一到角色画风 + 顶部留白 + 角色锚定句 + 解剖约束 + 只出现必要文字
- [ ] 尾帧：只列要改的 2–4 件事 + 首尾各一句「其余不变」
- [ ] 视频提示词：锁镜头 → Opening state → Action in order → 定格 → 无水印收尾
- [ ] 没有角色名、没有外观形容词（云工具用 image N；本地用 @ 句柄）
- [ ] 参考图路径核对过（软软=粉 202102，熊宝=棕 202902）
- [ ] 每一步都看过上一张图/成片再进下一步
