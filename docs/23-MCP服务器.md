# MCP 服务器

[全部文档](../README.md) · 使用智能体 · 23 / 75 · [英文原文](https://orca.dev/docs/agents/mcp-servers)

> 在 Orca 中添加一次 MCP 服务器并登录一次，这台计算机或服务器上的所有智能体都能使用它。

MCP（模型上下文协议）服务器为智能体提供额外工具，例如问题跟踪系统、数据库和最新的程序库文档。在 Orca 的 **Settings → MCP servers** 中添加一次服务器（如果你的 Orca 有 Skills 页面，请前往 **Settings → Skills & MCP**），该主机上的新智能体会话就能使用它，无须为每个智能体重复配置。

> 更改对新会话生效。聊天从下一轮开始应用更改。已运行的终端智能体会沿用启动时的服务器列表。Orca 会提示你原地重启空闲终端，让忙碌的终端继续运行到任务结束。

<a id="one-list-per-host"></a>

## 每台主机有独立的列表

每台运行智能体的电脑或[远程 Orca 服务器](53-远程Orca服务器.md)都维护自己的列表。用页面顶部的主机选择器切换主机。如果某台主机尚未配置服务器，可以通过 **Copy from** 从本机复制配置。Orca 会在目标主机上添加相同的地址和命令。已保存的值和登录状态不会复制，请在目标主机上重新登录。

如需机器可读的清单，可在主机上运行 `orca mcp list --json`，或使用 `--environment <name>` 指定已配对的主机。每个条目包含服务器名称、ID、传输方式、来源插件的键（若适用）、排除的智能体和明确分配的工作区数量。此命令读取 Orca 的主机配置。应用也可以维护自己的 MCP 设置。

<a id="add-a-server"></a>

## 添加服务器

**Add a server** 会打开常用服务器目录，其中有 GitHub、Linear、Sentry、Vercel、Notion 等。选择 **Add** 即可添加。如果服务器需要登录，浏览器会立即打开。

对于目录中没有的服务器，使用 **Custom server**。可以粘贴以下任一内容。

- 服务器 URL，如 `https://mcp.example.com/mcp`。
- 启动服务器的命令，如 `npx -y @modelcontextprotocol/server-postgres`。
- 其他工具配置中的 `mcpServers` 区块。
- `claude mcp add …` 或 `codex mcp add …` 命令行。

如果粘贴的内容包含多台服务器，Orca 会逐一列出。取消勾选不需要的服务器，再选择 **Add**。通过 **Edit details** 可以手动设置请求头、参数和环境变量。你在此处输入的值会保密，由 Orca 存储，绝不会写入智能体的设置文件。

<a id="sign-in-once"></a>

## 只需登录一次

对于需要登录的服务器，由 Orca 自行完成登录，所有智能体共用这一登录状态。登录前，服务器所在行会显示 **Needs sign-in**。在服务器页面上，**Signed in** 旁的 **⋯** 菜单提供 **Sign in again** 和 **Sign out**。

<a id="choose-agents-and-workspaces"></a>

## 选择智能体和工作区

单击服务器打开其页面。

- **Agents** 为每个已安装的智能体提供一个开关。默认所有智能体都能使用新服务器。
- **Workspaces** 列出该主机上的仓库和文件夹，供你勾选，另有 **Workspaces added later**（以后添加的工作区）。取消勾选一个工作区后，范围变为“All but …”（除指定项外的全部）。取消勾选 **Workspaces added later** 后，范围变为“Only …”（仅选中项）。
- **Launch**（命令启动的服务器）和 **Connection**（Orca 无须登录的 URL 服务器）允许你直接重命名服务器或修改详情。完成后选择 **Save changes** 保存，或选择 **Cancel** 放弃。
- **Advanced → Share one process across agents** 适用于命令启动的服务器。Orca 仅运行一个实例，所有智能体都连接到它。此方式占用的内存更少，但服务器不会在工作区文件夹内运行。

Grok、Cursor、Droid 和 Antigravity 终端（`agy`）仅读取自己的 MCP 文件。Antigravity 聊天启动时会获取你的服务器列表。首次为这些智能体之一开启服务器时，Orca 会先征得同意，再在对应文件中维护你的服务器配置。文件中你自己添加的条目会原样保留。

<a id="servers-already-in-your-agents"></a>

## 智能体中已有的服务器

**In your agents** 汇总了你在各智能体自身设置中配置的服务器，例如 Claude Code 的 `~/.claude.json` 或 Codex 的 `config.toml`。**Move to Orca** 将服务器加入 Orca 的列表，并从相应智能体的设置中移除，同时为每个修改过的文件保留备份。**⋯** 菜单中的 **Copy to Orca** 会保留智能体中的原配置。你也可以从菜单中打开各个设置文件。

<a id="in-a-repository-and-for-bots"></a>

## 仓库和机器人的配置

**Project Settings → MCP servers** 会列出主机上的服务器，并为每台服务器提供针对该仓库或文件夹项目的开关。该开关与服务器页面 Workspaces 列表中的勾选项同步。**From this repo’s files** 以只读方式列出仓库自身的 `.mcp.json`（或 `.cursor/mcp.json`）中定义的服务器，并提供打开文件的按钮。

在机器人的 **Tools** 中开启 **Your MCP servers** 后，机器人即可使用主机上的服务器，范围遵循 **Workspaces added later** 设置。此选项默认关闭。关闭时会立即撤销机器人对主机服务器的访问权限，机器人独有的工具保持不变。参见[机器人连接器](47-机器人的连接器.md)。

<a id="problems"></a>

## 问题排查

服务器无法工作时，对应行会显示原因，例如 **Needs sign-in**（需要登录）、**Command not found on &lt;host&gt;**（在指定主机上找不到命令）、**Can’t reach &lt;host&gt;**（无法连接到指定主机）或启动错误。可以在详情页或通过 **Refresh** 重新检查。某个智能体也可能被整体禁用，例如受到组织的 Claude 设置限制，服务器页面上相应的智能体行会说明情况。

<a id="related"></a>

## 相关文档

- [聊天界面](22-聊天界面（原生聊天）.md)介绍如何在结构化聊天中使用 `/mcp`，同时查看 Orca 和智能体自带的服务器，并管理可用的登录和连接。
- [设置](71-设置参考.md)

---

[上一篇 · 聊天界面（原生聊天）](22-聊天界面（原生聊天）.md)  ·  [下一篇 · 智能体会话历史](24-智能体会话历史.md)
