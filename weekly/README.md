# AI 热点前瞻

工作流位于 [.github/workflows/weekly.yml](../.github/workflows/weekly.yml)。首次推送该文件自动复现 2026-12-21 至 27 日的样稿，不调用付费模型。运行完成后从 Actions 的 Artifacts 下载 PPTX、PDF、缩略图、研究底稿和检查结果。

## 联网周报

在仓库 Settings → Secrets and variables → Actions 创建密钥 OPENAI_API_KEY。手动运行 AI weekly，选择 live。可通过变量 RESEARCH_MODEL 更换支持 Responses API 联网检索和 JSON 的模型，默认 gpt-5-mini。变量 ENABLE_WEEKLY 设为 true 后每周一北京时间 08:17 计划运行，可能排队。实时模式按 API 计费。输入为最近七个完整 UTC 日，只采纳 AI 相关材料。按返回的搜索来源、日期、数量和长度检查，不合格则停止，不会悄悄换用旧稿。仍需人工复核事实、引用和预测。

## 实现和验证

code/research.py 调用 web_search。示例输入 input/2026-12-27.json 由人工选题和原文核对生成。code/render.py 按固定版式构建八页 SVG，code/build.sh 使用 PPT Master 8.3 的 Quick Mode 验证和发布，再由 code/check.py 检查字号并输出来源链接。此版没有在 Actions 内启动自主设计的 Codex Agent。输出在 output/。除首次样稿外，不要把实时输入或输出提交到仓库。

本地复现使用工作流中列出的 Python 依赖、LibreOffice 和中文字体。将 M 设为固定版本 skills/ppt-master 的绝对路径，在仓库根目录执行 bash weekly/code/build.sh。完成标准为八页可编辑、字号至少 10 磅、渲染检查通过且五项都有原文链接。运行历史与日志见 Actions。
