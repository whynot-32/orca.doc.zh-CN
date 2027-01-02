# 热切换 Codex 账号

[全部文档](../README.md) · 使用智能体 · 18 / 75 · [英文原文](https://orca.dev/docs/agents/codex-hot-swap)

> 添加多个 OpenAI Codex 或 Claude Code 账号，一键切换当前登录身份，无需重新认证或编辑配置文件。

为了充分利用令牌额度，许多人同时使用多个 Codex 账号。在 Orca 中，每个账号只需添加一次，之后一键即可热切换当前账号，无需重新登录或编辑配置。Claude Code 账号也适用同一流程。

<a id="add-accounts"></a>

## 添加账号

1. 打开 [Settings → AI Provider Accounts → Codex](71-设置参考.md#ai-provider-accounts)。
1. 点击 **Add Codex account**，在浏览器中完成 Codex 登录。
1. 为每个账号重复上述步骤。Orca 添加的每个账号都保留独立的登录上下文，因此添加新账号不会让其他账号退出登录。

添加账号是可选操作。如果没有添加账号，Orca 会使用你平时登录的 Codex 账号（**Codex CLI login**）。

<a id="swap-accounts"></a>

## 切换账号

点击状态栏的 Codex 按钮打开账号切换器，或在设置中选择账号。此后新启动的 Codex 会话都使用该账号。已打开的 Codex 聊天会在下一条消息前切换过去（正在生成的回复会先完成）。手动切换时，已在运行的终端会话会继续使用原账号，直到重启。

如果希望在确认一个账号达到用量上限时让 Orca 代为切换，请在 **Settings → AI Provider Accounts** 下启用 **Switch accounts automatically**。如果已为某个服务商保存了至少两个主机账号，还可以点击该服务商的设置按钮，单独关闭它的自动切换功能。WSL 账号不参与自动切换。本轮结束后，Orca 可以使用下一个已保存的账号重启符合条件的 Codex 终端和执行者。切换期间，当前聊天会显示账号切换情况。

<a id="running-accounts-side-by-side"></a>

## 同时使用多个账号

每个添加的账号都有独立的主目录，因此两个 Codex 终端会话可以同时使用不同账号运行。先启动一个会话，切换账号，再启动下一个即可。每个终端会话都会保留启动时的账号，聊天则始终跟随当前选中的账号。用量仍分别计入各自账号的套餐，Orca 不会合并账号之间的配额。

<a id="system-default"></a>

<a id="codex-cli-login"></a>

## Codex CLI 登录账号

**Codex CLI login** 这一行代表当前主机 `~/.codex` 下登录的 Codex 账号。在 Orca 中添加的托管账号都在各自独立的主目录中运行，不会改写该登录信息。若希望启动时与 Orca 外部终端中的 `codex` 保持一致，请选择 Codex CLI login。在这一行选择 **Add to Orca**，即可单独登录该账号并交由 Orca 管理，CLI 的登录状态保持不变。如果 CLI 尚未登录，请选择 **Sign in**。如果主机上的登录已过期，请选择 **Sign in again**。

<a id="mcp-sign-ins"></a>

## MCP 登录

新增的账号会从 `~/.codex/config.toml` 获得 MCP 服务器配置。如果 Codex 将登录信息存放在文件里（各账号主目录中的 `.credentials.json`），这些信息不会一同继承。设置 `mcp_oauth_credentials_store = "file"` 时，或在没有可用密钥环的主机上（如大多数无图形界面的 Linux 服务器），就属于这种情况。在新建或重新创建的账号中，这些服务器初始处于未登录状态，会话无法使用其工具。可通过以下任一方式解决。

- **使用 Orca 的 MCP 服务器**。在 [Settings → MCP servers](23-MCP服务器.md) 中添加服务器（如果你的 Orca 有 Skills 页面，请前往 **Settings → Skills & MCP**），或为已有服务器选择 **Move to Orca**。由 Orca 登录一次，所有账号都能使用。
- **按账号登录**。选择账号，打开新的 Orca 终端，为每个服务器各运行一次 `codex mcp login <server>`。
- **使用 Codex 的密钥环存储**。在 macOS 或提供 Secret Service 服务（如 GNOME Keyring）的 Linux 上，在 `~/.codex/config.toml` 中设置 `mcp_oauth_credentials_store = "keyring"`，即可让各账号共享登录信息。如果不同账号中的会话同时续期同一登录凭据，其中一个会话可能会失去对该服务器的访问权限，直到你启动新会话。在 Windows 上，即使使用密钥环，Codex 也会为每个账号单独保存登录信息。

不要在账号间复制 `.credentials.json`。有些服务器每次使用刷新令牌后都会换发新令牌，副本很快就会失效。

<a id="when-config-edits-seem-ignored"></a>

## 修改配置似乎没有效果时

对于托管的 Codex 账号，Orca 会将实际的 `~/.codex/config.toml` 中的设置镜像同步到当前运行时主目录。如果源文件缺失、内容为空（如云同步仍在下载）或不可读，Accounts 页面会显示警告。Codex 会继续使用**上次成功同步**的设置，直到源文件恢复正常。请修复横幅中所示路径下的文件，再重新启动或重新选择账号。Orca 镜像同步的全部内容参见 [Codex 主目录中会被镜像同步的文件](16-在Orca中使用Codex.md#mirrored-codex-home-files)。

<a id="rules--gotchas"></a>

## 规则与注意事项

- 切换不会重新进行身份验证。Orca 在选中账号的主目录中启动新会话。
- 手动更改账号后，现有 Codex 终端进程会保留当前账号直至重启。聊天在发送下一条消息时切换。因达到限额而自动切换时，Orca 可代为重启符合条件的终端和执行者。
- 状态栏中的用量读数跟随当前账号。
- 重新启动按钮会保留重启时的活跃账号。
- 账号归属于运行智能体的机器。若使用[远程 Orca 服务器](53-远程Orca服务器.md)，请在该服务器上添加账号。

<a id="other-providers"></a>

## 其他服务商

- **Claude Code** 账号也可以用相同方式在 **Settings → AI Provider Accounts → Claude**（`~/.claude`）下添加。切换后，下一次启动 Claude 会话时生效。每个新增账号也都保留独立的 MCP 登录信息，通过 [Orca 的 MCP 服务器设置](23-MCP服务器.md)添加的服务器除外。
- **Antigravity** 使用不同机制。它切换的是一份共享的 `agy` 登录信息，无法让隔离的账号并行运行。参见 [Antigravity 账号](20-Antigravity账号.md)。

---

[上一篇 · 在 Orca 中使用 Cursor CLI](17-在Orca中使用CursorCLI.md)  ·  [下一篇 · 设置 Antigravity CLI](19-设置AntigravityCLI.md)
