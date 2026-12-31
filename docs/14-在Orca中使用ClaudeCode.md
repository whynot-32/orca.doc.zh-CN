# 在 Orca 中使用 Claude Code

[全部文档](../README.md) · 使用智能体 · 14 / 75 · [英文原文](https://orca.dev/docs/agents/claude-code)

> 在 Orca 中运行 Anthropic 的 Claude Code，自动配置 ~/.claude，实时跟踪用量，一键切换账号并浏览子智能体的对话记录。

Claude Code 是 Anthropic 的命令行智能体。Orca 可在[聊天界面](22-聊天界面（原生聊天）.md)或终端标签页中运行它，支持自动发现 `~/.claude`、实时跟踪用量、一键热切换账号和浏览子智能体对话记录。

<a id="setup"></a>

## 设置

1. 安装 Claude Code（执行 `npm i -g @anthropic-ai/claude-code`，或参照 [Anthropic 文档](https://docs.anthropic.com/claude/docs/claude-code)）。
1. 在任意终端运行 `claude`，登录一次即可。
1. 如果还看不到 Claude Code，请打开 **Settings → Agents** 并点击 **Refresh**。Orca 会自动识别 `~/.claude`。如果 `claude` 不在 `PATH` 中，请展开 **Claude Code** 所在行，在 **Command** 中填入完整路径。

<a id="launching"></a>

## 启动

在任意工作树的工作区启动器中选择 **Claude Code**，或打开终端标签栏的 **New tab** 菜单，选择或搜索 **Claude Code**。Orca 会在工作树目录内启动它，并接入状态钩子，让侧边栏实时显示工作中、等待回应和已完成等状态。在 **Settings → Agents** 的 Claude Code 行中选择 **Chat** 或 **CLI**，可以决定新会话是在聊天界面还是终端中打开。

<a id="usage--rate-limits"></a>

## 用量与速率限制

Orca 使用现有 Claude Code 登录信息从 Anthropic 获取你的 Claude 用量，在状态栏显示当前用量和离速率限制还有多远。参见[用量与速率限制跟踪](26-用量与速率限制跟踪.md)。

<a id="account-hot-swap"></a>

## 账号热切换

Orca 支持添加多个 Claude 账号并一键切换，操作流程与 Codex 一致。即使 Claude 会话仍在运行，也能切换账号。切换期间 Orca 会阻止重复操作，以免同时发起多次身份验证刷新。每个添加的账号都有独立的 MCP 登录信息。通过 [Orca 的 MCP 服务器设置](23-MCP服务器.md)添加的服务器是例外，只需登录一次，所有账号就能共用。参见[热切换 Codex 账号](18-热切换Codex账号.md)，Claude 的操作步骤与之一致。

<a id="subagents-and-teams"></a>

## 子智能体与团队

在工作树的智能体列表和[智能体仪表板](10-智能体与会话.md#agent-dashboard)中，后台子智能体和 Agent Teams 中的队友可以作为可展开的子行出现在主智能体下方。选中某个子项，可在主终端中查看其对话记录。再选父项即可返回。眼睛图标表示当前显示的记录。Claude 状态钩子可用时默认开启这项导航功能。若想始终查看主智能体终端，请在 **Settings → Agents → Claude CLI subagent shortcuts** 中关闭它。更改后请新建 Claude 会话。

<a id="hooks--memory"></a>

## 钩子与记忆

Claude Code 支持为每个仓库设置钩子和记忆文件。可在 Orca 的[智能体钩子与记忆](27-智能体钩子与记忆.md)中查看。

<a id="next-steps"></a>

## 下一步

- [聊天界面](22-聊天界面（原生聊天）.md)，了解如何在 Claude Code 中使用结构化聊天、`/plan`、内嵌可视化内容和排队发送的后续消息。
- [用量与速率限制跟踪](26-用量与速率限制跟踪.md)，监控 5 小时和每周限额，控制轮询。
- [MCP 服务器](23-MCP服务器.md)，只需添加一次 MCP 服务器，就能让各 Claude 账号共享其登录状态。

---

[上一篇 · 支持的智能体](13-支持的智能体.md)  ·  [下一篇 · 如何在 Orca 中使用 GLM-5.4](15-如何在Orca中使用GLM-5.2.md)
