# 设置 Antigravity CLI

[全部文档](../README.md) · 使用智能体 · 19 / 75 · [英文原文](https://orca.dev/docs/agents/antigravity)

> 安装、查找并启动 Google 的 agy CLI，涵盖自定义安装路径、WSL 和远程主机。

Orca 可启动 Google 的 **Antigravity CLI**，对应命令为 `agy`。仅安装 Antigravity 桌面应用不会在电脑上安装该命令。另一个命令 `gemini` 在 Orca 中对应不同的智能体。要保存并切换多个 `agy` 登录账号，请参见 [Antigravity 账号](20-Antigravity账号.md)。

<a id="check-the-cli-first"></a>

## 先检查 CLI

Orca 不会自动为你安装 `agy`。请使用 [Google 的安装程序](https://antigravity.google/docs/getting-started?tab=cli)安装，再打开一个新终端让更新后的 `PATH` 生效。

在 macOS 或 Linux 上（安装到 `~/.local/bin/agy`）运行以下命令。

```sh
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

在 Windows 上的 PowerShell 中（安装到 `%LOCALAPPDATA%\agy\bin`）运行以下命令。

```powershell
irm https://antigravity.google/cli/install.ps1 | iex
```

如果主机上没有 `agy`，Antigravity 聊天会提供 **Install** 选项，在该主机的终端中运行相同命令，随后可点击 **Check again** 再次检查。

<a id="keep-it-up-to-date"></a>

## 保持最新版本

对于由 Orca 启动的聊天和终端，Orca 会关闭 `agy` 的后台更新器，避免 `agy` 在聊天过程中替换自身。当 `agy` 推出新版本，或当前版本低于聊天所需版本时，Orca 会在聊天界面、**Settings → Agents** 和 **Settings → AI Provider Accounts → Antigravity** 中提供 **Update** 选项，执行 `agy update`。你也可自行运行 `agy update`。

在 Windows（PowerShell）上运行以下命令。

```powershell
Get-Command agy -All | Select-Object CommandType, Source, Definition
agy --version
```

在 macOS、Linux 或 WSL 发行版中运行以下命令。

```sh
command -v agy
agy --version
```

Orca 无法将 PowerShell 别名或函数当作可执行文件启动。请使用 CLI 实际可执行文件的路径。

在项目目录中运行 `agy`，完成 Google 登录，然后发送一条简短的提示。仅仅能找到可执行文件或使用 `agy models` 列出模型，还不足以证明该账号可以生成回复。

<a id="find-it-in-orca"></a>

## 在 Orca 中找到它

打开 **Settings → Agents**，点击 **Refresh**。此操作只会重新搜索已安装的智能体，不会安装 CLI 或为你登录。

如果 `agy` 安装在 Orca 搜索范围以外的位置，请展开 **Antigravity** 所在行，在 **Command** 中输入可执行文件的完整路径。

```text
/opt/agent-tools/agy
```

在 Windows 上，不含空格的路径无需加引号（如 `C:\Tools\agy.exe`），含空格的路径要用引号括起来。PowerShell 是 Orca 在 Windows 上的默认终端 shell，还需要在带引号的路径前加上调用运算符 `&`，命令提示符则不需要。

```text
& "C:\Agent Tools\agy.exe"
```

启动标志请勿写在 **Command** 中。按 Enter 或离开该字段时会自动保存，点击 **Reset** 可恢复为 `agy`。只要主机上该路径存在对应的可执行文件，Orca 就会把 Antigravity 列为已安装。它会出现在 New Tab 菜单和新工作区的智能体选择器中，还可以设为默认智能体。如果 Orca 找不到该路径，Antigravity 仍会列为未安装。

<a id="wsl-and-remote-hosts"></a>

## WSL 与远程主机

请在实际运行工作区的环境中安装并登录 `agy`，即对应的 WSL 发行版、[SSH 主机](52-SSH工作树.md)或[远程 Orca 服务器](53-远程Orca服务器.md)。即使笔记本电脑上的 CLI 可以正常工作，这些环境也需要单独安装。

在 Windows 上，Windows 与 WSL 工作区共用 **Command** 的值。Windows 路径无法指向 Linux 可执行文件，WSL 工作区无法据此找到 `agy`。即使 WSL 工作区能在自身 `PATH` 中找到 `agy`，启动时仍会使用 Windows 路径。如需在两种环境中都使用 Antigravity，请将 Windows 的安装目录添加到 `PATH`，保留 **Command** 的默认设置。对于 SSH 主机或远程 Orca 服务器，请先在设置的主机菜单中选择该主机，再编辑 **Command**，该值将在选中的主机上保存和校验。

<a id="api-key-authentication-in-wsl"></a>

## 在 WSL 中使用 API 密钥进行身份验证

`agy` 通常通过 Google 登录进行身份验证，无需 API 密钥。如果你明确想使用 Gemini API 密钥，则运行 `agy` 的机器上需要以下两项配置。

1. 设置环境变量 `GEMINI_API_KEY`。
1. 在 `~/.gemini/antigravity-cli/settings.json` 中选择 API 密钥提供方。把下面的内容合并进已有的 JSON，保留其他设置。

   ```json
   {
     "modelProvider": "gemini"
   }
   ```

   如果没有该设置，即便存在密钥，`agy` 也可能仍要求通过 Google 登录。

在 WSL 中，这两项都应为**发行版内的 Linux 用户**配置。Windows 环境变量不会自动成为 Linux 环境变量，修改 Windows 变量也不会更新正在运行的 Orca 实例或终端。

最简单的方法是在发行版的 shell 启动文件（如 `~/.bashrc`）中导出密钥，再在该工作区打开新的 Orca 终端。若要转发保存在 Windows 环境变量中的密钥，请在 PowerShell 中运行以下命令。若使用系统变量，请把 `'User'` 换成 `'Machine'`。此操作会保留 `WSLENV` 中的其他条目。

```powershell
$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY', 'User')
$entries = @($env:WSLENV -split ':' | Where-Object { $_ -and ($_ -split '/')[0] -ne 'GEMINI_API_KEY' })
$env:WSLENV = ($entries + 'GEMINI_API_KEY/u') -join ':'
```

上述赋值只影响当前 PowerShell 进程及其启动的程序。因此请退出 Orca，再从这个 PowerShell 窗口启动 Orca，以便把密钥传给 WSL。切勿在 **Command** 或 **Arguments** 字段中填写密钥。

在发行版中检查密钥是否已传入，检查时不要输出密钥内容，然后请求一条简短回复。

```sh
if [ -n "${GEMINI_API_KEY:-}" ]; then echo 'API key present'; else echo 'API key missing'; fi
agy --print 'Reply exactly AGY_AUTH_OK. Do not use tools.' --output-format json --print-timeout 30s
```

密钥存在仅能证明转发成功。成功收到回复才能证明 `agy` 可以完成身份验证并生成内容。

<a id="troubleshooting"></a>

## 故障排查

| 现象 | 下一步检查 |
| ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Antigravity 桌面应用可打开，Orca 却未列出该智能体 | 确认 `agy --version` 能正常运行。Orca 需要 CLI 可执行文件。 |
| `agy` 在新终端中正常工作，Orca 却未列出它 | 在 **Settings → Agents** 中点击 **Refresh**，或在 **Command** 中填入可执行文件的完整路径。 |
| 找不到含空格的自定义路径 | 为路径加引号（PowerShell 中还要在前面加 `&`），确保指向可执行文件而非 shell 别名。不要在 **Command** 中填写启动标志。 |
| Windows 工作区中可用，WSL 中却找不到 | 在发行版内安装 `agy`，并参阅上文关于在 **Command** 中设置 Windows 路径的说明。 |
| 请求返回 401 或 `UNAUTHENTICATED` | 在同一主机的 Orca 外部运行 `agy`，完成 Google 登录，或按上述步骤配置 API 密钥身份验证。 |
| 模型名称被拒绝 | 在主机上执行 `agy models`，从结果中选一个模型。 |

报告设置问题时，请提供 Orca 版本、运行工作区的主机、`agy --version` 的输出及错误文本。请先移除账号标识符、密钥和私有路径。

---

[上一篇 · 热切换 Codex 账号](18-热切换Codex账号.md)  ·  [下一篇 · Antigravity 账号](20-Antigravity账号.md)
