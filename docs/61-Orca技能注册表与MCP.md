# Orca 技能注册表与 MCP

[全部文档](../README.md) · 命令行与自动化 · 61 / 75 · [英文原文](https://orca.dev/docs/cli/skills)

> 使用 npx skills add 安装 Orca 智能体技能。轻量的混合式入口通过 orca skills get 加载与版本匹配的指南，Orca 更新这些入口时无需使用 npx。

Orca 提供可安装到智能体技能目录的**技能**。公开安装包采用**混合式技能入口**，用简短的 `SKILL.md` 文件告诉智能体何时使用 Orca，以及如何从当前运行的 CLI 加载完整指南。命令选项随可执行文件提供，与应用版本始终一致。

<a id="installable-orca-skills"></a>

## 可安装的 Orca 技能

用 `npx skills add` 指定 Orca 公开仓库和技能名称。默认的智能体设置通常安装 `orca-cli`、`orca-computer-use` 和 `orchestration`。

`npx skills add` 需要 [Node.js 22.20 或更高版本](https://github.com/vercel-labs/skills#quick-start)。

| 技能 | 安装命令 | 用途 |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| [`orca-cli`](#orca-cli) | `npx skills add https://github.com/stablyai/orca --skill orca-cli --global` | 工作树、终端、文件、自动化和内置浏览器。 |
| [`orchestration`](#orchestration) | `npx skills add https://github.com/stablyai/orca --skill orchestration --global` | 多智能体运行、任务、受监督的执行智能体、消息和决策关卡。 |
| [`orca-computer-use`](#orca-computer-use) | `npx skills add https://github.com/stablyai/orca --skill orca-computer-use --global` | 通过辅助功能树和安全的界面操作控制桌面应用。 |
| [`orca-linear`](#orca-linear) | `npx skills add https://github.com/stablyai/orca --skill orca-linear --global` | 使用 `orca linear` 读写 Linear 工单。 |
| [`orca-emulator`](#orca-emulator) | `npx skills add https://github.com/stablyai/orca --skill orca-emulator --global` | 控制 iOS 模拟器。 |
| [`orca-emulator-android`](#orca-emulator-android) | `npx skills add https://github.com/stablyai/orca --skill orca-emulator-android --global` | 通过 adb 操作 Android 模拟器或设备。 |
| [`orca-per-workspace-env`](#orca-per-workspace-env) | `npx skills add https://github.com/stablyai/orca --skill orca-per-workspace-env --global` | 为每个工作区配置环境配方（`orca.yaml`）。 |
| [`orca-plugin-authoring`](#orca-plugin-authoring) | `npx skills add https://github.com/stablyai/orca --skill orca-plugin-authoring --global` | 构建、调试和发布 Orca 插件。 |

<a id="hybrid-stubs-vs-the-live-guide"></a>

## 混合式入口和实时指南

运行 `npx skills add` 后，智能体会看到一段简短的入口说明，要求执行以下步骤。

1. 解析当前会话的 CLI 可执行文件（依次考虑 `ORCA_CLI_COMMAND`、`orca-dev`、Linux 上的 `orca-ide`，其余情况用 `orca`）。
2. 使用 `orca skills get <topic>` 加载完整指南（需要长版指南时加 `--full`）。
3. 运行 `skills get` 时不要加 `--json`（它会将指南转义成一行）。其他命令优先使用 `--json`，不要凭记忆猜测选项。

```bash
orca skills list
orca skills get orca-cli
orca skills get orchestration --references
orca skills get orchestration --reference recovery-and-cleanup
orca skills get orchestration --full
```

指南会在相应操作的执行条件处列出按需查阅的参考资料。用 `--reference <name>` 可单独输出某份资料，让智能体只需读取核心指南和该文档，节省上下文。`--references` 列出可用名称。可以使用短名（`recovery-and-cleanup`），也可以按指南中的写法（`references/recovery-and-cleanup.md`）。`--full` 仍会输出核心指南和所有参考资料。

脚本需要结构化指南时加 `--json`，智能体直接阅读普通 Markdown 即可。`skills show` 是 `skills get` 的别名。

<a id="keep-skills-up-to-date"></a>

## 保持技能为最新版本

Orca 能自行更新自带技能，无需 `npx`、Git、Node 或网络。只有文件夹中仅包含 `SKILL.md`，且内容与 Orca 曾发布的版本一致，才会被视为未修改的 Orca 副本。只有这类副本会被原地重写，包括共享位置 `~/.agents/skills/<name>`，或智能体技能目录中的实际文件夹，例如 `~/.claude/skills/<name>`。其他副本会原样保留，并提示 **This copy differs from Orca's**（此副本与 Orca 的副本不同）或 **A different skill uses this name**（其他技能占用此名称）。Orca 不会删除并非由它创建的文件夹。

当你使用的 Orca 版本 随附了某个已安装技能的新版本时，应用会执行以下操作。

- 显示**有可用更新**的提示和徽标。更新只处理已有该技能的位置，不会为其他智能体新增技能。
- 打开 **Update skills**（更新技能），列出所有位置和对应操作，包括 **No change**（无变化）、**Update**（更新）、**Link**（创建链接）或 **Update skipped**（跳过更新）及跳过原因。保留的副本可以选择 **Replace**（替换），默认关闭。替换时先将该副本移到 `~/.agents/.orca-skill-backups/`，再将 Orca 的副本放到原位置。
- 严格执行你检查过的计划。如果打开对话框后文件夹发生变化，该技能会显示 **Needs attention**（需要留意），不会向该位置写入任何内容。
- 逐一显示技能更新结果，例如先显示 **Updated**（已更新），接着显示 **Update skipped: This copy differs from Orca's**（已跳过更新，此副本与 Orca 的副本不同）。运行时在状态栏显示进度。

以上功能适用于本机安装的技能。应用暂不检查 WSL 项目、SSH 主机和配对 Orca 服务器，请在这些环境中运行 `orca skills update`。

无图形界面的主机（SSH、容器、CI、`orca serve`）请使用 CLI。它在执行命令的机器上使用相同的安装规划逻辑，**无需**运行 Orca 应用。

```bash
orca skills install                                      # list installable names
orca skills install --skill orca-cli --skill orchestration
orca skills install --skill orca-cli --agent claude,codex
orca skills update --all --dry-run                       # what would change, and the plan digest
orca skills update --all
orca skills update --all --force                         # also replace copies left alone (backup kept)
```

- 范围默认是**全局**，传入 `--local` 可限定为当前项目（Orca 只会向项目已有的智能体文件夹创建链接）。
- 目标包括 Orca 在主机上检测到的智能体和共享 `.agents/skills` 文件夹。用 `--agent <name>[,<name>…]` 选择智能体（仍可用 skills CLI 的标识，如 `claude-code`），或用 `--agent universal` 仅选择共享文件夹。
- `update` 仅处理已有技能的位置。`install` 则会新增技能，包括为新检测到的智能体安装。
- `--dry-run` 仅输出计划和摘要，不写入。实际运行时会重新生成计划，只在计划仍匹配时写入。
- `--json` 适用于预演和实际运行。如果某个位置操作失败或在运行期间发生变化，退出码为 1。保留原样的文件夹仅产生警告。

<a id="install-and-delete-from-the-skills-page"></a>

## 从技能页面安装和删除

应用内安装要求选择工作区时，可按工作区名称或类型（**工作树**或**文件夹**）搜索。智能体选择器将 Orca 始终包含的目录与可选的额外智能体目录分开显示，方便继续之前核对实际安装位置。

移除扫描到的技能时，打开其操作菜单并选 **Delete…**（删除）。批量删除时，打开页面的 **More actions**（更多操作）菜单，选 **Delete skills…**，再选中符合条件的结果。确认前 Orca 会说明某些副本无法删除的原因，例如内置、由插件管理、只读或位于允许移除的技能文件夹以外。**Manage installs**（管理安装）是独立的功能，负责管理通过共享链接安装的副本。

<a id="share-private-skills-between-hosts"></a>

## 在主机间共享私有技能

打开 **Skills → Share skills**（技能 → 共享技能），可以通过一个不公开列出、可撤销的链接发布单个技能或技能包。发布需要 Orca 账号。请先检查包含的文件、脚本、可执行文件、摘要及可选发行说明。已发布的每个版本都不可变，后续本地编辑不会悄悄改变接收者安装的内容。

任何持有效链接的人都能免登录查看和安装所分享的技能，请像保管凭据一样保护链接。接收者先核对具体版本，选择全部或部分技能，再为本机、已配对的 Orca 运行时、WSL 或 SSH 主机选择全局或工作区范围。对于你修改过的本地副本，以及由其他方式安装的本地副本，Orca 默认都会保留。只勾选你愿意丢弃并替换的副本。用 **Skills → Manage installs** 更新、回滚或移除 Orca 安装的副本，用 **Settings → Share Skills** 复制或撤销有效链接。撤销会阻止后续访问，已安装的副本仍会保留。

另有一项默认关闭的独立权限 **Settings → Share Skills → Allow agents and the Orca CLI to publish skill links**（允许智能体和 Orca CLI 发布技能链接）。开启后，智能体可以通过 CLI 发布明确指定的一组技能。

```bash
orca skills installed --json
orca skills share --skill frontend --skill testing --bundle-name "Team Toolkit" --json
```

`skills installed` 返回安全的选择器，不会暴露本地路径。`skills share` 仅接受准确的发现 ID 或无歧义的名称，不接受任意路径或 `--all`。

<a id="orca-cli"></a>

## orca-cli

```bash
npx skills add https://github.com/stablyai/orca --skill orca-cli --global
```

安装后，使用 `orca skills get orca-cli` 加载与当前版本匹配的命令指南。参见 [Orca CLI](55-OrcaCLI概览.md)。

<a id="orchestration"></a>

## orchestration

```bash
npx skills add https://github.com/stablyai/orca --skill orchestration --global
```

需要智能体通过运行、任务、受监督的执行智能体和决策关卡来协调其他智能体时使用。参见[编排](57-多智能体编排.md)。更改编排状态前务必先加载 `orca skills get orchestration --full`，旧的 `orchestration run` 命令已停用。

<a id="computer-use"></a>

<a id="orca-computer-use"></a>

## orca-computer-use

```bash
npx skills add https://github.com/stablyai/orca --skill orca-computer-use --global
```

需要智能体查看和操作本机桌面应用窗口时使用。参见[操作计算机](59-操作计算机.md)。

<a id="orca-linear"></a>

## orca-linear

```bash
npx skills add https://github.com/stablyai/orca --skill orca-linear --global
```

智能体更改工单前应加载 `orca skills get orca-linear`。指南涵盖 `issue --full`、`save-issue`、`list-issues`、关联关系、完成时添加附件及评论的流程，以及处理不可信工单的规则。已有的 `linear-tickets` 安装仍可识别。参见 [CLI 参考 → Linear](56-OrcaCLI命令参考.md#linear)。

<a id="orca-emulator"></a>

## orca-emulator

```bash
npx skills add https://github.com/stablyai/orca --skill orca-emulator --global
```

需要智能体在 Orca 内通过 `orca emulator` 命令控制 iOS 模拟器时使用。

<a id="orca-emulator-android"></a>

## orca-emulator-android

```bash
npx skills add https://github.com/stablyai/orca --skill orca-emulator-android --global
```

适用于通过 adb 连接的 Android 虚拟设备（AVD）或实体设备，支持列出和启动、点按、滑动、输入、硬件按键、安装和启动应用、权限、辅助功能树及 logcat。使用 `orca skills get orca-emulator-android` 加载详情。

<a id="orca-per-workspace-env"></a>

## orca-per-workspace-env

```bash
npx skills add https://github.com/stablyai/orca --skill orca-per-workspace-env --global
```

在 `orca.yaml` 中配置或调试工作区独立环境配方时使用。参见 [Orca 的运行方式](51-Orca的运行方式.md#4-cloud-vms-per-workspace-environments)。

<a id="orca-plugin-authoring"></a>

## orca-plugin-authoring

实践示例见[构建主题并发布到自定义目录](44-构建插件和插件目录.md)。

```bash
npx skills add https://github.com/stablyai/orca --skill orca-plugin-authoring --global
```

需要智能体创建、调试、测试或发布 Orca 插件时使用，支持主题、语法、自定义编辑器、TSX 组件面板和后台工作进程命令。使用 `orca skills get orca-plugin-authoring` 加载。参考资料（组件、主机 API、事件、清单字段和 CLI）由当前运行的 Orca 生成。

<a id="discovery-sources"></a>

## 技能发现来源

Orca 的技能界面会扫描 Claude、Codex、Agent Skills 和 **OMP**（`~/.omp/agent/skills`）的技能安装目录。放在这些位置的技能会自动显示，无需手动创建符号链接。

<a id="add-your-own-skills"></a>

## 添加自己的技能

凡是含有 `skills/<name>/SKILL.md` 文件的仓库都可通过 `npx skills add` 安装。让智能体使用内部仓库，即可获得企业专用功能。

<a id="mcp-servers"></a>

## MCP 服务器

模型上下文协议（MCP）服务器向兼容的智能体提供外部工具。请在 **Settings → MCP servers** 中添加服务器。如果你的 Orca 有 Skills 页面，请改用 **Settings → Skills & MCP**。添加后，所选智能体的新会话即可使用这些工具。参见 [MCP 服务器](23-MCP服务器.md)。

---

[上一篇 · 工作树检查点](60-工作树检查点.md)  ·  [下一篇 · 移动端配套应用](62-移动端配套应用.md)
