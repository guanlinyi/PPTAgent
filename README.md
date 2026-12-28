# PPTAgent

在 GitHub Actions 中生成 AI 热点前瞻周报。项目按固定版式生成 8 页幻灯片，使用 [PPT Master](https://github.com/hugohe3/ppt-master) 导出可编辑的 PowerPoint 并检查渲染效果。

在 [Actions](../../actions/workflows/weekly.yml) 选择 Run workflow。选择 `sample` 可免费复现样稿，选择 `live` 会调用付费的 OpenAI API 检索最近七个完整 UTC 日的 AI 动态。定时运行默认关闭。

从运行页面的 Artifacts 下载 PPTX、PDF、预览和来源清单。公开仓库的运行结果可被其他用户下载，请勿提交密钥或内部资料。

[配置和验证说明](weekly/README.md)
