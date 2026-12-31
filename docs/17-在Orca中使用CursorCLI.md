# 在 Orca 中使用 Cursor CLI

[全部文档](../README.md) · 使用智能体 · 17 / 75 · [英文原文](https://orca.dev/docs/agents/cursor-cli)

> 在工作树中运行 Cursor CLI，使用自动检测、智能体实时状态、聊天界面模型选择和套餐用量监控。

Cursor CLI 是 Cursor 的命令行智能体。Orca 可在[聊天界面](22-聊天界面（原生聊天）.md)或终端标签页中运行它，支持自动检测、实时状态指示、套餐用量跟踪和退出后一键重启。

<a id="setup"></a>

## 设置

1. 按 [Cursor 文档](https://cursor.com/cli)安装 Cursor CLI。
1. 在终端运行 `cursor-agent login`，登录一次即可。
1. 若仍未显示 Cursor，请打开 **Settings → Agents**，点击 **Refresh**。若可执行文件位于 `PATH` 之外，请展开 **Cursor** 所在行，在 **Command** 中设置完整路径。

<a id="launching"></a>

## 启动

在工作区启动器中选择 **Cursor**，或打开终端标签栏的 **New tab** 菜单，选择或搜索 **Cursor**。Orca 会在当前工作树中启动它，在侧边栏跟踪工作中、等待回应和已完成等状态。在 **Settings → Agents** 的 Cursor 行中选择 **Chat** 或 **CLI**，即可指定新会话默认使用的界面。

<a id="model-selection"></a>

## 模型选择

使用终端时请在 Cursor CLI 内配置模型。在[聊天界面](22-聊天界面（原生聊天）.md)中，从输入面板选择模型及该模型支持的推理强度和 Fast 选项。Cursor Chat 会沿用现有的 Cursor 登录状态。如果已退出登录，选择 **Sign in** 启动登录流程。

Orca 还会根据现有 Cursor 登录信息，在状态栏和 **Settings → AI Provider Accounts → Cursor** 中显示套餐用量。参见[用量与速率限制跟踪](26-用量与速率限制跟踪.md)。

<a id="next-steps"></a>

## 下一步

- [聊天界面](22-聊天界面（原生聊天）.md)，了解如何在 Cursor 中使用结构化聊天、内嵌可视化内容和排队发送的后续消息。
- [用量与速率限制跟踪](26-用量与速率限制跟踪.md)，在状态栏监控套餐的月度用量。

---

[上一篇 · 在 Orca 中使用 Codex](16-在Orca中使用Codex.md)  ·  [下一篇 · 热切换 Codex 账号](18-热切换Codex账号.md)
