# 设置 Hermes Agent

[全部文档](../README.md) · 使用智能体 · 21 / 75 · [英文原文](https://orca.dev/docs/agents/hermes)

> 安装并登录 Hermes Agent，在 Orca 聊天视图中使用它，了解权限模式、网关和已知限制。

Orca 可在终端或[聊天视图](22-聊天界面（原生聊天）.md)中运行 [Hermes Agent](https://hermes-agent.nousresearch.com/docs/)。聊天界面通过 Hermes 的智能体客户端协议（ACP）服务器 `hermes acp` 与 Hermes 通信，需要 Hermes 0.23.0 或更高版本。

<a id="install-and-sign-in"></a>

## 安装与登录

在运行工作区的机器上安装 Hermes。

```sh
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

安装程序将 `hermes` 命令放在 `~/.local/bin` 中（Windows 上放在 `%LOCALAPPDATA%\hermes` 的 `bin` 文件夹中）。即使该文件夹不在 `PATH` 中，Orca 也会到那里查找。

然后选择模型服务商并登录。

```sh
hermes model
```

如果 Hermes 尚未配置服务商就启动了聊天，会出现 **Sign in** 卡片，点击后执行同一条命令。若想在不启动聊天的情况下检查安装，请运行 `hermes acp --version` 和 `hermes acp --check`。

<a id="use-it-in-chat"></a>

## 在聊天界面使用

打开 **Settings → Agents**，在 **Hermes** 行选择 **Chat**，让新的 Hermes 标签页默认以聊天形式打开。也可以在 New Tab 菜单中选择 **Hermes → Launch chat**。

模型和推理强度选择器会列出 Hermes 针对当前服务商报告的选项。对于自定义的 OpenAI 兼容端点，只显示其配置的模型。

权限模式与 Hermes 自身审批设置的对应关系如下。

| Orca 模式 | Hermes 的行为 |
| ---------------- | -------------------------------------------------------------------------------------------------------- |
| Ask for approval（请求批准） | 每次编辑文件前都询问，执行审批规则标记的命令前也会询问。 |
| Accept edits（接受编辑） | 允许编辑工作区和临时文件夹内的文件。对敏感路径和被标记的命令仍会询问。 |
| Full access（完全访问） | 允许编辑文件。Hermes 仍然发出的所有请求均由 Orca 批准。 |

哪些命令需要审批由 Hermes 配置文件中的设置决定（`config.yaml` 中的 `approvals.mode`），不能按聊天单独设置。Orca 启动 Hermes 时从不传入 `--yolo`，因此将聊天切回 **Ask for approval** 后会恢复询问。

**/compact** 会执行 Hermes 的 `/compress`，**/clear** 则开始新对话。Hermes 的其他斜杠命令会显示在输入面板的命令菜单中，只有 `/reset` 除外，因为它会清空聊天记录所对应的底层对话。

<a id="the-hermes-gateway"></a>

## Hermes 网关

Hermes 为每个配置档运行一个独立的网关进程，在其中处理对话和工具调用。第一次运行 `hermes acp` 时会启动网关。最后一个客户端断开后，网关还会继续运行约十分钟。这会带来以下影响。

- 网关停止后，首次启动聊天可能需要一分钟。
- 工具会沿用启动网关的进程环境。因此，在 Hermes 行的 **Environment** 中添加的变量，要等网关重启后才能传给工具。可用 `hermes gateway stop` 停止网关。
- 关闭聊天或点击 Stop 会取消网关中对应的本轮操作。
- 同一配置档下的所有聊天共用一个网关。为此，Orca 的 Hermes 插件会在工具启动时，将所属聊天在 Orca 中的身份传给该工具。这样，Hermes 工具里的 `orca` 命令就会以调用它的聊天或机器人身份执行，编排、`orca bot`、`orca slack` 和机器人的 Google 权限都与其他聊天中的行为一致。此功能需要 Hermes 0.23.1 或更高版本，同时要在 Orca 中为 Hermes 启用智能体状态钩子。钩子会装入 Hermes 主目录及其使用的配置档（`hermes profile use`）。切换配置档后，请重启 Orca 或先关闭再开启钩子，以便为新配置档安装钩子。下次启动聊天时，Orca 会在运行中的网关内直接重新加载插件。若加载失败，请运行 `hermes gateway stop`。
- 内嵌可视化内容（`::orca-visual{file=...}`）也通过 Orca 的 Hermes 插件传递。每个聊天都有独立的临时文件夹（`ORCA_CHAT_SCRATCH_DIR`）和内嵌可视化提示词段落，无需向工作区写入 `.hermes.md`。请使用支持插件提示词段落的 Hermes 0.23.1 或更高版本，在 Orca 中为 Hermes 启用智能体状态钩子，并开启 **Settings → Chat & voice → Inline visuals**。

<a id="remote-hosts"></a>

## 远程主机

请在运行工作区的机器上安装并登录 Hermes，例如运行着 Orca 托管服务器的 [SSH 主机](52-SSH工作树.md)或[远程 Orca 服务器](53-远程Orca服务器.md)。如果通过 SSH 直连工作区，且主机上没有运行 Orca 托管服务器，就无法使用 Hermes 聊天。

<a id="known-limits"></a>

## 已知限制

- Hermes 未通过 ACP 提供提问工具，因而无法在聊天界面提出选择题。
- `delegate_task` 子智能体在后台运行，稍后会在其他轮次中汇报结果。聊天界面仅显示调用，不显示子智能体卡片。
- Session History 尚未列出 Hermes 0.23 的会话，因此无法从中重新打开已关闭的 Hermes 聊天。

---

[上一篇 · Antigravity 账号](20-Antigravity账号.md)  ·  [下一篇 · 聊天界面（原生聊天）](22-聊天界面（原生聊天）.md)
