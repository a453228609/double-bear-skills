# double-bear-skills

软软 × 熊宝自有 IP 短视频与影像技能合集，含本地水墨短片实拍链路与项目复盘。每个 skill 一个顶层目录，目录内 `README.md` 记录该技能的调用话术与用法。

## 分类介绍

### 自有 IP 短视频与分镜

| Skill | 简介 | 用法 |
|---|---|---|
| `mengwu-shortvideo-h3` | 为 `@王软软` / `@熊宝` 生成互动短视频分镜与 MiniMax H3 Ref2VA 提示词，支持剧情向、卡点舞与参考视频同款复刻（首尾帧）三类 | [README](mengwu-shortvideo-h3/README.md) |
| `cinematic-dialogue-remix-storyboard` | 参照现成分镜稿的格式与镜头语法，改编经典对手戏并只读套入自有角色 | [README](cinematic-dialogue-remix-storyboard/README.md) |

### 影像生成与风格处理

| Skill | 简介 | 用法 |
|---|---|---|
| `ink-shortfilm-local-h3` | 本机 MOSS-Image 控位首帧 + MiniMax H3 I2VA + PyAV 后期，端到端制作国风水墨短片 | [README](ink-shortfilm-local-h3/README.md) |
| `anime-style-transfer` | 照片 / 图片转动漫风格，14 种预设，含人脸保真度控制与零积分离线兜底 | [README](anime-style-transfer/README.md) |

### 项目复盘

| 日期 | 项目 | 复盘 |
|---|---|---|
| 2026-12-26 | 《一碗饭》30 秒国风水墨短片（本地 MOSS + H3） | [`retrospectives/bowl-of-rice-2026-12-26.md`](retrospectives/bowl-of-rice-2026-12-26.md) |
| 2026-12-30 | 《无间道》天台见面 25 秒分镜改编 | [`retrospectives/infernal-affairs-storyboard-2026-12-30.md`](retrospectives/infernal-affairs-storyboard-2026-12-30.md) |
| 2026-12-31 | 《跨年 2026→2027》同款复刻（软软 & 熊宝） | [`retrospectives/cross-year-2027-replica-2026-12-31.md`](retrospectives/cross-year-2027-replica-2026-12-31.md) |

## 仓库结构

每个 skill 目录统一包含：

- `README.md`：调用话术、可指定维度与使用提醒
- `SKILL.md`：触发条件、工作流与硬规则（WorkBuddy 技能加载入口）
- `references/` `assets/` `scripts/`：按需加载的规范、模板与可执行脚本

`retrospectives/` 存放项目复盘记录，沉淀实测数据与迭代轨迹。
