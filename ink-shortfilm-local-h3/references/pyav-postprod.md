# PyAV 18 后期合成与避坑

## PyAV 18 三个实测坑

1. **`decode(video=0)` 会消耗整包流**：之后再 `decode(audio=0)` 取不到音频。必须用单次 `decode()` 按帧类型分派：
   ```python
   for frame in cont.decode():
       if isinstance(frame, av.VideoFrame): ...
       elif isinstance(frame, av.AudioFrame): ...
   ```
2. **`AudioResampler.resample` 行为**：传 `AudioFrame`（不是 ndarray）；返回值可能是单个 `AudioFrame` 或 list；末尾用 `resample(None)` 取尾包，可能为 None/空 list。统一写一个 `collect(out)` 函数兼容三者。
3. **`AudioFrame.from_ndarray` 输入需 C-contiguous**：`np.ascontiguousarray(mix[i:i+chunk].T)`，`format="fltp"`、`layout="stereo"`，并显式设置 `af.sample_rate = SR`。

## 合成流程（`scripts/post_assemble.py`）

1. 逐段读 clip，取前 `6 * FPS`（144 帧 @24fps），音频按 6s 对齐（补零或截断）。
2. 在每处切点加 0.33s「宣纸留白」过渡：切点前 4 帧淡入纸色 `#EFE7D6`，切点后 4 帧从纸色淡出。片段式时间跳跃（次日 / 三日后 / 雨停）靠它标明，比裸硬切好读得多。
3. 保留 H3 原生环境声（权重 0.78），叠加合成 D 大调五声音阶古琴拨弦 + 箫长音（权重 0.42），软限幅 `tanh(mix * 2.1) * 0.92`。
4. 输出 `libx264`（crf 18, yuv420p）+ `aac`（192k, stereo, 48kHz），同时输出每 2 秒一帧的抽帧总表。
5. 实测成品 RMS 0.067 / peak 0.81。

## 验收清单

- 用 `scripts/contact_sheet.py` 生成每 2 秒一帧总表 + 切点前后各 3–5 帧，放大检查：切点突跳、道具数量、碗是否盛饭、颜色跳变、形象变形、字幕乱码。
- 核对总帧数 = 镜数 × 144（24fps × 6s）；每段 144 帧即无孤帧风险（本机无 ffprobe）。
- 把「动作流畅度、主观听感」列为抽帧无法确认项，交人工播放确认。
- 交付前另做一次「第一次看片」的独立复核，只挑错不改文件。
