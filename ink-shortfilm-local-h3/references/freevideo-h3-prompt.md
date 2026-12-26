# FreeVideo 本地 H3 I2VA 提示词规范（实测）

## 固定结构（三段式，空行分隔）

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] Traditional Chinese ink wash painting on aged slightly yellowed xuan rice paper, ... The shot begins from the composition of <Picture 1>: ... No subtitles, no on-screen text.

overall_soundscape: Quiet morning air in a courtyard, a faint breeze through bare locust branches, a very light steam hiss, and one distant sparrow call.

non_diegetic_music: N/A
```

- 首行：I2VA 对齐句，`<Picture 1>` 与 `[Shot 1]` 在同一段独立任务里一一对应。
- 结构化部分用英文，字段名与顺序不得改动；`non_diegetic_music: N/A` 表示配乐后期统一铺，不交给 H3 生成。
- 末尾保留 `No subtitles, no on-screen text.`
- 每段视频是独立 6 秒 I2VA 任务，所以每段首行都写 `[Shot 1]` / `<Picture 1>`，不要写成全局镜号。

## 逐句对齐实帧（最关键）

1. MOSS 出图后，实测并记录每个主体的比例位置、朝向、手的位置、碗是否盛饭、猫的花纹。
2. 把这些实测值逐句写进 `integrated_multimodal_description`，不要用分镜表里的理想值。
3. 例：镜 4 实帧是花猫「朝右看小猫」，提示词若沿用「facing left」会导致模型硬转向；必须按实帧写 `facing right toward the kitten`。
4. 提示词里写了但首帧没有的东西会凭空出现；先补首帧，再改提示词。

## 动作与运镜

- 固定镜头只写 `the camera holds a static shot`，不叠加环绕/推拉等矛盾运镜词。
- 单镜一主动作，按 `0–2s / 2–4s / 4–6s` 分段写时序，比堆三个动作稳定。
- 避免重复指令：实帧老人已抬眼，就不要再写 `lift his gaze`，改写 `keeps his gaze on the empty alley`。
- 动作轻慢，6 秒只放得下一个主要动作 + 一两处环境微动（热气、雾、猫耳）。

## 否定句与风格

- 避免「看不到 X / 只有 X / no X」这类会召唤具体物体的否定句；用正面陈述，例如 `the bluestone steps hold the empty bowl and the cat` 代替 `only the bowl and the cat remain`。
- 风格否定词（not 3D / not photo）可省略，靠首帧锁定即可。
- 水墨要写「ink varies only in tonal density; movement is light and slow」，`rice-white grains in the same tone as the paper`，避免把米饭画成亮白或彩色。

## 提交参数（RTX 3070 8GB 实测）

```json
{
  "kind": "generate",
  "prompt": "<六秒提示词>",
  "width": 960,
  "height": 544,
  "seconds": 6,
  "quality": "light",
  "seed": 102401,
  "media": {"first": "<upload 返回的 file>"},
  "label": "片名s01"
}
```

- 先用 `plan` 估时，再用 `submit --wait` 等待并取 `result.video.url` 下载。
- 每段 6 秒约产 6.583s，后期统一裁成 6.0s（144 帧 @24fps）。
- 实测：960×544 / 6s / light 约 5–6 分钟/段；`quality` 与显卡档次变化时先跑 `plan` 重新估时。
