# Rosette · 罗盘玫瑰

<p align="center">
  <img src="previews/avatar.png" width="192" alt="Rosette">
  <img src="previews/standard/idle.gif" width="192" alt="Rosette idle">
</p>

**一位随时准备与你探索未知的 AI 智能伙伴。** 粉发、豆豆眼、红围巾、罗盘发饰与笔记本，贴纸风 Q 版设计。

**An animated AI companion mascot.** Rose-pink hair, bean-shaped eyes, a red scarf, compass hairpin and notebook. Built for use in compatible sprite-based companion applications.

![Animation preview](previews/all-states.gif)

## 下载 / Download

| 资源 / Asset | 说明 / Description |
| --- | --- |
| [v2 spritesheet](final/spritesheet-extended.png) | 1536 × 2288；9 种动画 + 16 个视线方向 |
| [v1 spritesheet](final/spritesheet-standard.png) | 1536 × 1872；9 种动画 |
| [MP4 preview](previews/all-states.mp4) | 全状态动画 / all-state motion |
| [Look loop](previews/look-loop.gif) | 视线环绕 / gaze animation |
| [Direction sheet](qa/directions.png) | 16 方向对照检查 |
| [SHA256SUMS](SHA256SUMS) | 完整性校验 / integrity |

## 在 ChatGPT / Codex 中使用

如果你的客户端支持自定义智能伙伴或桌面 Pet，将 `final/spritesheet-extended.png` 提供给支持创建自定义 Pet 的客户端或助手，请求使用该图集创建并选择 Rosette。原始 v2 图集已在制作时通过验证并应用于 Dot。各客户端及账户的功能可能不同，此仓库不包含 OpenAI 平台代码，也不自动修改账户设置。

For applications supporting custom sprite pets, use the v2 PNG; the nine-row v1 PNG is also provided. This repository is not a standalone app or official OpenAI project.

## 精灵图规范 / Atlas layout

All cells are 192 × 208 pixels, 8 columns, transparent RGBA PNG. Row and column indices start at zero.

| Row | State | Frames |
| --: | --- | --: |
| 0 | idle | 6 |
| 1 | running-right | 8 |
| 2 | running-left | 8 |
| 3 | waving | 4 |
| 4 | jumping | 5 |
| 5 | failed | 8 |
| 6 | waiting | 6 |
| 7 | running / active work | 6 |
| 8 | review | 6 |
| 9 | look 0°–157.5° | 8 |
| 10 | look 180°–337.5° | 8 |

v2 第 0 行第 6 列为中性视线帧，不计入 idle 动画循环。视线 0° 向上、90° 向右、180° 向下、270° 向左，每 22.5° 一个方向。空余单元格保持透明。
The v2 neutral gaze is at row 0, column 6. Angles progress clockwise from up. Unused cells are transparent.

## 开发 / Tools

```sh
python -m pip install -r requirements.txt
python tools/atlas.py validate final/spritesheet-extended.png
python tools/atlas.py extract final/spritesheet-extended.png build/frames
python tools/atlas.py assemble build/frames build/rebuilt.png
```

The independent Python/Pillow utility validates cell geometry, alpha occupancy and transparent pixels, extracts frames and reassembles the atlas. The original v2 image was rebuilt pixel-for-pixel in the release check. It is not the official pet validator or a replacement for visual QA.

## 文件 / Structure

- `final/`: the two final sprite atlases and final structural validation.
- `previews/`: final animation GIFs, MP4, stills and avatar.
- `qa/`: final visual and technical quality reports.
- `tools/`: portable frame extraction, assembly and structural validation.

The original reference image, creation prompts, drafts, and intermediate generation outputs are not included. Final quality checks passed; the two reviewed gaze-transition warnings at 157.5° and 337.5° are documented in `qa/pet-quality.json`.

## 许可 / License

- **MIT** for independent software tools in `tools/`: [LICENSE-MIT](LICENSE-MIT).
- **CC BY 4.0** for the final AI-assisted artwork, animations, previews, documentation and QA materials, to the extent the project contributors hold applicable rights: [LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0).
- Attribution: **Rosette · 罗盘玫瑰, by sunjay-lee and contributors**, AI-assisted. Indicate modifications as applicable. Third-party rights and marks are not licensed.

本项目不是 OpenAI 官方项目。仅发布最终版资源，未发布最初参考图和中间制作素材。
