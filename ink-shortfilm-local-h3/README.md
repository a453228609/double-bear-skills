# ink-shortfilm-local-h3

[← 返回仓库总览](../README.md)

在本机 FreeVideo 引擎上端到端制作国风水墨 AI 短片：MOSS-Image 布局 JSON 精确控位首帧 → MiniMax H3 I2VA 逐镜生成 → PyAV 拼接、宣纸留白过渡与配乐合成。全程本地，不调用云端。

## 最简话术

```text
用本地 H3 做一支 30 秒国风水墨短片：一个老人每天给流浪猫留一碗饭，有一天猫带来了一只小猫
```

## 指定流程 / 修复问题

```text
按 ink-shortfilm-local-h3 的流程做成 5 镜水墨短片，首帧站位用 MOSS 布局控一下
```

```text
水墨跑偏成彩铅了，两只碗画成三只，按 MOSS 拆框重出首帧
```

## 目录文件

- `SKILL.md`：完整流程、RTX 3070 8GB 实测参数与两轮审核流程
- `references/`：FreeVideo H3 提示词结构、本机环境、MOSS 布局规范、PyAV 后期
- `scripts/`：MOSS 提示词、FV CLI、拼图检查与后期合成脚本
- `assets/`：水墨风格块与布局 JSON 示例
