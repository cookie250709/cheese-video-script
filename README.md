# Cheese Video Script

芝士佳心出品的中文短视频口播助手。适合 1 到 3 分钟的科技科普、数码教程、科技新闻和 AI 工具商单。

## 怎么用

把稿子、字幕或提纲贴给 Codex，调用 `$cheese-video-script`。默认返回一版可以直接念的口播。

- 帮我看看哪里讲不清楚，先别改，挑最重要的两处。
- 这篇压到两分钟。保留我的口气，别动产品演示顺序。
- 只改开头。品牌名、合作说明和结尾原样保留。

## 安装

下载本仓库并解压，将含有 SKILL.md 的目录命名为 `cheese-video-script`，放进 Codex 的 skills 目录（默认 `~/.codex/skills/`），重新打开会话。

可选的核对脚本使用 Python 标准库，在本地检查数字、必留词和指定步骤的字面顺序。详见[交稿核对](references/check.md)。提示需要结合原稿判断，时长为估算。

只想选题或拟标题，可以用 [Cheese Video Title](https://github.com/cookie250709/video-titles)。
