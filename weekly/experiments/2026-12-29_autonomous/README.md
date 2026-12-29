# 免费运行器上的自主制稿实验

测试日期为 2026 年 12 月 29 日。研究范围为 UTC 12 月 22 日至 28 日发布的 AI 报道，报道日不一定是事件发生日。目标是观察本地量化模型在没有预写文案、模板或示例幻灯片的情况下能完成哪些工作。

## 复现入口

[手动工作流](../../../.github/workflows/generate.yml) 串联检索、排版和导出。GitHub 需要在默认分支注册该工作流才能显示手动入口，本次未改动默认分支。实测使用分开的[9B 工作流](https://github.com/guanlinyi/PPTAgent/actions/runs/52419816323)和[35B 工作流](https://github.com/guanlinyi/PPTAgent/actions/runs/52419918846)，再用 export.yml 从运行产物导出文件。两者分别在 GitHub 提供的标准 Ubuntu 虚拟机上推理。定时推送没有开启。

1. code/serve.sh 启动 Ollama。code/bench.py 在同一提示下测试两个上下文配置，每次最多生成 100 个 token。参见[常规模型测试](https://github.com/guanlinyi/PPTAgent/actions/runs/52419421347)和[混合专家测试](https://github.com/guanlinyi/PPTAgent/actions/runs/52419748553)。每个作业使用不同的 CPU，结果仅反映这批样本。8K 是窗口设置，输入没有填满 8K。size 字段取自 Ollama 的 /api/ps，不是系统峰值内存。
2. code/research.py 抓取公开订阅源，模型按标题排序。程序读取入选文章，向模型提供每篇最多 1650 个字符的正文摘录。模型决定观点、分析、页数（4 至 7 页）、配色、文本和位置。每页分别推理，未提供历史稿件。网页输入和模型输出均不作为代码执行。
3. 生成阶段读入固定版本 PPT Master 的 SKILL.md、Quick Mode 和执行规范节选。Ollama 直接调用本地模型，不经过 Codex CLI。模型可使用文本、矩形和圆形，自行设计页面。code/publish.py 转换坐标、统一最小字号、处理遮挡与对比度并根据引用标注来源。code/export.sh 使用 PPT Master 的 quick-verify、原生 PPTX 导出和 LibreOffice 渲染检查。
4. 在实验目录使用已安装依赖的环境，将 M 指向 PPT Master 的 skills/ppt-master 绝对路径，执行 bash code/export.sh input/q35 output/q35 可从保存的模型绘图指令复现。q9 同理。GitHub Actions 的输入与页面指令保存在对应研究任务的 artifacts 中。

## 验收边界

文件需可编辑、可渲染，原始内容可追溯到模型输出。保留模型的文案、图形构想和事实错误供评估。技术检查无法验证引用和推断。正文摘录存在截断风险，模型也可能误读统计分母。未经逐条核验，不宜用作正式汇报。
