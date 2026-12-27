# Antigravity 账号

[全部文档](../README.md) · 使用智能体 · 20 / 75 · [英文原文](https://orca.dev/docs/agents/antigravity-accounts)

> 在 Orca 中保存多个 Antigravity CLI（agy）账号，从设置切换当前机器的登录身份，按账号跟踪用量。

Orca 可以记住多个 Antigravity CLI（`agy`）账号并在其间切换。与 [Codex](18-热切换Codex账号.md) 不同，Antigravity **切换的是一份共享的登录信息**，无法让相互隔离的账号并行运行。

<a id="save-accounts"></a>

## 保存账号

1. 在运行智能体的机器上打开终端，运行 `agy`，完成浏览器登录。
1. 打开 **Settings → AI Provider Accounts → Antigravity**，点击 **Save current account**。
1. 要添加其他账号，请在 `agy` 中运行 `/logout`，登录下一个账号，点击 **Refresh accounts**，然后再次点击 **Save current account**。
1. 为每个账号重复上述操作。

<a id="switch-accounts"></a>

## 切换账号

点击已保存账号上的 **Select**。Orca 会将该登录信息写入本机上 `agy` 自身的凭据存储区，并检查 `agy` 当前返回的账号是否一致。新建的 `agy` 会话将使用选中的账号。正在运行的会话可能继续沿用先前的账号，直至重启。

<a id="concurrency-limits"></a>

## 并发限制

- `agy` 在每台机器上只保留一份登录信息，因此在同一台机器上新开的所有 Antigravity 终端都会使用当前选中的账号。运行中的会话可能继续沿用先前的账号，但不能将两个新会话同时固定到两个不同账号。
- 即使保存多个账号，也无法同时获得相互隔离的身份。Orca 也不会合并各账号的配额。
- [Antigravity 用量表](26-用量与速率限制跟踪.md)显示当前登录 `agy` 的账号用量。要查看其他账号的配额，请先选择相应账号，再刷新用量。

<a id="antigravity-chats"></a>

## Antigravity 聊天

使用 Google 账号登录时，[聊天界面](22-聊天界面（原生聊天）.md)中的 Antigravity 与 CLI 共用同一个 `agy` 账号。切换到已保存的账号后，新建的聊天也会使用该账号。如果聊天配置了 Gemini API 密钥或 Google Agent Platform，则会使用相应的认证方式。

<a id="where-accounts-live"></a>

## 账号存放位置

- 账号归属于运行 `agy` 的机器。使用[远程 Orca 服务器](53-远程Orca服务器.md)时，请在该服务器上保存并选择账号。
- 在 Windows 上，Orca 可以管理 Windows 中的 `agy` 登录信息，也可以管理被选为账号位置的 WSL 发行版中的 `agy` 登录信息。每个发行版分别保存自己的账号。管理账号前请启动对应发行版，Orca 不会代为启动。
- 在 Linux 桌面上，`agy` 将登录信息保存在系统密钥环（Secret Service）中。要切换账号，Orca 需要 `secret-tool`（来自 `libsecret-tools` 或你的发行版中功能相同的包），且密钥环必须已解锁。在无法访问密钥环或密钥环没有默认集合的主机（如无图形界面的服务器）、容器和 SSH 会话中，Orca 会和 `agy` 一样，改用 `agy` 的凭据文件。如果 `agy` 因密钥环被锁而超时，此后一小时内它只会使用凭据文件。Orca 在此期间也会读取该文件，但要等待 `agy` 恢复使用密钥环后才会切换账号。如需让两者始终使用凭据文件（例如服务器的密钥环一直处于锁定状态），请为 Orca 和运行 `agy` 的 shell 都设置 `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`。

---

[上一篇 · 设置 Antigravity CLI](19-设置AntigravityCLI.md)  ·  [下一篇 · 设置 Hermes Agent](21-设置HermesAgent.md)
