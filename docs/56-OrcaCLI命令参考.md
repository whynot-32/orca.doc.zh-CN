# Orca CLI 命令参考

[全部文档](../README.md) · 命令行与自动化 · 56 / 75 · [英文原文](https://orca.dev/docs/cli/reference)

> 查阅 Orca CLI 的选择器、主机、工作树、终端、智能体、浏览器自动化、Linear、成果文件及自动化命令。

`orca` 命令行工具与正在运行的 Orca 运行时通信。当 Shell 脚本或智能体需要查看工作树、启动终端、打开文件、自动操作内置浏览器，或将进度报告给 Orca 时，就可以使用它。

<a id="verify-the-runtime"></a>

## 验证运行时

在 [Settings → General → Command line](71-设置参考.md) 中注册命令行工具，然后检查它能否连接 Orca。

> **Linux 上的命令是 orca-ide。** 大多数 GNOME 桌面自带的屏幕阅读器 GNOME Orca 已占用 `/usr/bin/orca`，
>   因此 Linux 版 Orca 的命令行工具安装为 `orca-ide`。请勿使用 `command -v orca` 检查安装结果。
>   在 GNOME 桌面上，这条命令会成功，但指向的是屏幕阅读器。
>   本页统一写作 `orca`，在 Linux 上请替换为 `orca-ide`。参见[安装 → Linux](02-安装.md#linux)。

在 macOS 和 Windows 上执行以下命令。

```bash
command -v orca
orca status --json
```

在 Linux 上执行以下命令。

```bash
command -v orca-ide
orca-ide status --json
```

如果 Orca 尚未运行，请执行以下命令。

```bash
orca open --json
orca status --json
```

`orca open` 启动 Orca 时会保留当前应用的键盘焦点。已有 Orca 窗口打开时，它不会执行任何操作。

如需让其他工具解析结果，请使用 `--json`。在终端中快速检查时可直接阅读默认输出。

<a id="selectors"></a>

## 选择器

大多数命令都支持选择器，无需输入冗长的 ID。

```bash
orca repo show --repo id:<repoId> --json
orca worktree show --worktree active --json
orca worktree show --worktree path:/abs/path/to/worktree --json
orca worktree show --worktree branch:feature-name --json
orca worktree show --worktree issue:123 --json
```

`active` 和 `current` 会根据 Shell 当前目录或终端上下文确定所在的 Orca 托管工作树。脚本如果可能在目标工作树外运行，请明确指定选择器。连接远程运行时时，建议使用 `id:<repoId>::<absolute-worktree-path>` 或 `path:<absolute-server-path>` 等完整的服务端选择器，因为本地 Shell 的当前目录在运行时主机上可能不存在。

<a id="choose-a-host"></a>

## 选择主机

用以下命令列出当前 Orca 主机可操作的所有计算机及各自的选择器。

```bash
orca host list --json
```

结果包括本机、已注册的 [SSH 目标](52-SSH工作树.md)和已配对的[远程 Orca 服务器](53-远程Orca服务器.md)。用 `--host local` 指定本机、`--host ssh:<target-id>` 指定 SSH 目标、`--environment <server-name>` 指定配对服务器。SSH 目标连接后，对应行会显示检测到的远程平台（`linux`、`darwin` 或 `win32`）。旧版或已断开的目标会显示 `platform unknown`。结果还包含 `connected`，以及已知时的 SSH 生命周期状态 `connectionStatus`。如果为计算机名称用错了选择器，Orca 会指出匹配的计算机和应使用的选项。

默认情况下，`orca host list` 只读取已保存的配对记录，不会连接这些桌面。每台配对服务器都会显示上次报告的平台，例如 Windows 显示为 `win32`。如果平台未知，请运行 `orca host name --environment <server-name>` 刷新。

运行 `orca host list --include-wsl` 可列出已配对 Windows 服务器上的 WSL 主机。它们以 `wsl` 类型显示，名称格式为 `<distro> on <server>`。使用对应行给出的选择器 `--environment relayed-wsl:<server-id>:<host-id>` 即可指定主机。与桌面应用一样，调用会先到服务器，再转发至 WSL 主机。`orca host list --include-wsl` 仅读取各服务器的主机列表，不会启动已停止的发行版。每行的 `state` 可能是 `ready`、`idle`、`stopped`、`needs-update` 或 `unavailable`。状态为 `idle` 的主机因闲置而停止，指定该主机的命令会唤醒它。`orca status --environment relayed-wsl:…` 仅读取状态，将空闲主机报告为空闲或已停止，并让它继续休眠。如果在 Shell 中设置 `ORCA_ENVIRONMENT=relayed-wsl:…`，其中每条 `orca` 命令都会指定该主机，因而都会唤醒空闲主机。建议仅给需要访问它的命令传入 `--environment`。只有运行 WSL 主机的计算机能启动该主机，因此调用已停止的主机会失败，并提示在哪台计算机上启动。`relayedWslUnknown` 列出因无法连接而未能读取 WSL 主机列表的服务器。需要打开桌面窗口的命令（例如 `orca worktree activate`）不支持经转发连接的 WSL 主机。

`--host` 也接受两类主机在 `name` 列中显示的名称。例如 `--host trader-local` 与 `--host ssh:ssh-1783599077486-fyasux` 指向同一台计算机。只有名称唯一时才能解析。两个 SSH 目标、两台配对服务器或两类主机之间出现重名都会报错，错误信息中会给出各候选项的 ID 写法。SSH 目标用 `--host ssh:<target-id>`，配对服务器用 `--host runtime:<environment-id>`。请用这些写法解决歧义，`--environment <server-name>` 无法区分同名服务器。

用 `orca host list` 输出的 ID 移除已保存的 SSH 目标。

```bash
orca host rm --host ssh:<target-id> --json
```

移除方式与设置界面相同，因此下次启动时从 `~/.ssh/config` 被动导入配置也不会重新添加该别名。此操作涉及删除数据，只接受 `ssh:<target-id>` 格式，不接受单独的名称。它不接受 `--host local`、配对服务器（请使用 `orca environment rm`）或当前 Orca 主机上不存在的 ID。

<a id="runtime-commands"></a>

## 运行时命令

```bash
orca open --json
orca status --json
orca serve --port 6768 --bind 100.64.1.20 --pairing-address 100.64.1.20 --json
orca serve --supervise --json
orca serve service install --port 6768 --dry-run
orca serve service status --json
orca serve service uninstall --json
orca serve restore resume --json
```

`orca serve` 在前台启动运行时服务器，无需打开桌面窗口。适用于[远程 Orca 服务器](53-远程Orca服务器.md)或无图形界面环境，按 `Ctrl-C` 停止。默认接受来自本机、局域网和 Tailscale 地址的客户端。添加 `--allow-public` 后也接受公网地址。
用 `--bind <literal-ip>` 选择监听接口，`--pairing-address` 可更改向客户端公布的地址。

`orca serve --supervise` 供服务管理器使用。服务器停止后会逐次延长等待时间并自动重启，更新替换应用时会等待，连续多次失败后才放弃。`orca serve service install` 会为当前用户写入 LaunchAgent（macOS）或 systemd 用户单元（Linux），使用当前配置运行 `orca serve --supervise --no-pairing`。用 `orca serve service status` 查看运行状态，用 `orca serve service uninstall` 停止并移除服务。`orca serve restore resume` 解除终端自动恢复的暂停状态，并列出旧客户端请求的恢复操作。Windows 暂不支持这些功能。使用服务和进程监管命令的机器必须安装 Orca 应用。参见[远程 Orca 服务器 → 将 `orca serve` 作为服务运行](53-远程Orca服务器.md#orca-serve-as-a-service)。

<a id="repos"></a>

## 仓库

```bash
orca repo list --json
orca repo add --path /abs/path/to/repo --json
orca repo add --path /abs/path/to/folder --kind folder --json
orca repo show --repo id:<repoId> --json
orca repo set-base-ref --repo id:<repoId> --ref origin/main --json
orca repo search-refs --repo id:<repoId> --query main --limit 10 --json
orca repo hide --repo id:<repoId> --json
orca repo unhide --repo id:<repoId> --json
```

批量创建工作树前先设置仓库的基准引用，让新任务默认从正确的位置创建分支。

`repo list --json` 和 `project list --json` 会省略 `repoIcon.src` 中的内嵌图片，`repo show --json` 则会包含这些图片。

`repo hide` 会从侧边栏、项目选择器和工作区切换器中隐藏项目。终端、智能体和自动化任务仍在运行，`repo list` 仍会列出该项目并设置 `hiddenAt` 字段，指定它的命令继续有效。隐藏仅对某台主机上的项目副本生效。如果有多个副本，用 `--host <host>` 选择。配对 Orca 服务器上的设置保存在该服务器上，因此所有连接者都看不到隐藏的项目。用 `repo unhide` 或侧边栏底部的隐藏项目列表可以恢复显示。

`repo add` 默认使用 `--kind git`。用 `--kind folder` 可将普通目录（包括包含多个独立 Git 仓库的 repo 工具根目录）作为文件夹工作区打开，不启用 Git 工作树或源代码管理。使用 `--environment` 时请填写该 Orca 服务器上的绝对路径。

<a id="session-search"></a>

## 搜索会话

在 Shell 中搜索指定 Orca 主机上已编入索引的智能体对话记录。

```bash
orca search "rate limit" --scope conversation --limit 20 --json
orca search "migration" --agent codex --since 2026-08-01T00:00:00Z --sort newest --json
orca search --index-status --json
```

多词查询请加引号，或传入 `--query "<text>"`。`--scope conversation` 和 `--scope all`（默认）都会搜索用户与助手的对话，排除工具输出。`--fresh` 会先刷新索引再搜索。用 `--limit`、`--cursor`、`--agent`、`--path`、`--since`（带时区偏移量的 ISO 8601 时间戳）以及 `--sort relevance|newest` 可筛选、分页或排序。`--index-status` 只报告索引状态，不执行查询。每次只搜索一台主机，默认为本机，可用 `--environment <selector>` 指定配对服务器。

<a id="worktrees"></a>

## 工作树

```bash
orca worktree list --repo id:<repoId> --json
orca worktree ps --json
orca worktree current --json
orca worktree show --worktree active --json
orca worktree create --repo id:<repoId> --name fix-login --json
orca worktree create --name child-task --agent codex --prompt "Investigate the flaky login test" --json
orca worktree set --worktree active --comment "reproduced failure; testing token refresh fix" --json
orca worktree set --worktree active --workspace-status in-review --unread --json
orca worktree rm --worktree "id:<worktreeId>" --json
```

`worktree ps` 用 `idle` 表示智能体仍处于打开状态，正在提示符处等待输入。后缀说明上一轮的结果，例如 `idle (failed)`。如果主智能体失败时子智能体仍在工作，该行会保留当前状态并显示 `(lead failed)`。没有标记也可能表示结果未知。`bot work list` 仅在文本输出中显示这些标记。要在程序中检查某一轮的结果，请用 `agent show --json`。

在 Orca 托管的工作树内执行 `worktree create` 时，如果 Orca 能推断出父子关系，就会把新工作树记录为子工作树。可传入 `--parent-worktree active` 明确指定父工作树，独立任务则传入 `--no-parent`。

传入 `--branch DAT-111-fix-login` 就能自行命名 Git 分支，跳过已配置的分支前缀。`--name` 仍用于设置工作区名称，`--base-branch` 指定起始引用。如果分支已存在且无法复用，或工作区路径已被占用，Orca 会像新建工作区界面一样给两者同时加上数字后缀。因此 `--name task --branch exact` 可能生成分支 `exact-2`，即便 `exact` 尚未占用。

`worktree set --unread` 给侧边栏的工作区加上未读圆点，与智能体完成任务时显示的圆点相同。`--read` 可清除该标记。

如果 Git 在该路径列出了检出目录，或 Orca 无法完成 Git 检查，Orca 会保留工作区，`worktree rm` 以状态码 1 退出。`--json` 仍会报告 `removed: false` 和 `replacementCheckoutAtPath: true`。

对于 Git 工作树，归档钩子（如有）及 Git 检查通过后，`worktree rm` 会停止终端和智能体会话，再检查它们是否已退出。此步骤无需 `--force`。如果未传 `--force`，且 Orca 无法确认所有进程已退出，则会拒绝删除，此时部分进程可能已停止。传入 `--force` 即可跳过退出确认继续执行。对于文件夹工作区，Orca 会尽量停止会话，不检查退出状态。

`worktree rm` 也能在待移除工作区内的终端或智能体会话中执行。Orca 先检查归档钩子和未提交的更改，回复 `removing: true` 和 `stopsCaller: true`，之后才停止该工作区的终端及智能体会话（包括调用方），并移除工作区。检查未通过时，会向调用方返回原因，且不会停止任何进程。回复后才发生的错误（例如不加 `--force` 就无法停止终端、Git 拒绝删除或关联资源清理失败）仅记录在 Orca 日志中，工作区可能保留或仅部分移除。无法先回复的旧版 Orca 会拒绝操作，不移除任何内容。

启动智能体的选项

```bash
orca worktree create --name review-api --agent claude --setup run --json
orca worktree create --name quick-check --agent codex --prompt "Summarize the diff" --setup skip --json
orca worktree create --name hidden-setup --setup inherit --json
```

`--agent` 在首个终端中启动指定智能体。`--prompt` 将初始任务发给该智能体。`--setup run|skip|inherit` 控制仓库的初始化钩子，`inherit` 表示遵循仓库策略。

利用现有工作区元数据关联议题和评审。

```bash
orca worktree create --repo id:<repoId> --name review-task --pr 123 --json
orca worktree create --repo id:<repoId> --name gitlab-task --gitlab-issue 42 --gitlab-mr 77 --json
orca worktree set --worktree active --gitlab-issue '#42' --gitlab-mr '!77' --json
orca worktree set --worktree active --gitlab-issue https://gitlab.example.com/group/project/-/work_items/42 --json
orca worktree set --worktree active --pr null --gitlab-mr null --json
```

`--pr` 指定 GitHub 拉取请求编号。`--gitlab-issue` 接受议题编号或 `#42`，`--gitlab-mr` 接受合并请求编号或 `!77`。编号必须是安全范围内的正整数。GitLab 选项也接受议题或合并请求的 HTTP(S) 链接，支持自托管实例和嵌套群组。URL 的主机及项目必须与工作区保存的 GitLab 来源信息或仓库保存的远端相匹配。缺少这些信息或信息不符时，命令在更新元数据前就会失败。URL 不能用于选择其他项目、改变检出内容或获取评审分支。

省略某个选项会保留对应关联。执行 `set` 时，字面值 `null` 只清除指定关联。`create` 不接受 `null`。各服务使用独立字段，因此设置 GitLab 议题或合并请求不会影响 GitHub 和 Linear 关联。

文件夹型仓库可通过这些命令保存编号关联，但编号本身不含服务主机或项目信息。缺少现有来源信息或已保存的远端时，粘贴的 GitLab URL 会被拒绝，也可能无法获取服务详情或可点击的链接。这些选项使用运行时已支持的字段。较旧的运行时可能忽略新字段，因此向旧主机写入后请用 `worktree show --json` 检查。

<a id="workspace-cleanup"></a>

### 清理工作区

下列命令可查看清理情况，不会删除任何内容。添加 `--environment <selector>` 可指定一台配对服务器。

```bash
orca workspace cleanup rules --json
orca workspace cleanup preview --json
orca workspace cleanup report --json
```

`rules` 显示主机的全局规则，项目单独设置的规则仍然生效。`preview` 显示按这些规则会删除或保留哪些工作区，并说明原因。`report` 列出近期运行记录和下次运行时间。

如果在纯文本预览中找不到某个工作区，可用 `orca workspace cleanup preview --json` 查看主机返回的全部记录。纯文本视图会略过不在任何清理规则范围内的工作区，例如主工作区，以及已关闭清理功能的项目下的工作区。

**执行清理可能会删除工作区和聊天记录。** `orca workspace cleanup run` 会立即应用已启用的规则。添加 `--json` 只会改变输出格式。Orca 会在删除前重新检查每个工作区，绝不会强制删除。即使关闭所有工作区清理规则，清理仍可能永久删除此前删除工作区时保留下来的聊天记录。请检查[聊天记录设置](05-工作树.md#automatic-workspace-cleanup)。

<a id="ports"></a>

## 端口

```bash
orca ports --json
orca ports --worktree branch:feature/login --json
orca ports --all
```

`ports` 会从工作区所在主机列出 Orca 识别为属于该工作区的监听端口。默认选择当前目录所在的工作区。每条工作区记录都包含 `port`、`connectHost`、`protocol` 和 Orca 的匹配依据（`owner.confidence` 为 `cwd` 或 `command`）。如果能获取进程信息，还会列出 `pid` 和 `processName`。如果开发服务器在 Orca 终端输出了地址，还会包含 `advertisedUrl`。`--all` 列出该主机上的全部监听端口，包括没有 `owner` 或 `advertisedUrl` 的 `kind: container` 和 `kind: external` 记录。原生文件夹工作区必须使用 `--all`，因为 Orca 不会把端口与其关联。如果设置了 `unavailableReason`，说明无法在该主机上执行扫描。目前从桌面直接打开的 SSH 工作区会报告此情况，托管 Orca 服务器上的工作区则在对应服务器上扫描。

<a id="references"></a>

## 关联项

一个工作区可以关联多项评审和议题，包括仓库以外的来源。

```bash
orca reference list --worktree name:api --json
orca reference add https://github.com/acme/api/pull/5123 https://linear.app/acme/issue/STA-1234 --worktree name:api --json
orca reference remove https://github.com/acme/api/pull/5123 --worktree name:api --json
orca reference remove --key '<key-from-list>' --worktree name:api --json
orca worktree create --name fix --reference https://github.com/acme/api/pull/5123 --reference https://linear.app/acme/issue/STA-1234 --json
orca reference find STA-1234 --json
```

- **写入**时请使用完整 URL，不支持自定义简写。`add` 和 `--reference` 也接受单独的 Jira 议题键。Orca 会在执行主机上选定的 Jira 站点中解析该键，可用 `--reference-site` 指定站点。`remove --key` 支持没有 URL 的旧条目。来源未知的旧关联无法精确匹配 URL，但已存储的原生议题键仍可搜索。重复添加和移除不存在的关联都不会产生变化。无关链接及当前选择均会保留。不支持安全合并增量更新的旧主机会拒绝写入。
- **创建**时可多次传入 `--reference`，与 `--pr`、`--issue`、`--linear-issue`、`--gitlab-issue` 和 `--gitlab-mr` 不兼容。关联项会在初始化或智能体启动之前保存。
- **查找**时请提供完整 URL 或原生议题键，不接受纯数字。键会在所有匹配的来源中搜索。查找只读取存储的元数据，不请求服务提供方，也不检索对话。搜索对话文本请使用 `orca search`。
- **范围**由 `--worktree` 指定，可选择工作树或文件夹工作区。查找时也可改用 `--repo`，并支持 `--include-archived` 和 `--limit`（默认 50 个工作区）。`truncated: true` 表示还有更多匹配结果。远程选择器以执行主机为准，`current` 仅适用于本地。
- **输出**中，列表命令返回的 `references` 包含不透明标识 `key` 和 `selected`。写入操作还返回 `changes`。工作树的 show、list 和 ps 保留 `linkedItems`。查找命令返回匹配的工作区及智能体，包括 `linked`、`liveness` 和可用的 `terminal` 或 `mailbox` 地址。`linked: false` 表示归属未知，共用工作区不足以证明归属关系。

从 `find` 的结果中选择智能体，然后使用它的确切地址。

```bash
orca orchestration send --to '<terminal-from-find>' --subject 'Status' --body 'Status?' --type question
orca orchestration send --to '<mailbox-from-find>' --subject 'Status' --body 'Status?' --type question
```

邮箱地址为 `dispatch:<id>` 或 `orca_session_id:<id>`，`run:<id>` 则指向协调者。查找操作不会发送消息或指定归属。从 Shell 添加关联项也不会将该 Shell 与智能体关联。

<a id="terminals"></a>

## 终端

```bash
orca terminal list --worktree active --json
orca terminal show --terminal <handle> --json
orca terminal read --terminal <handle> --json
orca terminal read --terminal <handle> --screen --json
orca terminal read --terminal <handle> --cursor <cursor> --limit 1000 --json
orca terminal send --terminal <handle> --text "npm test" --enter --json
orca terminal wait --terminal <handle> --for tui-idle --timeout-ms 300000 --json
orca terminal create --worktree active --title "tests" --command "npm test" --json
orca terminal split --terminal <handle> --direction horizontal --command "npm run dev" --json
orca terminal rename --terminal <handle> --title "runner" --json
orca terminal set-pane-title --terminal <handle> --title "reviewer" --json
orca terminal switch --terminal <handle> --json
orca terminal close --terminal <handle> --json
orca terminal close --worktree active --all --json
```

省略 `--terminal` 时，目标为当前工作树的活动终端。如果不确定终端正在等待什么，请先读取再发送。

关闭终端时也会停止进程。使用 `--terminal <handle>` 关闭单个终端，
或用 `--worktree <selector> --all` 永久关闭指定工作区内的全部终端，
同时清除其保存的布局和智能体恢复记录。如果之后还需恢复这些终端，
请让工作区进入休眠。如果执行主机无法确认所有伪终端（PTY）都已停止，
批量关闭将返回 `unverifiable` 失败结果，无法确认进程已退出。

> **终端句柄**可从 `orca terminal create --json` 返回的 `result.terminal.handle` 字段中获取。将此值传给
>   同一主机上的 `--terminal`。句柄属于相应的 Orca 运行时。若 Orca 重启
>   或报告句柄失效，请在该主机运行 `orca terminal list --json`，先确认终端仍然存在，
>   再使用其当前句柄。

`terminal list` 会在能验证的情况下报告每个终端的 `executionHostId`，并在结果顶层用 `hostScope` 列出已覆盖和遗漏的主机 ID。主机身份或范围缺失时应视为**无法验证**，不能默认是本机。只有执行主机列在 `hostScope.hostIds` 中，终端未出现才说明它已退出。

默认情况下，`terminal read` 返回去除终端转义序列后的累积输出流，因此重复绘制同一行的程序可能显示为多行碎片。要查看当前渲染的画面，请用 `--screen`。响应中的 `source` 会标明 `stream`、`screen` 或 `screen-unavailable`。屏幕读取没有可分页的历史记录，因此 `--screen` 和 `--cursor` 互斥。

长输出请使用游标读取。保存上次读取输出流时的 `nextCursor`，再通过 `--cursor` 传回，只获取新增输出。

<a id="installed-agents"></a>

## 已安装的智能体

```bash
orca agent installed --json
orca agent installed --worktree active
```

列出 Orca 在该主机检测到且可启动的智能体 CLI。列表排除在“设置 → 智能体”中停用的智能体，包含通过自定义命令配置的智能体。在“设置 → 智能体”中添加的自定义 CLI 和 ACP 智能体也会列出。各行的 `id` 都可用作 `orca agent launch` 的 `--agent` 参数值。`orca worktree create` 仅接受内置智能体的 ID。`default` 标明默认智能体。查看正在运行的智能体请用 `agent list`。`--worktree` 会在工作区实际运行智能体的地方检查，例如 SSH 主机或 WSL 发行版。检查不会启动已停止的 WSL 发行版。

<a id="launch-an-agent-in-an-existing-workspace"></a>

## 在现有工作区启动智能体

```bash
orca agent launch --agent codex --json
orca agent launch --agent codex --model <model-id> --effort high --prompt "Write the design doc" --json
orca agent launch --agent claude --worktree path:/projects/myapp --focus --json
```

`agent launch` 与新建智能体标签页的启动方式相同。已开启[聊天界面](22-聊天界面（原生聊天）.md)且智能体和主机均支持时，打开结构化聊天，否则打开终端。结果会说明打开的界面（`outcome.kind`）和原因。`--worktree` 默认选择当前目录所在的工作树或文件夹工作区。需要全新检出时用 `orca worktree create --agent`。对于大多数支持指定模型和推理强度的智能体，`--model` 和 `--effort`（要求同时传入 `--model`）在两种界面中都适用。DeepSeek Harness 和 OpenCode 2 仅在聊天模式（`--surface chat`）下接受这两个参数，自定义 CLI 智能体则会拒绝这两个参数。除非传入 `--focus`，新标签页不会抢占焦点。如果启动响应丢失，请在同一主机的同一目录下给原命令加上 `--retry-launch <operationId>` 重试，以免启动第二个智能体。

<a id="agents-by-id"></a>

## 按 ID 操作智能体

```bash
orca agent list --json
orca agent show orca_session_id:3540ecf3-47c3-4876-b825-81bf5d6b3595 --json
orca agent read orca_session_id:3540ecf3-47c3-4876-b825-81bf5d6b3595 --limit 10
orca agent read orca_session_id:3540ecf3-47c3-4876-b825-81bf5d6b3595 --json
orca agent send orca_session_id:3540ecf3-47c3-4876-b825-81bf5d6b3595 "Run the tests again" --json
orca agent wait 0d6f3f0e-6b0d-4b8e-9d4c-3f2a1b0c9d8e --timeout 300 --json
```

每个聊天或终端智能体都有 Orca 会话 ID（`orca_session_id:<id>`），可通过 Copy Orca Session ID 复制。`agent list` 列出本机各工作区内的智能体及 ID。终端智能体首次向 Orca 报告后才会显示 ID。执行 `/clear` 后，聊天保留 ID，终端智能体获得新 ID。ID 归运行智能体的主机所有。其他主机的智能体不会出现在列表中，输出会给出这些主机及列出它们所需的 `--environment` 参数。完成任务后进入休眠的终端智能体仍列为 `done`，即使重启 Orca 也一样，除非重新打开后未执行新任务就再次休眠。轮次中途休眠的智能体不会列出。重新打开后，终端智能体再次向 Orca 报告时才会重现（Codex 在下一轮报告）。上述情况都可以用 `agent read` 读取。`agent show` 可显示列表中休眠智能体的最后状态，以及重新打开工作区时它会在哪里唤醒。

在 `agent list --json` 和 `agent show --json` 中，`state` 描述整个会话。例如，`state: "working"`、`workingMode: "monitoring"` 和 `mainAgentState: "done"` 组合起来表示主智能体本轮已完成、后台工作仍在继续，以便与主智能体仍在运行的情况区分。主机会省略未知的详细字段。即使没有 `mainAgentState`，旧版记录也可能报告该轮已取消。

`--state done` 也会列出未成功的轮次。只有 `mainAgentOutcome: "success"` 才能确认主智能体本轮成功。其他可能的结果有 `failure`、`cancellation`、`interruption`、`superseded` 和 `unconfirmed`。如果缺少结果字段，应视为结果未知，旧版主机也一样。

在文本输出中，`failure` 和 `interruption` 显示为 `failed`。会话结束后，已停止或被替代的轮次（`cancellation` 或 `superseded`）显示为 `interrupted`。如果主机无法核实该轮如何结束，已完成的会话会显示 `(unconfirmed)`。如果主智能体失败时子智能体仍在工作，会话会保留当前状态并显示 `(lead failed)`。

`agent read` 读取聊天历史或终端智能体自身的对话记录，不读取屏幕。智能体无需运行，读取也不会启动它。只要 Orca 知道记录位置，就能读取终端智能体（已打开或在工作区中休眠。在 Windows 上，休眠的 WSL 智能体需重新打开标签页后才能读取）。开头可能出现对话历史中最新一轮的状态（`state` 字段，见 `--json` 输出）。`working` 表示该轮尚未完成，可能还看不到回复。`done` 表示该轮已结束且结果包含回复。中途退出的终端智能体可能一直显示 `working`，请用 `orca agent show` 检查。没有状态表示未知，不能当作已完成。`agent list` 和 `agent show` 报告 Orca 最后获知的状态，可能与历史记录不同。要给智能体发送 Orca 邮件，请用 `orca orchestration send`，提供终端句柄（终端智能体）或 `orca_session_id:<id>`（聊天），请勿使用 `orca terminal send`。休眠的终端智能体无法接收消息，需先重新打开其工作区。

`agent send` 将消息发给运行在相应主机上的聊天智能体（配对主机加 `--environment <host>`）。聊天忙碌时，消息会进入队列。如果上一轮失败，新消息会排在所有暂缓发送的消息之后。旧版配对主机可能会让新消息插队，请更新主机上的 Orca 以保持发送顺序。当 Orca 中出现 **Resume**（继续）选项时，选择它即可按顺序继续处理消息。使用 `--now` 可单独发送一条用于恢复的消息，或引导正在进行的轮次。命令报告消息已接收并输出请求 ID。接收只表示聊天已收下消息，无法保证智能体已阅读或回复。终端智能体不接受此操作。如果响应丢失，给完全相同的命令加上 `--retry-request <request-id>` 重试。它只重放该请求的结果，不会重复发送。主机不再保留回执时会拒绝重试（一般最长约 30 天，需同一主机和同一调用方）。

`agent wait <request-id>` 在发送消息的同一主机等待接收该消息的轮次，最多等待 `--timeout` 秒（默认 60，上限 600）。`done` 表示轮次已结束并附带结果。只有 `success` 表示已回复，`shared` 表示消息加入了由另一条消息开启的轮次。`timed_out` 表示仍在排队或运行，`unproven` 表示 Orca 无法判断由哪一轮处理，`fenced` 表示聊天的对话已被替换，`refused` 表示智能体在开始任何轮次前就拒绝了消息。等待不会重启已暂停的队列。请在 Orca 中打开聊天，在 **Resume**（继续）可用时选择它，然后用同一个请求 ID 再次等待。只有 `done` 的退出码为 0，`timed_out` 为 2，其余为 1。

<a id="bots"></a>

## 机器人

机器人命令在当前运行时选定的主机上执行。应用内操作流程见[机器人快速入门](45-机器人快速入门.md)。

```bash
orca bot list --json
orca bot set --bot <name> --model <provider/model-id> --effort high --json
orca bot chats --bot <name> --json
orca bot chats close <chat-id>... --bot <name> --json # history stays
orca bot chats open <chat-id> --bot <name> --json     # opens a closed chat again
```

要在某个机器人的聊天列表中定位发起调用的聊天，请在机器人所在主机上运行以下只读命令。

```bash
orca bot chats --bot "Review" --json
```

查看 `result.bot` 确认选中机器人的名称。在 `result.chats` 中查找唯一标有 `self: true` 的行。CLI 从环境传入会话 ID，主机将其与聊天根会话匹配，因此执行 `/clear` 后仍能识别该聊天。

- `home: true` 和 `homeOf: "owner"` 标明所有者的主聊天（Home Chat）。团队成员主聊天的 `homeOf` 中包含账号对象。
- 机器人启动的执行智能体不会成为其主聊天。当前版本的列表不包含 Orca 执行智能体，因此通常没有标为 `self: true` 的对应行。旧版主机可能将其列为非主聊天，仅凭该行无法判断调用方是执行智能体还是旁支聊天。
- 找不到匹配行也不能证明调用方是执行智能体。没有会话上下文的无关 Shell 同样没有匹配行。

这些信息仅用于路由。子进程可能继承同一会话上下文。选中的机器人和匹配行都不能证明谁调用了 CLI。查询失败、没有匹配项、匹配不唯一或旧主机缺少 `homeOf` 时，请将调用方角色视为未知。仅限所有者的操作需要独立授权，否则应拒绝执行。

`orca bot set` 可以更改已有机器人的模型、推理强度或两者。省略的选项保留原值，可传入 `--model`、`--effort` 或两者。若主机会将机器人设置同步到已打开的聊天，沿用机器人默认设置的聊天将在下一轮应用更改。

<a id="chats"></a>

## 聊天

```bash
orca chat rename --session <sessionId> --name "Release notes" --json
orca chat rename --name "Migrate auth"
```

重命名聊天标签页，效果与手动操作相同。`--session` 接受 `sessionId`，可从 `orca agent launch` 的输出中获取。在聊天内部运行时默认指向当前聊天，使用 `--environment` 时则必须提供。

<a id="files"></a>

## 文件

```bash
orca file open src/App.tsx --worktree active --json
orca file open src/App.tsx --line 42 --column 7 --worktree active --focus --json
orca file diff src/App.tsx --staged --worktree active --json
orca file open-changed --mode both --worktree active --json
```

路径相对于所选工作树。本地路径以 `./` 开头时从当前目录解析。`--line` 和 `--column` 都从 1 开始计数，指定列时必须指定行。选中文件后会跳转到相应位置，传入 `--focus` 可立即定位。Markdown 文件会切换到源码视图以便定位。旧主机只打开文件，不定位。`open-changed` 读取 Git 状态，以编辑、差异对比或两种模式同时打开已更改的文件。新标签页不会切换当前视图，传入 `--focus` 即可跳转。

`orca file open` 会检查符号链接和 Windows 目录联接的实际目标。即便链接在工作树中，主机也会拒绝访问允许目录以外的目标。如果信任该文件，请在该主机的桌面应用中手动选择。

<a id="built-in-browser"></a>

## 内置浏览器

浏览器命令控制所选工作树中的内置浏览器标签页，无法控制 Chrome、Safari 或 Orca 桌面界面。聊天智能体未指定目标时，只要 Orca 能识别聊天工作区，就会使用该工作区，即使智能体运行在该文件夹之外。若无法解析工作区，请传入 `--worktree` 或在目标工作区文件夹中运行。操作已有页面时也可使用 `--page` 并提供 `orca browser tab list --json` 所列的 ID。

若当前 Orca 版本报告 `orca browser goto` 是未知命令，请更新 Orca 或省略 `browser`。

按“获取快照 → 执行操作 → 再次获取快照”的顺序循环。

```bash
orca browser goto --url http://localhost:3000 --worktree active --json
orca browser snapshot --worktree active --json
orca browser click --element @e3 --worktree active --json
orca browser fill --element @e1 --value "user@example.com" --worktree active --json
orca browser wait --text "Welcome" --worktree active --json
orca browser screenshot --worktree active --json
```

`@e3` 之类的引用来自 `snapshot`。发生页面跳转、标签页切换、点击改变页面或引用失效错误后，请重新获取快照。对于支持的页面操作，可以添加 `--expect-url <absolute-url>`，页面跳到其他 URL 时就会拒绝操作。比较范围包括路径、查询参数、片段和末尾斜杠。这只检查 URL 前置条件，无法锁定页面或证明页面身份，也不检查 iframe 内容。无法执行检查的旧主机会拒绝该选项。

`snapshot --interactive` 只列出控件和链接。`--delta` 只返回自上次 `--delta` 快照以来的变化。用 `--selector <css>` 或 `--depth <n>` 可缩小树的范围。`screenshot`、`full-screenshot` 和 `pdf` 在运行 CLI 的机器上保存文件并输出路径。在 Orca 桌面浏览器中，`screenshot` 使用 CSS 像素。

标签页与截取命令

```bash
orca browser tab list --worktree active --json
orca browser tab create --url http://localhost:3000 --worktree active --json
orca browser tab switch --index 1 --worktree active --json
orca browser capture start --worktree active --json
orca browser console --limit 50 --worktree active --json
orca browser network --limit 50 --worktree active --json
orca browser full-screenshot --worktree active --json
orca browser pdf --worktree active --json
```

只有 Orca 尚未提供专用命令的浏览器操作才需要使用 `orca browser exec --command "<agent-browser command>" --json`。双引号内的 `\"` 表示字面引号，因此末尾带反斜杠的值请用单引号包裹（例如 `'C:\my files\'`），在桌面端也可将结束双引号前的反斜杠写两次（`\\"`），或改用 `orca browser fill` 等专用命令。

模拟浏览器设备

```bash
orca browser set device --name "iPhone 12" --worktree active --json
orca browser screenshot --worktree active --json
```

<a id="desktop-computer-use"></a>

## 操作桌面计算机

使用 `orca computer` 操作内置浏览器以外的原生桌面应用。

```bash
orca computer permissions --json
orca computer list-apps --json
orca computer launch-app Safari --json
orca computer get-app-state --app com.apple.Safari --json
orca computer click --app com.apple.Safari --element-index 12 --json
orca computer paste-text --app com.apple.Safari --text "hello" --json
```

完整流程和权限设置见[操作计算机](59-操作计算机.md)。

<a id="mobile-emulator"></a>

## 移动设备模拟器

移动模拟器命令通过工作树专属的桥接服务控制 iOS 模拟器设备。智能体在 Orca 内操作时，请优先使用这些命令，避免直接调用 `serve-sim` 或 `simctl`，让生命周期和活动设备状态始终归属于当前工作树。

```bash
orca emulator list --worktree active --json
orca emulator attach "<device-name-or-udid>" --worktree active --json
orca emulator tap 0.5 0.7 --worktree active --json
orca emulator tap --label "Log in" --worktree active --json
orca emulator wait --label "Welcome" --worktree active --json
orca emulator type "hello" --worktree active --json
pass show test-app/login | orca emulator type --text-stdin --device <udid-or-serial> --json
orca emulator key Backspace --worktree active --json
orca emulator gesture '[{"type":"begin","x":0.5,"y":0.8},{"type":"move","x":0.5,"y":0.4},{"type":"end","x":0.5,"y":0.2}]' --worktree active --json
orca emulator button home --worktree active --json
orca emulator rotate landscape_left --worktree active --json
orca emulator exec --command "tap 0.5 0.7" --worktree active --json
orca emulator kill --worktree active --json
orca emulator shutdown --worktree active --json
orca emulator tabs --worktree all --json
orca emulator close-tab --worktree active --json
```

`attach --split` 会在终端旁打开模拟器标签页。`kill` 和 `shutdown` 支持传入 `--close-tab` 同时关闭标签页。固定的标签页不会被关闭，命令会在停止任何进程前被拒绝。

坐标已归一化到 `0` 至 `1`。单次点按优先用 `tap`，拖动或多步触控用 `gesture`。如果脚本必须指定特定模拟器而非工作树中当前活动的模拟器，请传入 `--device <udid-or-name>` 或 `--emulator <id>`。

<a id="linear"></a>

## Linear

智能体通过 `orca linear` 接口操作 Linear，使用的技能为 `orca-linear`（旧安装名 `linear-tickets` 仍有效）。建议使用 `--json`。可用 `--current` 解析已关联的工作树。

<a id="connect"></a>

### 连接

每台 Orca 主机分别保存自己的 Linear 连接。对于配对服务器，请在 Orca 的“设置 → 集成 → Linear”中从主机菜单选中该服务器后添加连接。也可在配对服务器、无图形界面的服务器或配方虚拟机自己的 Shell 中连接，从标准输入提供 API 密钥。

```bash
printf %s "$LINEAR_API_KEY" | orca linear connect
printf %s "$LINEAR_API_KEY" | orca linear connect --json
# PowerShell
$env:LINEAR_API_KEY | orca linear connect
```

<a id="read"></a>

### 读取

```bash
orca linear issue --current --full --json
orca linear issue ENG-123 --comments --children --relations --activity --json
orca linear search "auth bug" --workspace all --json
orca linear list --filter assigned --limit 10 --json
orca linear list-issues --team ENG --state started --assignee me --json
orca linear list-issues --query auth --updated-at -P7D --cursor <cursor> --workspace <id> --json
orca linear team list --json
orca linear team states --team ENG --json
orca linear team labels --team ENG --json
orca linear project list --query launch --json
orca linear view list --model issue --json
orca linear view show https://linear.app/acme/view/release-blockers-b2d9e46c90d1 --json
orca linear view issues <view-id|url> --limit 50 --json
orca linear view projects <view-id|url> --json
```

`--full` 展开评论、子项、附件、关联和活动。分区选项（`--comments`、`--children`、`--attachments`、`--relations`、`--activity`）可以单独使用。

`orca linear view` 读取 Linear 自定义视图。`view show`、`view issues` 和 `view projects` 接受视图 UUID、短名称或 `https://linear.app/<org>/view/...` 形式的 URL。`view issues` 需要议题视图，`view projects` 需要项目视图。

<a id="mcp-style-write"></a>

### 按 MCP 方式写入

```bash
# Create or update (omit id/--current to create; requires --team and --title on create)
orca linear save-issue --team ENG --title "Fix auth" --priority high --json
orca linear save-issue ENG-123 --state "In Progress" --assignee me --json
orca linear save-issue --current --project null --due-date null --json

orca linear relation add ENG-1 --related ENG-2 --type blocks --json
orca linear relation remove ENG-1 --related ENG-2 --type related --json
```

`save-issue` 提供的标签会**替换整组标签**（与 Linear MCP 的 `save_issue` 语义相同）。字面值 `null` 可清除负责人、估算、截止日期、项目或父项。

<a id="field-helpers-still-valid"></a>

### 字段辅助命令（仍然有效）

```bash
orca linear status set --current --to "In Progress" --json
orca linear assignee set --current --me --json
orca linear priority set ENG-123 --to high --json
orca linear estimate set --current --to 3 --json
orca linear due-date set --current --to 2026-08-01 --json
orca linear label add --current --label backend --json
orca linear comment add --current --body "Investigating regression" --json
orca linear comment edit <commentId> --body "Investigating the regression" --json
orca linear comment delete <commentId> --json
orca linear attach --current --url https://example.com/repro --title "Repro" --json
orca linear create --title "Flaky login test" --team ENG --priority high --json
```

`comment edit` 和 `comment delete` 使用精确的 Linear 评论 ID。`comment rm` 是删除命令的别名。替换文本来自文件或标准输入时，请在编辑命令中使用 `--body-file <path|->`。

运行 `orca linear --help` 或 `orca skills get orca-linear` 查看与当前版本匹配的命令列表。脚本可能在 Orca 关联的工作树外运行时，请显式提供议题 ID（如 `ENG-123`）。

<a id="skills-local-no-runtime-required"></a>

## 技能（本地执行，无需运行时）

无需打开桌面设置界面，即可列出内置指南、输出与版本匹配的指南，或安装和更新混合式技能包。

```bash
orca skills list
orca skills get orca-cli
orca skills get orchestration --references
orca skills get orchestration --reference recovery-and-cleanup
orca skills get orchestration --full
orca skills install --skill orca-cli --skill orchestration
orca skills install --all --dry-run
orca skills update --all
```

`install` 和 `update` 在执行命令的机器上使用 Orca 自带的技能安装器，与应用中**更新技能**使用相同的安装规划逻辑。它们不连接 Orca 运行时，也不需要 `npx`。参见 [Orca 技能](61-Orca技能注册表与MCP.md#keep-skills-up-to-date)。

<a id="account-host-local-runtime"></a>

## 账号（主机本地运行时）

在运行 Orca（`orca serve` 或桌面应用）的无图形界面主机上，可以从该主机的 Shell 中添加由 Orca 托管的 Claude 或 Codex 账号。

```bash
orca account list
orca account add                 # Claude by default
orca account add --agent codex
```

`account add` 会在主机的**当前终端**运行 `claude login` 或 `codex login`，然后将获取的凭据注册到本地运行时。Codex 使用设备授权，可在另一台机器上通过浏览器完成操作。请在账号所在的机器上运行这些命令，仅作为客户端的远程会话无法代办。

对于已保存账号的服务（Claude、Codex、OpenCode、Devin、Muse、Antigravity），可切换新智能体启动时使用的账号。

```bash
orca account list                                               # ids, emails/labels, and the active one
orca account select --agent claude --account you@example.com    # id, email or label
orca worktree create --name task --agent claude --prompt "..."
orca account select --agent claude --account system             # back to your own sign-in
orca account rm --agent codex --account old@example.com         # forget a saved account
```

与状态栏的账号菜单一样，这项选择对之后在该主机启动的所有同服务智能体生效，范围超出单个工作区。多个账号共用同一邮箱时（如一个登录身份加入两个组织）会拒绝通过邮箱切换，请改用 ID。Antigravity 没有 `system` 默认账号，`account rm` 不会移除系统凭据。

<a id="artifacts"></a>

## 成果文件（Artifacts）

通过已登录的 Orca 账号发布 HTML 或 Markdown。查看公开链接无需登录，创建、列出、更新或删除则需登录。能否发布取决于设备上的 **Settings → Sharing → Artifacts → Allow publishing public artifact links**（允许发布公开的成果链接）设置。新配置默认开启，在此默认值生效前创建的配置保留原设置。只有用户能手动更改，CLI 不提供授权选项。关闭发布后仍可使用 `list`、`unshare` 和 `delete` 审核或撤销链接。

```bash
orca artifacts share ./report.html --json
orca artifacts share ./notes.md --json
orca artifacts update ./notes.md --json
orca artifacts unshare ./notes.md --json
orca artifacts list --json
orca artifacts list --cursor <cursor> --json
orca artifacts delete <id> --json
```

- 支持的文件扩展名为 `.html`、`.htm`、`.md`、`.markdown`。
- 共享的成果文件每个最大 **10 MiB**，但 `orca artifacts share` 和 `update` 每次请求最多发送 **800 KiB**，其中包括 JSON 转义增加的字节。文件较大时，请用桌面应用或浏览器上传页面。
- `share` 将编辑令牌保存在当前 Orca 配置中，不会输出令牌。`update` 和 `unshare` 根据最初共享时的本地路径和配置定位文件。
- `list` 支持分页（`nextCursor` → `--cursor`）。`delete` 使用 `list` 返回的成果 ID，无需原文件。
- 不会上传 HTML 中以相对路径引用的资源。请共享自包含的 HTML 或使用绝对资源 URL。
- 发布或更新被拒绝时会报 `artifact_sharing_disabled`。请在设置中开启发布，如果由团队限制则联系团队管理员，直接重试无效。
- 在 Orca 服务器上，成果文件和技能以该服务器上登录的 Orca 账号发布。请在设置中选中该服务器后开启发布。主机版本太旧而无法发布时会报 `sharing_unavailable_on_host`，请更新该主机的 Orca。
- 在桌面端打开本地 HTML 或 Markdown 文件，选择 **Share as artifact**（作为成果分享），也可在侧边栏的 **Artifacts** 页面管理链接。

<a id="automations-environments-and-hooks"></a>

## 自动化、环境与钩子

定时提示词

```bash
orca automations list --json
orca automations create --name "Daily review" --trigger daily --time 09:00 --prompt "Review open changes" --provider claude --repo id:<repoId> --extra-agent-args="--model opus" --disabled --json
orca automations run <automationId> --json
```

`--extra-agent-args` 为单个自动化任务的新会话设置模型或推理强度，不会更改主机默认值。参见[定时自动化](58-定时自动化.md#extra-agent-arguments)。

托管 SSH 服务器

```bash
orca environment list --json
orca environment status --environment <selector> --json
orca environment update --environment <selector> --json
orca environment rollback --environment <selector> --json
orca environment recover --environment <selector> --json
orca environment stop --environment <selector> --yes --json
orca environment forget --environment <selector> --yes --json
```

`--environment` 指定本机通过 SSH 部署的托管 Orca 服务器（与 **Settings → Remote hosts** 中的操作相同）。`stop` 停用服务器，`forget` 解除主机已不存在的服务器关联。参见 [SSH 工作树 → 托管 Orca 服务器](52-SSH工作树.md#managed-orca-server)。

远程运行时环境

```bash
orca environment add --name work-laptop --pairing-code "orca://pair?code=..." --json
orca environment list --json
orca environment rm --environment <selector> --json
```

如果为已保存的服务器提供配对码，`environment add` 会在服务器响应并接受配对码后原地更新记录，保留名称和 ID。先在服务器运行 `orca pair --grant-desktop-control`，再按此方式添加新配对码，就能获得桌面控制权限。

智能体状态钩子

```bash
orca agent hooks status --json
orca agent hooks on --json
orca agent hooks off --json
```

<a id="agent-habits"></a>

## 智能体操作建议

- 自动化和智能体调用优先使用 `--json`。
- 优先使用选择器，避免解析界面标签。
- 除非下一步输入非常明确，否则发送前先读取终端状态。
- 使用工作树评论记录进度节点。参见[工作树检查点](60-工作树检查点.md)。
- 需要跟踪多智能体任务分派时，请用[编排](57-多智能体编排.md)，避免临时向终端发送提示词。

---

[上一篇 · Orca CLI 概览](55-OrcaCLI概览.md)  ·  [下一篇 · 多智能体编排](57-多智能体编排.md)
