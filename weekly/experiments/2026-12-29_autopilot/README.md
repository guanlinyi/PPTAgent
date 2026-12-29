# 从一周候选到 AI 论文简报

[运行实验](https://github.com/guanlinyi/PPTAgent/actions/workflows/autopilot.yml) → Run workflow → 填写截止日期（UTC，含当日，留空为昨天）。下载 pilot-issue 中的 papers.pptx、papers.pdf、papers.md 和离线 index.html。此入口仅按需生成草稿，无发布权限。

[固定实验代码](https://github.com/guanlinyi/PPTAgent/tree/1b22e0597072ca5025e6f8bb8887c307816acf4f/weekly/experiments/2026-12-29_autopilot/code) 与正式观测站隔离。工作流只输入日期，取 Hugging Face Daily Papers 工作日列表，按论文首发日过滤。票数与评论为运行时快照。先取双指标前一成中至多四篇热门，再将其余论文按票数轮流分组，每组由 Qwen3.5 4B 根据标题和摘要开头给出三个候选，依次尝试下载和取图。

阅读环节抽取 PDF 摘要、正文片段和实验句。每篇最多展示前十二页中的五张候选图供视觉模型选择。初稿后另从摘要独立选句解读，校验数字和百分号。PPT Master 生成目录，详情采用观测站左图右文布局。模型可能误读指标或对照条件，引用匹配不能证明语义正确。

检查 pool 与各 reading-* 中的候选、拼图、原图、初稿和复核记录。完成标准为所有分组产出、audit.json 的 missing_indices 为空、PDF 正文和链接检查通过。缺页或出现待复核项时请保留为草稿。首次分阶段试验以 2026-12-21 为截止日。再次运行时源站统计、模型标签与依赖可能变化。
