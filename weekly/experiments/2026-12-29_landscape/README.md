# 十页原图周报

目标是让 GitHub 托管的 Ubuntu runner 重建 2026 年 12 月 22–28 日的审阅版，不用模型密钥。Actions → AI landscape → Run workflow。下载 Artifacts 中的可编辑 PPTX、PDF 和两份预览。

入口为 code/cloud.sh。根据 source-figures 中的输入清单从 arXiv 下载论文，检查 SHA-256，提取原图。PPT Master 导出底稿，explainer 加入通俗讲解，field-map 加入论文标题和导航，最后用 atlas/input/2026-12-28.json 绘制技术全景，添加反馈路径和 WIPO 参考图。前述各项同属这次实验，未替换原先的正式周报。依赖见 .github/workflows/landscape.yml。若来源文件改变，重新审核图号和截取范围，不能只更新哈希。

验收要求包括 10 页、六篇英文原题、内外部跳转以及可供复核的整套预览。首轮验证记录见 [Actions](https://github.com/guanlinyi/PPTAgent/actions/runs/52474238585)。此工作流复现实验，不生成未经审阅的新一期。新选题、视觉选图和撰稿仍需独立审核。
