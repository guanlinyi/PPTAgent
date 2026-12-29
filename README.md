# PPTAgent

[![周报构建](https://github.com/guanlinyi/PPTAgent/actions/workflows/landscape.yml/badge.svg)](https://github.com/guanlinyi/PPTAgent/actions/workflows/landscape.yml) [![论文扫描](https://github.com/guanlinyi/PPTAgent/actions/workflows/atlas.yml/badge.svg)](https://github.com/guanlinyi/PPTAgent/actions/workflows/atlas.yml)

## 论文星球

[![进入 AI 论文观测站，点击亮点阅读研究简介与关注理由](observatory/output/planet.svg)](https://raw.githack.com/guanlinyi/PPTAgent/bb2a860b5456e3b2a9f59d387793a21259d518a1/observatory/output/index.html)

**[打开交互星球](https://raw.githack.com/guanlinyi/PPTAgent/bb2a860b5456e3b2a9f59d387793a21259d518a1/observatory/output/index.html)**　 ·　 [导出 Markdown](https://raw.githubusercontent.com/guanlinyi/PPTAgent/main/observatory/output/papers.md)　 ·　 [下载 PPT](https://github.com/guanlinyi/PPTAgent/raw/refs/heads/main/observatory/output/papers.pptx)　 ·　 [下载离线 HTML](https://github.com/guanlinyi/PPTAgent/raw/refs/heads/main/observatory/output/index.html)

**青绿色 · 研究精选**　 **橙色 · 社区热门**

点击上图进入交互版，再点击发光的论文节点。社区热门从同一期 Hugging Face 论文中选取，票数与评论数均排在前 10%，按票数最多取 4 篇。在侧栏查看研究介绍、论文原图、实验结果和关注理由。两种导出均包含两组论文，重复入选只收录一次。在线版通过第三方 raw.githack.com 展示本仓库的公开 HTML，离线版无需联网即可阅读和导出。

[在 GitHub 阅读全部论文摘要](observatory/output/papers.md) · [重新构建观测站](https://github.com/guanlinyi/PPTAgent/actions/workflows/observatory.yml) · [数据与发布说明](observatory/README.md)

## 已审阅周报与技术图谱

**AI 热点前瞻** · [生成或下载 10 页周报](https://github.com/guanlinyi/PPTAgent/actions/workflows/landscape.yml) · [精选论文索引](atlas/output/edition.md) · [图谱数据](atlas/input)

[![AI 技术图谱，绿色节点标注精选论文的页码](atlas/output/atlas.svg)](atlas/output/edition.md)

打开最近一次成功运行，在 **Artifacts** 下载 PPTX、PDF 和预览图。登录 GitHub 后也可以点 **Run workflow** 重新生成。10 页版使用 PPT Master 和审阅过的论文原图位置，不调用付费模型。下载包保留 30 天。

## 近七天论文雷达

每周一从 [Hugging Face Daily Papers](https://huggingface.co/papers) 读取过去七个完整 UTC 日的论文并按首次发表日期过滤。候选按抓取时的票数排序，未经内容审核，不能直接代表技术趋势。上图仅在更新已审阅的选题数据后变化。

<!-- radar -->
**2026-12-22 至 2026-12-28** · 论文池 105 篇 · 标题关键词匹配，允许跨方向计数。

| 关注方向 | 匹配论文数 | 高票候选（arXiv） |
| --- | ---: | --- |
| 推理与规划 | 6 | [2612.41456](https://arxiv.org/abs/2612.41456) · [2612.37545](https://arxiv.org/abs/2612.37545) · [2612.41432](https://arxiv.org/abs/2612.41432) |
| 轨迹与预测 | 3 | [2612.38896](https://arxiv.org/abs/2612.38896) · [2612.37715](https://arxiv.org/abs/2612.37715) · [2612.37769](https://arxiv.org/abs/2612.37769) |
| 语音与语言 | 13 | [2612.36998](https://arxiv.org/abs/2612.36998) · [2612.38888](https://arxiv.org/abs/2612.38888) · [2612.36623](https://arxiv.org/abs/2612.36623) |
| 空间与视觉 | 12 | [2612.41291](https://arxiv.org/abs/2612.41291) · [2612.41456](https://arxiv.org/abs/2612.41456) · [2612.38897](https://arxiv.org/abs/2612.38897) |
| 内容生成 | 8 | [2612.37079](https://arxiv.org/abs/2612.37079) · [2612.41443](https://arxiv.org/abs/2612.41443) · [2612.36757](https://arxiv.org/abs/2612.36757) |
| 机器人 | 11 | [2612.37032](https://arxiv.org/abs/2612.37032) · [2612.38306](https://arxiv.org/abs/2612.38306) · [2612.37522](https://arxiv.org/abs/2612.37522) |
| 编程与软件 | 6 | [2612.41291](https://arxiv.org/abs/2612.41291) · [2612.39766](https://arxiv.org/abs/2612.39766) · [2612.38632](https://arxiv.org/abs/2612.38632) |
| 智能体 | 26 | [2612.41291](https://arxiv.org/abs/2612.41291) · [2612.39766](https://arxiv.org/abs/2612.39766) · [2612.37536](https://arxiv.org/abs/2612.37536) |
<!-- /radar -->

## 项目入口

- [图谱与自动更新](atlas/README.md) · [本期实验](weekly/experiments/2026-12-29_landscape/README.md)
- [旧版 8 页工作流](https://github.com/guanlinyi/PPTAgent/actions/workflows/weekly.yml) · [配置和验证](weekly/README.md)。sample 免费复现，live 需要付费 OpenAI API，定时运行默认关闭。

公开仓库的运行产物可被其他用户下载，请勿提交密钥或内部资料。论文和插图权利归原作者，外发前请核对许可。
