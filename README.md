# Cheese Video Script

芝士佳心的中文视频文稿助手，当前版本为 **V1.4.0**。支持长短稿，适合数码测评、AI 原理讲解、科技热点和产品展示。默认交付可独立配音的旁白。

## 怎么用

把稿子、字幕或提纲贴给 Codex，调用 `$cheese-video-script`。默认返回一版可以直接念的口播。

- 帮我看看哪里讲不清楚，先别改，挑最重要的两处。
- 这篇压到两分钟。保留我的口气，别动产品演示顺序。
- 只改开头。品牌名、合作说明和结尾原样保留。

## 四种写法

- [差评君](references/chaping.md) 从用户觉得别扭的地方，追到背后的产品规则。
- [老石谈芯](references/laoshi.md) 顺着一项任务，讲清技术在哪一步起作用。
- [小Lin说](references/xiaolin.md) 跟着一笔账或一个决定，看清各方的选择。
- [影视飓风](references/ysjf.md) 把产品放进具体任务里，比较条件改变后的结果。

可以指定一种写法，也可以让助手根据素材选择。

## 安装

下载本仓库并解压，将含有 SKILL.md 的目录命名为 `cheese-video-script`，放进 Codex 的 skills 目录（默认 `~/.codex/skills/`），重新打开会话。

可选的核对脚本使用 Python 标准库，在本地检查数字、必留词和指定步骤的字面顺序。详见[交稿核对](references/check.md)。提示需要结合原稿判断，时长为估算。

只想选题或拟标题，可以用 [Cheese Video Title](https://github.com/cookie250709/video-titles)。
