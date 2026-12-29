# AI 热点前瞻 · 论文原图实验

本期覆盖 2026 年 12 月 22 至 28 日。目标是让每张图都能支撑一句可核对的技术判断。七页样稿已在云端工作区生成，未替换主分支工作流。

## 复现

在实验目录执行。沿用仓库工作流中的 PPT Master 8.3.0（b2b44dfd7e3b2ac1b62cd722aec4236e9d4b8e4c）、LibreOffice、中文字体及 Python 环境，额外安装 Pillow、PyMuPDF、python-pptx。M 指向 skills/ppt-master 的绝对路径。执行 bash code/build.sh。产物在 output/AI-weekly.pptx 和同名 PDF。首次运行下载原论文，PDF 变更后须重新核图。第三方图片保留作者权利，外发前请核对授权。

## 选题和选图

执行 python code/discover.py 2026-12-28 可重新拉取每周工作日榜单，按七日发表窗口过滤，结果在 input/日期/pool.json。热度只用于发现候选。此次从 7 份候选 PDF 用 code/survey.py 生成前十页缩略图，再由本次会话的视觉模型检查整图、图注和正文。下期需重新选题、核实仓库及报告、编排页面。脚本只回放本期已审核的选图和排版，尚未在 Actions 接入自动视觉审稿。

- Uspace 图 1 把输入、等待、回答和重建放在同一时间线上。图 4 的多场景示例在封面过密。
- OneFlow 图 2 给出连续三个重规划时刻，能解释并行机制。机器人视频帧无法单独说明计算流程。
- Nested-MoE 图 2 保留删除顺序和联合训练两步。右侧单列数字来自论文摘要，避免把准确率保留比例读成绝对准确率。
- WorkX 图 1 直接显示路由和两个后端。正文保留成本和质量两项指标。
- WebsiteBench 图 1 展示修改资料的完整操作。图 2 更适合说明测试环境，和本页问题关联较弱。
- 3DGameAgentBench 图 6 保留分母、未决项和图例。游戏截图无法支持失败率判断。
- RSIBench 作为备选暂不入稿，避免编程智能体评测占据过多篇幅。

## 验收

code/figures.py 记录页码、图号和 PDF 坐标，按四倍分辨率提取，不重绘。code/report.py 生成可编辑文字与演讲备注。PPT Master 验证文字底稿后，code/finish.py 嵌入原图并绑定链接。code/qa.py 验证字号和链接，另需目视检查 output/preview.jpg 及原尺寸 PDF。字号限制适用于新增文字，论文内嵌字随图片等比缩放。
