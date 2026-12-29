# AI 论文观测站

[在线交互版](https://raw.githack.com/guanlinyi/PPTAgent/802e1c7a441f8fef639a26cad8cc468391affcd0/observatory/output/index.html) 使用第三方 CDN 读取公开的 GitHub 文件。可以直接下载 output/index.html 在浏览器离线打开。打开任意亮点后，地址末尾的 #论文编号 可以定位到该篇论文。桌面显示侧栏，手机显示下方详情。候选扫描与审阅发布独立运行。

## 两组论文

青绿色表示研究精选，橙色表示社区热门。两组按 arXiv 编号合并，重叠论文展示橙色，侧栏和导出标明两组身份。热门排序独立于精选。票数和评论数为社区讨论快照，不能推断研究质量或全网热度。

在 observatory 目录执行 `python code/heat.py YYYY-MM-DD`，填入选题周期的结束日。程序读取七日内 Hugging Face Daily Papers 工作日榜单，限定首次发表日期、按论文编号去重，将每篇的赞成票与评论数保存到 input/heat.json。两项均需为正、排名均进入前 10%（名额向上取整、同分同名次），按票数、评论数降序及编号升序最多选 4 篇。若当期热门尚无审阅结果，构建会列出缺少的论文编号，避免无声漏掉热门点。将内容补入 input/papers.json，并用 selected 表示是否同时属于研究精选，reviewed 表示是否通过审阅。提交两份输入后触发发布。周报热度不随社区后续投票波动。

## 发布一期

修改 input/papers.json，给出期次、论文信息、经审核的介绍和结论，以及 PDF 页码、图号、裁取范围与 SHA-256。每期最多展示 12 篇，建议保留 8 个研究精选名额和 4 个社区热门名额。Actions 中的 Paper observatory 在数据或代码变更时自动运行，也支持手动运行。上游 PDF 改版需要重新核对裁图。插图和论文权利归原作者。

在本目录执行 python code/prepare.py 下载原文并提取插图，python code/build.py 生成 README 星球 SVG、交互式单文件网页、Markdown 和可编辑 PPT，python code/test.py 检查桌面与手机交互。Python 依赖见工作流，测试使用 Chrome 或 Chromium。仅发布审核后的内容，页面不调用模型或外部脚本。网页、PPT、Markdown 共用同一份记录，下载始终包含全部闪烁节点。

验收包含逐点核对详情及图片、原图放大、下载文件比对和移动端宽度检查。工作流产物提供两种尺寸的页面截图。
