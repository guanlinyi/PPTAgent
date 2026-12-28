# 在标准 Actions 运行器上试用 Codex 和 PPT Master

本实验检验无付费推理 API 的选题与制稿流程。GitHub Models 已于 [2026 年 7 月 30 日退役](https://docs.github.com/en/github-models)。运行器使用 Ollama 本地运行 Qwen3.5 2B，Codex CLI 使用 OSS 模式。公开仓库的标准运行器适用 [GitHub 免费计算规则](https://docs.github.com/en/billing/concepts/product-billing/github-actions)。

## 已验证的范围

[成功运行](https://github.com/guanlinyi/PPTAgent/actions/runs/52262844639) 用时 4 分 24 秒。[首次试验](https://github.com/guanlinyi/PPTAgent/actions/runs/52262006863) 中模型尝试调用未启用的云搜索，之后改为由 Python 单独检索。实验没有更改主分支的定时任务。

- [试验工作流](../../../.github/workflows/codex-test.yml) 安装固定版本的 PPT Master、Codex CLI 和 Ollama。code/search.py 从订阅源检索过去七个完整 UTC 日的 AI 候选，本次得到 24 条。
- 编者核对五个案例并整理到 input/brief.json。模型通过显式的 $ppt-master 提示从三条候选中选定优先试验。模型返回 A，指手机端文本生成，没有附上所要求的理由。模型没有自主撰写或核实五个案例。
- code/deck.py 将选择映射到末页，code/build.sh 运行 PPT Master 的验证和发布工具。PPTX、PDF、来源和预览保存在 output/，见 [云端成果包](https://github.com/guanlinyi/PPTAgent/actions/runs/52262844639/artifacts/18037311200)。
- [固定稿工作流](../../../.github/workflows/agents-report.yml) 可复现本期基础版，不调用模型。实时选题试验依赖当周三条标题，跨周运行前需要更新选项、日期和已核对稿件。缺少对应标题或模型未返回可识别选项时停止，避免将旧稿误标为新一期。
