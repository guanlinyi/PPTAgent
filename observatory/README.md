# AI 论文观测站

[在线交互版](https://raw.githack.com/guanlinyi/PPTAgent/main/observatory/output/index.html) 使用第三方 CDN 读取公开的 GitHub 文件。可以直接下载 output/index.html 在浏览器离线打开。打开任意亮点后，地址末尾的 #论文编号 可以定位到该篇论文。桌面显示侧栏，手机显示下方详情。候选扫描与审阅发布独立运行。

## 发布一期

修改 input/papers.json，给出期次、论文信息、经审核的介绍和结论，以及 PDF 页码、图号、裁取范围与 SHA-256。一个版本收录 1 至 8 篇审核通过的论文。Actions 中的 Paper observatory 在数据或代码变更时自动运行，也支持手动运行。上游 PDF 改版需要重新核对裁图。插图和论文权利归原作者。

在本目录执行 python code/prepare.py 下载原文并提取插图，python code/build.py 生成 README 星球 SVG、交互式单文件网页、Markdown 和可编辑 PPT，python code/test.py 检查桌面与手机交互。Python 依赖见工作流，测试使用 Chrome 或 Chromium。仅发布审核后的内容，页面不调用模型或外部脚本。网页、PPT、Markdown 共用同一份记录，下载始终包含全部闪烁节点。

验收包含逐点核对详情及图片、原图放大、下载文件比对和移动端宽度检查。工作流产物提供两种尺寸的页面截图。
