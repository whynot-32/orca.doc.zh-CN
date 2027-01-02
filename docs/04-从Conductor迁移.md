# 从 Conductor 迁移

[全部文档](../README.md) · 入门 · 04 / 75 · [英文原文](https://orca.dev/docs/migrate-from-conductor)

> 在 Orca 中打开 Conductor 工作树，迁移初始化脚本并恢复智能体会话。还可以在 Conductor Cloud 关停前迁出云端工作。

Conductor 与 Orca 的工作方式相同。每个任务都有独立分支和对应的 Git 工作树，智能体在其中工作。Conductor 工作区就是普通的 Git 工作树，因此 Orca 可以直接在原位置打开。整个过程无需复制或移动文件，未提交的改动也保留在原处。

按计划，Conductor Cloud 于 2026 年 11 月 20 日关闭，Conductor 桌面应用的支持将持续到 2027 年初。

> **用过 Conductor Cloud？** 云工作区没有存放在你的 Mac 上，Orca 暂时看不到它们。请先按本页末尾[迁移 Conductor Cloud 中的工作](#move-your-conductor-cloud-work)一节保存成果，再执行以下步骤。Conductor Cloud 于 **2026 年 11 月 13 日**转为只读，并于 **2026 年 11 月 20 日**开始删除云端数据。

<a id="at-a-glance"></a>

## 功能对照

| Conductor | Orca |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------- |
| 工作区 | [工作树](05-工作树.md)，有独立的分支、文件和智能体终端 |
| `~/conductor/workspaces/<repo>/<name>` | Orca 可以在原位置显示这些工作区（默认隐藏）。新建的 Orca 工作区放在 Orca 的工作区文件夹中 |
| `conductor.json` 中的初始化与归档脚本 | `orca.yaml` 中的 `scripts.setup` 和 `scripts.archive` |
| Run 按钮和操作 | [快捷命令](50-终端.md#quick-commands)，一键打开终端标签页并执行命令 |
| `CONDUCTOR_ROOT_PATH` | `ORCA_ROOT_PATH`，Orca 仍会为初始化和归档脚本设置 `CONDUCTOR_ROOT_PATH` |
| `CONDUCTOR_WORKSPACE_PATH`                 | `ORCA_WORKTREE_PATH`                                                                                                                          |
| `CONDUCTOR_WORKSPACE_NAME`                 | `ORCA_WORKSPACE_NAME`                                                                                                                         |
| `CONDUCTOR_PORT` | 无对应项，Orca 不分配端口 |
| 归档工作区 | 删除工作树 |
| 代码差异、PR 和检查 | [差异查看器](28-差异查看器.md)、[提交与推送](31-在Orca中提交和推送.md)、[GitHub](32-托管平台上的代码审查、议题与Actions.md) |
| 聊天 | [聊天界面](22-聊天界面（原生聊天）.md)，在 **Settings → Agents → Open agents as → Chat** 中开启 |
| Conductor Cloud | 由你控制的机器上的[远程 Orca 服务器](53-远程Orca服务器.md)或[云虚拟机](51-Orca的运行方式.md#4-cloud-vms-per-workspace-environments) |
| iOS 应用 | 支持 iOS 和 Android 的 [Orca 移动端](62-移动端配套应用.md) |

<a id="1-add-your-repos"></a>

## 1. 添加仓库

[安装 Orca](02-安装.md)后，在侧边栏的 **Workspaces** 视图中，将鼠标指针悬停在列表标题上，选择 **Add project → Browse folder…**，再选中 **Conductor 原来使用的本地仓库**，不要重新克隆。Conductor 工作区是这个本地仓库的工作树，Orca 通过它查找工作区。

不确定是哪一个本地仓库？在任意 Conductor 工作区中执行以下命令。

```bash
git rev-parse --path-format=absolute --git-common-dir
```

输出的路径以 `.git` 结尾。包含它的文件夹就是要添加的本地仓库。

<a id="2-show-your-conductor-worktrees"></a>

## 2. 显示 Conductor 工作树

对于由其他工具创建的工作树，Orca 默认隐藏，需要你主动选择显示。

1. 在侧边栏中打开项目的操作菜单，选择 **Show hidden worktrees**。如果默认显示这些工作树，菜单项会写作 **Hide non-Orca worktrees**。
1. 在 **Non-Orca worktrees** 中，逐一点击仍处于隐藏状态的 Conductor 工作区旁的 **Show**。它们一般位于 `~/conductor/workspaces/` 下，旧版 Conductor 则可能将它们放在仓库内的 `.conductor/` 文件夹中。

每个工作树都保留其路径、分支和未提交的改动。它们已准备就绪，Orca 不会再运行初始化脚本。

如果列表中少了某个工作区，请在第 1 步中添加的本地仓库里运行 `git worktree list`，确认它属于这个仓库。

> **请勿在 Conductor 中归档这些工作区。** 归档会删除工作区的文件夹，而它现在也是你的 Orca 工作树。直接退出 Conductor 即可。

<a id="3-move-your-scripts"></a>

## 3. 迁移脚本

<a id="let-an-agent-do-it"></a>

### 让智能体代劳

打开仓库中的一个工作树，向智能体发出以下请求。

> 请参照 [从 Conductor 迁移](04-从Conductor迁移.md)，把此仓库的 Conductor 配置（`conductor.json` 或 `.conductor/settings.toml`）转换为 `orca.yaml`。将 `CONDUCTOR_*` 变量映射到 `ORCA_*`，去掉 `CONDUCTOR_PORT`，并列出运行操作，方便我将其保存为快捷命令。

原始英文提示词如下。

```text
Convert this repo's Conductor config (conductor.json or .conductor/settings.toml) into orca.yaml,
following https://orca.dev/docs/migrate-from-conductor. Map CONDUCTOR_* variables to ORCA_*,
drop CONDUCTOR_PORT, and list the run actions so I can save them as Quick Commands.
```

如需手动操作，请从以下两种方案中任选一种迁移初始化和归档脚本（若两种都用了，请参阅后面的注意事项），然后把运行操作保存为快捷命令。

<a id="option-a-save-the-detected-command-just-you"></a>

### 方案 A　保存检测到的命令（仅自己使用）

若项目包含 `conductor.json` 且尚未配置 Orca 初始化脚本，侧边栏将出现 **Add a setup script** 卡片，提示 _Found a setup command in conductor.json_（在 conductor.json 中找到初始化命令）。点击 **Save local setup**。Orca 会将 `setup` 和 `archive` 脚本作为本地命令保存在 **Project Settings → Hooks & cleanup** 中，然后在该项目的每个新工作树中运行 `setup`，删除工作树前运行 `archive`。运行脚本会被跳过，请将其保存为[快捷命令](#run-button-and-actions-quick-commands)。Orca 也不会读取 `.conductor/settings.toml`，请手动复制其中的命令。

<a id="option-b-commit-orcayaml-your-whole-team"></a>

### 方案 B　提交 `orca.yaml`（供整个团队使用）

将脚本写入仓库根目录下的 `orca.yaml`。

```yaml
scripts:
  setup: |
    bun install
    cp "$ORCA_ROOT_PATH/.env" .env
  archive: |
    docker compose down
```

- Orca 创建工作树后立即在新工作树中运行 `setup`。
- Orca 删除工作树前会运行 `archive`。

将 `orca.yaml` 合并到默认分支，再拉取到第 1 步添加的本地仓库。新工作树从起始分支读取 `setup`，删除工作树时则从该本地仓库读取 `archive`。完整生命周期参见[工作树](05-工作树.md)。

> **两种方案都用了？** 如果在添加 `orca.yaml` 前已点击卡片上的保存按钮，项目的 **Command source & orca.yaml** 设置（位于 **Project Settings → Hooks & cleanup**）会是 **Local only**，从而忽略 `orca.yaml` 中的脚本。请改为 **orca.yaml only**。这里请勿选择 **Run both**，否则 Orca 会依次运行本地命令和 `orca.yaml` 脚本，导致同一批迁移过来的命令运行两遍。

<a id="run-button-and-actions-quick-commands"></a>

### 将 Run 按钮和操作改为快捷命令

Conductor 的 Run 按钮和命名操作都可改用[快捷命令](50-终端.md#quick-commands)。对每一项，在 **Settings → Quick Commands** 中点击 **Add command**，或在工作树标签栏的 Quick Commands 菜单中点击 **Add command…**，保存标签和命令（如 `bun dev` 或 `bun test`）即可。作用范围选 **Project** 时只在本仓库的工作树中显示，选 **Global** 时对所有仓库可见。

点击任意工作树标签栏上的 Quick Commands 按钮，选择一条命令，Orca 就会在该工作树中新开一个终端标签页并执行命令。也可右键点击终端，将命令直接插入其中。[Orca 移动端](62-移动端配套应用.md#quick-commands)提供同一份列表，在[远程 Orca 服务器](53-远程Orca服务器.md)的工作树中也能使用。

<a id="variables-and-ports"></a>

### 变量和端口

读取 `CONDUCTOR_ROOT_PATH` 的脚本仍可正常使用，Orca 会将它设为与 `ORCA_ROOT_PATH` 相同的路径。请把 `CONDUCTOR_WORKSPACE_PATH` 换成 `ORCA_WORKTREE_PATH`（也可直接使用当前目录），把 `CONDUCTOR_WORKSPACE_NAME` 换成 `ORCA_WORKSPACE_NAME`。

Orca 不为每个工作树预留端口，因此请去掉 `--port $CONDUCTOR_PORT`。多数开发服务器会自行选择空闲端口。

你仍可在 `setup` 中复制 `.env`，也可以在 `.worktreeinclude` 中列出被 Git 忽略的文件，让 Orca 将它们复制到每个新工作树。参见[共享目录与被 Git 忽略的文件](05-工作树.md#shared-directories--gitignored-files)。

<a id="4-pick-up-your-agents"></a>

## 4. 继续使用你的智能体

Claude Code、Codex、Cursor CLI 及其他[支持的智能体](13-支持的智能体.md)都会使用你已有的订阅和密钥。

<a id="turn-on-chat-ui-for-the-conductor-chat-look"></a>

### 启用聊天界面，获得与 Conductor 相似的聊天体验

Orca 默认通过智能体各自的终端 CLI 打开智能体。如想使用类似 Conductor 的聊天视图，查看富文本消息、可视化内容和图片，请打开 **Settings → Agents**，在 **Open agents as** 下选择 **Chat**。此后，Claude Code 和 Codex 等受支持智能体的新会话将以聊天形式打开。如果你曾为某些智能体选择 CLI，它们可能仍在终端中打开，此时请在确认提示中点击 **Set all to Chat**。你仍可在该页的 **Installed** 列表中逐一为智能体选择 Chat 或 CLI。参见[聊天界面](22-聊天界面（原生聊天）.md)。

<a id="resume-a-conductor-conversation"></a>

### 恢复 Conductor 对话

要继续 Conductor 中的对话，先选中工作树，打开右侧边栏的 **Agents** 标签页（[智能体会话历史](24-智能体会话历史.md)），找到目标会话，点击 **Resume**。Orca 会列出智能体 CLI 保存在常规位置的全部对话记录，例如 Claude Code 的 `~/.claude`。要在聊天界面中继续 Claude Code 或 Codex 对话，请改在会话菜单中选择 **Resume in New Chat**。由于工作树路径不变，在其终端中执行 `claude --resume` 也有效。Claude Code 默认会删除超过 30 天的会话，因此更早的对话可能已经丢失。

要备份所有 Conductor 聊天，请在 Conductor 中选择 **Settings → Account → Export data**。Orca 无法导入该导出文件。

<a id="5-retire-conductor"></a>

## 5. 停用 Conductor

1. 退出 Conductor，将应用移到废纸篓。
1. 只要还有工作树位于 `~/conductor/workspaces/`（或仓库的 `.conductor/` 文件夹）中，就要保留该目录。删除目录也会删除你的工作成果。
1. 用完旧工作树后，在 Orca 中删除它。Orca 会运行归档脚本、移除文件夹，并在分支已完全合并时删除该分支。未合并的分支会保留，参见[保留的分支](05-工作树.md#preserved-branches)。
1. 最后一个旧工作树移除后，在每个仓库中运行 `git worktree prune`。之后就可以删除 `~/conductor/workspaces/` 和各个 `.conductor/` 文件夹了。

> **删除 ~/conductor/ 前请先检查。** 如果添加到 Orca 的项目位于 `~/conductor/` 下（执行 **Transfer to local** 后很常见），这个项目文件夹就是其所有工作树依赖的仓库。请保留它，或先将工作迁移到另一个克隆副本。

<a id="move-your-conductor-cloud-work"></a>

## 迁移 Conductor Cloud 中的工作

**2026 年 11 月 13 日**，Conductor Cloud 转为只读。你可以阅读聊天记录并导出数据，但智能体会停止接收消息。**2026 年 11 月 20 日**，服务关闭，Conductor 开始删除云端数据。

Orca 不提供机器托管服务。请将云端工作迁至你的 Mac，或一台由你控制且始终开机的机器。

<a id="save-your-work"></a>

### 保存工作成果

尽可能在 11 月 13 日前完成以下操作。

1. **推送所有分支。** 提交并推送所有内容，包括新文件（`git add -A`）。`.env` 等被 Git 忽略的文件不会推送，请另行复制到安全的位置。
1. **导出聊天记录。** 在 Conductor 中打开 **Settings → Account → Export data**。这会是你手上唯一一份云端聊天记录。

<a id="continue-on-your-mac"></a>

### 在 Mac 上继续工作

1. 在 Conductor 中右键点击云工作区，选择 **Transfer to local**，将工作区及聊天记录移至你的 Mac。
1. 按上文第 1 至 4 步操作。

转移过来的工作区可能关联到 Conductor 在 `~/conductor/` 下保存的仓库副本，而非你自己的克隆。在工作区内运行 `git rev-parse --path-format=absolute --git-common-dir`。如果路径位于 `~/conductor/` 下，请将相应仓库文件夹添加为项目。由于分支已经推送，你也可以在常用的克隆副本中新建工作树，在 New Workspace 面板的 **Branch from** 下选择该远程分支。

<a id="keep-agents-running-with-your-laptop-closed"></a>

### 合上笔记本电脑后让智能体继续运行

过去，即使你离开电脑，云工作区也会继续运行。在 Orca 中，可把智能体放在自己拥有的机器上运行，参见 [Orca 的运行方式](51-Orca的运行方式.md)。

- [远程 Orca 服务器](53-远程Orca服务器.md)。在 Mac mini、家用服务器或云虚拟机上保持 Orca 运行，用笔记本电脑或[手机](62-移动端配套应用.md)连接。笔记本电脑休眠时，智能体会继续工作。
- [SSH](52-SSH工作树.md)。在任意 SSH 主机上运行工作树，操作界面保留在笔记本电脑上。
- [云虚拟机](51-Orca的运行方式.md#4-cloud-vms-per-workspace-environments)。使用你已接入的服务（如 Fly、Modal 或 Vercel Sandbox），为每个工作树分配独立沙盒或虚拟机。

在该机器上安装 `git` 和智能体 CLI 并登录，笔记本电脑上的登录状态不会自动转移。然后，从已推送的分支新建工作树，告诉智能体从哪里继续，例如 _“继续这个分支上的工作，先阅读最近的提交和仍处于打开状态的 PR。”_

<a id="move-your-routines"></a>

### 迁移例行任务

在远程 Orca 服务器上，将每个 Conductor 例行任务重新创建为 [Orca 自动化任务](58-定时自动化.md)。这样笔记本电脑关机后，任务仍会按计划运行。

<a id="related"></a>

## 相关文档

- [第一次同时运行三个智能体](03-第一次同时运行三个智能体.md)
- [工作树](05-工作树.md)
- [智能体会话历史](24-智能体会话历史.md)
- [Orca 的运行方式](51-Orca的运行方式.md)
- [故障排查](74-故障排查与常见问题.md)

---

[上一篇 · 第一次同时运行三个智能体](03-第一次同时运行三个智能体.md)  ·  [下一篇 · 工作树](05-工作树.md)
