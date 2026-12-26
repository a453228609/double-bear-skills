# 本机 FreeVideo 环境与 CLI（实测路径）

## 引擎布局

- 引擎根目录：`H:/Program Files (x86)/FreeVideo/FreeVideo-engine`
- 统一 Python：`H:/Program Files (x86)/FreeVideo/FreeVideo-engine/envs/unified/Scripts/python.exe`（已装 `av`、`numpy`、`PIL`）
- 源码目录：`H:/Program Files (x86)/FreeVideo/FreeVideo-engine/launcher/source/<时间戳-哈希>/`（版本号会变，用 glob 匹配最新的 `freevideo_engine/image_gen/moss_layout.py`）
- 服务端口：`http://127.0.0.1:8188`（FreeVideo 的 ComfyUI 服务）
- 鉴权 token：`FreeVideo-engine/agent/token`，下载媒体时 HTTP 头 `Authorization: Bearer <token>`
- 本机没有独立 ffmpeg / ffprobe；合成与检查全部用 PyAV。

`scripts/fv_cli.py` 会自动发现上述路径，无需手工改时间戳。

## CLI 调用方式

```bash
PY="H:/Program Files (x86)/FreeVideo/FreeVideo-engine/envs/unified/Scripts/python.exe"
ROOT="H:/Program Files (x86)/FreeVideo/FreeVideo-engine"
"$PY" -B -I -X utf8 -m freevideo_engine.agent.cli --root "$ROOT" status
```

- `--root` 含空格时必须整体加引号，否则命令静默失败或 JSON 输出为空。
- 常用子命令：`status`、`guide`、`capabilities`、`schema`、`upload <file>`、`generate-image`、`plan <job.json>`、`submit <job.json> --wait`、`jobs`、`job <id>`。
- `generate-image` 支持 `--model moss-image-sft --width 1344 --height 768 --prompt <file内容> --label <名> --wait`。
- 每次换机/换版本先跑 `status` / `guide` / `capabilities` / `schema` 确认真实规格，不要凭记忆猜字段名。

## 实测环境（2026-12-26）

| 项 | 值 |
|---|---|
| FreeVideo 引擎 | 0.7.10 |
| GPU | RTX 3070 8GB |
| 文本编码器 | `qwen3vl_32b_minimax_h3_nvfp4_awq` |
| 缓存 | `int8_convrot` |
| LoRA | 4 步 turbo LoRA |
| VLM | 就绪 |
| 首帧模型 | `moss-image-sft`，1344×768，约 4–5 分钟/张 |
| H3 I2VA | 960×544，6s，light，约 5–6 分钟/段 |
| 全程耗时 | 5 帧 + 5 段 + 多轮重出约 55 分钟 |

## 下载媒体

```python
import urllib.request
from pathlib import Path
root = Path(r"H:/Program Files (x86)/FreeVideo/FreeVideo-engine")
tok = (root / "agent" / "token").read_text(encoding="utf-8").strip()
url = "http://127.0.0.1:8188/freevideo/agent/v1/media/input/.../file"  # 或 API 返回的 url
req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok})
Path("out.png").write_bytes(urllib.request.urlopen(req, timeout=180).read())
```
