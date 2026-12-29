# AI 技术图谱

目标是把已核对的周报和最新候选分开呈现。图谱由 GitHub 直接显示 SVG，无需第三方看板。支持 CSS 动画的客户端可看到流动虚线，静态模式仍保留连线、文字和页码。

## 数据与更新

- input/YYYY-MM-DD.json 保存每期审阅快照。paths 每行由输入、方法、任务、系统组成。相邻列顺序相连。bridges 每项记录起始列、源行、目标行，从 0 起算，连至下一列。连线仅表示可选技术组合。bands 展示跨系统能力。节点用名称或 [名称, 页码] 表示，papers 对应 [页码, 项目, arXiv 编号]。首页采用最新快照，历史版本按日期保留。
- AI atlas 每周一 01:27 UTC（北京时间 09:27）及图谱配置更新时运行。也可手动运行。GitHub 可能延迟调度。工作流仅向 main 提交 README 和三项输出，无变化就跳过。公开库长时间不活跃可能暂停定时任务。
- python3 atlas/code/radar.py 读取 Hugging Face 日榜，以 arXiv 编号去重，保留七个完整 UTC 日首次发布的论文。按英文标题关键词粗分，写入 README 指定区间和 output/counts.json。失败时不发布。python3 atlas/code/render.py 用最新审阅快照和候选数量生成 output/atlas.svg 和 output/edition.md。
- 验收时检查 SVG、论文索引和 README 统计是否对应。候选不自动写入审阅快照。10 页 PPT 固定读取本期快照，不随未审核的数据改变。
