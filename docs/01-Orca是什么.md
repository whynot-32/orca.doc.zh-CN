# Orca 是什么？

[全部文档](../README.md) · 入门 · 01 / 75 · [英文原文](https://orca.dev/docs)

> Orca 是开源桌面集成开发环境（IDE），能在彼此隔离的 Git 工作树中并行运行 Claude Code、Codex、Gemini CLI 等编程智能体。

Orca 是一款开源桌面集成开发环境（IDE），可以并行运行多个 AI 编程智能体。每项任务都拥有独立的 Git 工作树和智能体会话（可使用终端，部分智能体还支持[聊天界面](22-聊天界面（原生聊天）.md)），也可以单独打开浏览器标签页。这样就能把工作分给 Claude Code、Codex、Cursor CLI、Antigravity 等受支持的智能体，无需暂存改动或来回切换分支，也不会丢失上下文。

[![Orca 主窗口，侧边栏列出工作树，拆分的窗格中显示智能体终端和差异视图](../assets/images/orca-split-screen.jpg)](../assets/videos/orca-split-screen.mp4)

[▶ 播放本地演示视频（MP4）](../assets/videos/orca-split-screen.mp4)

*Orca 主窗口，侧边栏列出工作树，拆分的窗格中显示智能体终端和差异视图*

<a id="when-to-use-orca"></a>

<a id="what-you-can-do-with-orca"></a>

## Orca 能做什么

- **让智能体在相互隔离的分支上并行工作**。把同一项任务交给不同工作树中的两三个智能体，比较它们的代码差异，选出最佳方案交付。
- **逐行审查 AI 改动并反馈**。对照基准引用检查改动，在差异块内直接批注，再把所有意见汇成一条修改提示发给智能体。
- **沿用自己的订阅**。接入 Claude Code、Codex、Cursor CLI、Gemini CLI 等数十种命令行工具，一键启动。部分服务商还支持用量跟踪和账号切换。
- **按算力所在位置运行智能体**。可在本地桌面上运行，也可通过 [SSH](52-SSH工作树.md)、[远程 Orca 服务器](53-远程Orca服务器.md) 或用完即弃的[云虚拟机](51-Orca的运行方式.md#4-cloud-vms-per-workspace-environments) 工作。
- **把重复性工作交给机器人**。设置一位 AI 队友，给它配上独立的记忆、定时任务以及 Slack、GitHub 或 Linear 连接器。参见[机器人快速入门](45-机器人快速入门.md)。

<a id="what-orca-is-not"></a>

## Orca 的功能边界

- **模型由你选择的服务商提供**。Orca 使用你自己的订阅或 API 密钥运行你熟悉的智能体命令行工具。
- **版本控制仍由 Git 负责**。每个工作树都是标准的 Git 工作树。你随时可以用 `cd` 进入工作树，执行常规的 `git` 命令。
- **Orca 不提供托管 VPS**。它默认在你的桌面上运行。远程计算始终在你控制的机器和云账号中进行。

<a id="next-steps"></a>

## 下一步

- [安装 Orca](02-安装.md)，下载 macOS、Windows 或 Linux 版并配置更新。
- [第一次同时运行三个智能体](03-第一次同时运行三个智能体.md)，从空白窗口开始，让三个智能体并行工作，审查差异并发起拉取请求。
- [Orca 的运行方式](51-Orca的运行方式.md)，在本地桌面、SSH 目标主机、远程 Orca 服务器和云虚拟机之间选择。
- [机器人快速入门](45-机器人快速入门.md)，创建机器人，交给它第一项工作，并接入 Slack、GitHub 或 Linear。

---

[下一篇 · 安装](02-安装.md)
