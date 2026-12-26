# MOSS-Image 布局规范（本机实测）

## 为什么用布局 JSON

纯文字百分比控位（「38% 处」）在 MOSS-Image 上不稳定，人物与猫容易挤到同一侧。MOSS 支持在提示词里附带 JSON 布局描述，先写 `summary.caption` 描述整幅画面，再用 `items` 给出每个角色/道具的比例框，由 FreeVideo 自带 `moss_layout.compile_layout` 转成 `abs_centralized / yxyx` 像素框。实测 5 张首帧站位、纸色、光向均一致。

## 布局定义格式

参考 `assets/layout_example.json`：

```json
{
  "name": "s01",
  "width": 1344,
  "height": 768,
  "style": "<水墨风格块 + 解剖学约束>",
  "caption": "<整幅画面描述：光向、雾、留白、唯一彩色>",
  "items": [
    {
      "label": "character",
      "caption": "An elderly Chinese man ...",
      "palette": ["ink black", "diluted grey ink"],
      "box": [0.18, 0.22, 0.44, 0.96]
    },
    {
      "label": "object",
      "caption": "A coarse clay bowl ...",
      "palette": ["ink black", "paper white", "vermilion red"],
      "box": [0.39, 0.58, 0.56, 0.83]
    }
  ]
}
```

- `box` 为 `[left, top, right, bottom]` 比例值（0–1），不是像素。
- `label` 用 `character` / `object`；`palette` 写墨色与主色。
- 调用 `scripts/moss_prompt.py <layout.json>` 生成编译后的 MOSS 提示词，再用 `scripts/fv_cli.py generate-image --model moss-image-sft --width 1344 --height 768` 提交。

## 实测硬规则

1. **同模型多主体计数必须拆框**：把「两只碗」写进同一个 object 框，MOSS 会额外再生成一只碗；拆成两个独立 object 框并在整幅 caption 首句写 `Exactly two coarse clay bowls appear in the entire picture` 后才准确。
2. **跨镜外貌锚点逐张复述**：白胸白前爪、黑布鞋、无腰带这类细节，只要有一张漏写，那一张就会换装/换特征。每条 `caption` 与整幅 `caption` 都要复述。
3. **框之间不要重叠到互相吞噬**：两个道具框要有清晰间隔；人物与手持道具允许部分重叠，但需分别写明「held in both hands」。
4. **水墨强约束**：默认模型必出彩铅/淡彩插画（黄叶、红门、褐色树干）。必须写 `ONLY black ink and diluted grey ink washes on paper`，并指定 `bare old locust tree`（无叶），护住上半幅留白。
5. **解剖学与物理常识写进正文**：工具没有独立 negative_prompt 框，把 `ANATOMY AND PHYSICS MUST BE CORRECT: ...` 与 `No text, no watermark, no logo, no signature, no seals, no calligraphy` 直接拼进正文。
6. **生成后逐张 ViewImage 核对**：坐标、朝向、手的位置、数量、跨镜锚点全部实测，再据此改 H3 提示词。

## 实测耗时

RTX 3070 8GB，`moss-image-sft`，1344×768：约 4–5 分钟/张。5 张首帧含多轮重出约 25–30 分钟。
