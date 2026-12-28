# WSL 主机

[全部文档](../README.md) · 远程运行与 SSH · 54 / 75 · [英文原文](https://orca.dev/docs/wsl-hosts)

> 在 Windows 的 WSL 发行版中原生运行项目的 Git、文件操作和终端。

在 Windows 上，Orca 可以将 WSL 2 发行版用作主机。Orca 在发行版内部运行一个小型 Orca 服务器，使该主机上项目的 Git 操作、文件访问和终端都能在 Linux 中原生运行，无需经由 Windows 路径。

> **仅适用于 Windows。** WSL 主机需要 Windows 版 Orca 和 WSL 2 发行版。列表中也会显示 WSL 1 发行版，但它们无法用作主机。

<a id="turning-wsl-hosts-on-or-off"></a>

## 开启或关闭 WSL 主机

WSL 主机默认开启。开关位于 **Settings → Remote hosts**（设置 → 远程主机）的 **WSL hosts**（WSL 主机）区域，名为 **WSL distros as hosts**（将 WSL 发行版用作主机）。

关闭开关后：

- 无法添加新的 WSL 主机。
- 无法将项目迁移到 WSL 主机上。
- Orca 不会主动连接已保存的 WSL 主机。在手动连接之前，主机上的项目、终端和文件预览不会加载，打开终端也不会触发连接。
- 对于已保存的主机，只要点击 **Connect**（连接）、**Start**（启动）或侧边栏中相应项目旁的标记手动连接，就可继续使用其项目。如果发行版已停止，连接时会将其启动。之后，在本次会话剩余的时间内，该主机可以自动重连。

<a id="adding-a-distro"></a>

## 添加发行版

1. 打开 **Settings → Remote hosts**，在 **WSL hosts** 区域点击 **Add WSL distro**（添加 WSL 发行版）。也可以从 **Add a project**（添加项目）进入，选择 **Add remote host… → Add WSL distro**（添加远程主机… → 添加 WSL 发行版）。
1. 选择一个发行版。每个发行版都会显示 **Running**（运行中）或 **Stopped**（已停止）状态。
1. 点击 **Add host**（添加主机）。

已停止的发行版也可以添加。这时按钮显示 **Start and add**（启动并添加），Orca 会先启动发行版。首次设置会在发行版内安装并启动 Orca 服务器，可能需要一分钟。

<a id="connect-on-launch"></a>

## 启动时连接

每台已保存的主机都有一个 **Connect on launch**（启动时连接）开关，默认开启。开启后，如果发行版已在运行，Orca 就会在启动时连接该主机。Orca 绝不会仅为启动时连接而启动已停止的发行版。若要启动已停止的发行版，可以点击 **Start**、在主机上打开终端或点击 **Connect**。如果已关闭 WSL 主机功能，请先连接主机，此时打开终端不会连接或启动它。

<a id="moving-wsllocalhost-projects-onto-a-host"></a>

## 将 `\\wsl.localhost` 项目迁移到主机

从 `\\wsl.localhost\<distro>\…` 路径打开的项目，在迁移前仍通过 Windows 运行。要手动迁移，请在侧边栏的项目菜单中选择 **Move to &lt;distro&gt; host…**（迁移到对应的发行版主机…）。

发行版运行时，Orca 也可能显示一张卡片，询问是否将项目迁到该主机。选择 **Not now**（暂不迁移）可隐藏卡片一周，一周后 Orca 会再次询问，绝不会直接迁移。选择 **Don't ask again**（不再询问）后，Orca 不会再为这个发行版发出提示。

开启 WSL 主机功能后，Orca 还可以自动迁移某个发行版的项目，但前提是发行版已在运行，且项目的终端、智能体和自动化任务均已空闲。它绝不会为此启动已停止的发行版，也不会迁移你选择过 **Not now** 或 **Don't ask again** 的发行版中的项目。

从 `\\wsl.localhost` 路径添加新文件夹时，**Add a project** 对话框会询问是否将该发行版用作主机。如果该发行版已经是主机，对话框则会询问是否直接在该主机上添加项目。

WSL 主机只能在 Orca 桌面应用中运行。Windows 上的 `orca serve` 无法迁移项目，也无法打开桌面应用已迁移到 WSL 主机的项目。如需从另一台计算机访问这些项目，请[使用桌面应用作为服务器](53-远程Orca服务器.md#desktop-app-or-orca-serve)。

<a id="bots-on-wsl"></a>

## WSL 上的机器人

在 Windows 上创建的机器人使用安装在 Windows 中的智能体，WSL 内的登录状态对它无效。如果你在某个发行版中登录了智能体，创建机器人时请将该发行版的 WSL 主机选为运行计算机。

如果新项目的默认主机是 WSL 主机，或者 Windows 运行时的默认环境是 WSL 发行版，那么当对应主机已连接且可运行机器人时，New bot（新建机器人）会自动选中该主机。否则，新建机器人界面会默认选择本机，并说明原因。

<a id="first-setup-downloads-node"></a>

## 首次设置时下载 Node

发行版中的 Orca 服务器使用固定版本的 Node 运行时，Orca 会在首次设置时将它上传到发行版中。压缩包约为 55 MB。为了加快首次设置速度，Orca 会在启动约一分钟后在后台下载它，但前提是已开启 WSL 主机功能，且计算机上至少注册了一个用户的 WSL 发行版。没有 WSL 的计算机不会下载此文件。若后台下载失败，会在首次连接时重新下载。

---

[上一篇 · 远程 Orca 服务器](53-远程Orca服务器.md)  ·  [下一篇 · Orca CLI 概览](55-OrcaCLI概览.md)
