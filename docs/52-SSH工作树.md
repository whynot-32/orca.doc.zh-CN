# SSH 工作树

[全部文档](../README.md) · 远程运行与 SSH · 52 / 75 · [英文原文](https://orca.dev/docs/ssh)

> 通过 SSH 在远程 Linux、macOS 或 Windows 机器上运行编程智能体和 Git 工作树，使用托管 Orca 服务器、端口转发和多因素认证。

Orca 可以通过 SSH 操作远程计算机上的智能体。耗时较长的构建、GPU 主机上的工作以及任何不适合在笔记本电脑上执行的任务，都可以用这种方式处理。

> **四种运行模式之一。** SSH 是让智能体使用远程计算资源的一种方式。关于本地运行、自托管服务器和临时虚拟机，请参阅 [Orca 的运行方式](51-Orca的运行方式.md)。

[![SSH 远程工作区。智能体在远程主机上运行，编辑器和差异视图保留在本地。](../assets/images/ssh-demo.jpg)](../assets/videos/ssh-demo.mp4)

[▶ 播放本地演示视频（MP4）](../assets/videos/ssh-demo.mp4)

*SSH 远程工作区。智能体在远程主机上运行，编辑器和差异视图保留在本地。*

<a id="add-an-ssh-target"></a>

## 添加 SSH 目标

1. 打开 [Settings → Remote hosts](71-设置参考.md)。
1. 点击 **Add host**（添加主机）。主机表单会在独立的模态对话框中打开，不会嵌在列表下面。因此即使主机列表很长，也能方便地访问主机字段、**Advanced**（高级）和保存按钮。新增目标时，保存按钮显示为 **Add host**（添加主机），编辑时则显示为 **Save changes**（保存更改）。编辑目标使用同一个对话框，显示目标名称和 `user@host:port`。
1. 填写主机、用户和端口，也可以指定身份文件。若要从 `~/.ssh/config`（包括通过 `Include` 引入的文件）自动填充这些字段，请关闭表单，打开侧边栏顶部的 **Add project**（添加项目）。在主机选择器中依次选择 **Add remote host… → Add SSH host → Fill from ~/.ssh/config…**，选取一台主机，然后点击 **Save**（保存）。已保存在 Orca 中的主机会显示 **In Orca**（已在 Orca 中）标记。也可以在选择器中一次添加所有新主机。
1. 如果密钥受口令保护，Orca 会在首次连接时提示输入口令。
1. 保存后，前往 **Settings → Remote hosts**，打开目标主机的 **⋯** 菜单，选择 **Test connection**（测试连接）验证是否能连通。

添加或编辑表单有未保存的改动时，点击表单外部不会将其关闭，以免误触丢失已填内容。若要放弃改动，可使用 Escape、Cancel（取消）或 ×。

对于已有的计算机，Orca 不会重复添加目标。当 Orca 在启动时、通过 **Add all**（全部添加）或从设置中导入 `~/.ssh/config` 时，它会询问 OpenSSH（`ssh -G`）每个新别名实际连接的位置，包括主机、端口、用户及跳板机或代理命令。若某个别名与已保存的目标指向同一位置，Orca 会跳过它，并在选择器中标记为 **In Orca**。端口、用户、`ProxyJump` 或 `ProxyCommand` 不同时，仍视为独立目标。主机名不区分大小写，SSH 用户名保留大小写。未设置 `HostName` 的别名使用别名本身进行连接，只有将 `HostName` 设置为对应的 IP 地址时，才会匹配该 IP 目标。Orca 不通过 DNS 解析名称。若 `ssh -G` 不可用，则仅按别名匹配。

导入时只读取 `Host` 块。Orca 会添加 `Host` 行上的每个具体别名，跳过带有 `*`、`?` 或 `!` 的模式。`Match` 块不会添加目标。遇到 `Match` 行时，上方的 `Host` 块即告结束，此后的各行都会被忽略，直到遇到下一行 `Host`。自行写入 SSH 配置块的工具，可以用 `Match originalhost <name>` 替代 `Host <name>`，让某台机器不被导入。Orca 会在解析之前原地展开 `Include` 文件，因此即使 `Include` 行位于 `Match` 块内，被包含文件中的 `Host` 块仍会被导入。

当你在设置中或用 `orca host rm` 移除从 `~/.ssh/config` 导入的目标后，被动导入（启动时、**Sync ~/.ssh/config** 或 **Add all**）不会再自动添加该别名。若要找回，请选择 Settings → Remote hosts 下的 **Restore removed hosts…**（恢复已移除的主机…）。

<a id="host-key-verification"></a>

## 主机密钥验证

对于内置 SSH 连接，Orca 会根据当前实际生效的 OpenSSH `known_hosts` 文件和此前保存的密钥进行核验。已有匹配记录的主机会直接连接。按默认策略，Orca 会在第一次接触主机时接受并记住主机，同时显示其指纹。配置 `StrictHostKeyChecking yes` 会拒绝未知主机，设为 `no` / `off` 则会接受主机但不保存信任记录。

如果密钥发生变化、已被吊销，或密钥类型与预期不符，Orca 会在索要密码或密钥口令之前拒绝连接。如果你有意重建或重新部署了主机，请先核实新指纹，再遵循错误提示中的恢复步骤。若 `known_hosts` 记录不匹配，Orca 会提供适用的 `ssh-keygen -R` 命令，需要时会包含用方括号括起的主机名以及端口。

<a id="use-a-target"></a>

## 使用 SSH 目标

创建工作树时，将 Local（本地）改为某个 SSH 目标。Orca 会执行以下操作。

- 在远程主机上创建 Git 工作树。
- 通过 SSH 连接在远端运行智能体。
- 同步文件事件，让编辑器、差异视图和浏览器保持接近本地的使用体验。

首次连接时，Orca 会通过你自己的 SSH 连接在主机上安装由 Orca 管理的服务器。可以在设置的 **Orca on your SSH hosts**（SSH 主机上的 Orca）下查看这些服务器。代码和文件保留在原处，只有 Orca 的项目、标签页和终端列表会迁到主机上。

由于 Orca 管理的服务器运行在 SSH 主机上，只要主机、客户端和智能体都支持结构化会话，就可以用[结构化聊天界面](22-聊天界面（原生聊天）.md)打开会话，智能体在 SSH 主机上运行。如果通过 SSH 直连且未使用 Orca 托管服务器，会话会使用基于终端的聊天界面或直接使用终端。所选智能体或启动方式不支持结构化会话时也是如此。

<a id="advanced-connection-options"></a>

## 高级连接选项

如果主机需要代理、跳板机，或要单独调整 SSH 多路复用设置，请打开 **Settings → Remote hosts**，编辑目标并展开 **Advanced**（高级）。Orca 默认启用 **Reuse SSH connection for faster setup**（复用 SSH 连接以加快设置）。该功能在 macOS 和 Linux 上使用 OpenSSH 连接复用，免去每条设置命令重新进行 SSH 握手的开销。仅当主机的 SSH 策略拒绝复用会话时才需关闭。

**Reconnect on launch**（启动时重新连接）默认开启，退出时仍连接的主机会在 Orca 启动时重新连接。对于只想按需连接的主机（如经常休眠或离线的机器），可以关闭此选项。这样，Orca 启动时会让该主机及通过它访问的所有 Orca 服务器保持断开，相关工作区会显示 **Connect**（连接），直到你主动连接。在此之前，该主机上的定时自动化任务会被跳过。

<a id="passphrases"></a>

## 密钥口令

口令在 Orca 会话期间保存在内存中，关闭 Orca 即可清除。也可以在 SSH 设置中选择更长的有效期（TTL）。

<a id="multi-factor-sign-in"></a>

## 多因素登录

内置连接支持要求验证码或其他键盘交互提示（一次性密码、MFA 验证等）的主机。Orca 会将提示转达给你，再将你的回答转发给主机。如果提示出现在脚本化的设置步骤中，Orca 会等到可供你回答的步骤再显示提示，避免连接因此失败。

如果内置客户端与主机之间没有兼容的 SSH 算法，Orca 会通过系统的 `ssh` 重试，使用该版本配置的算法。

<a id="status"></a>

## 状态

远程工作树的状态标签会实时显示 SSH 状态。绿色表示已连接，黄色表示正在重连，红色表示已断开。SSH 主机仍在连接时，Orca 可以根据**持久化的本地元数据**列出工作区，避免实时数据提供程序就绪前侧边栏一片空白。连接稳定后，这些条目会按照远端的实际状态刷新。断开连接不会终止正在运行的智能体。Orca 会重新连接并再次附加到会话，重放滚动输出，并根据渲染画面恢复全屏应用窗格，避免显示空白或碎片。在已恢复的 SSH 终端重新连接期间，输入的按键会保留。主机掉线时，受影响的工作区卡片上可能直接显示 **Connect**（连接）或重连控件，无需打开终端浮层或在状态栏中寻找入口即可恢复。如果 SSH 连接因“Multiplexer disposed”（多路复用器已释放）之类的错误中断，Orca 会自动恢复，避免窗格卡住直至重启。智能体状态（工作中、空闲、受阻）会通过 SSH 像本地一样传递，因此侧边栏和[智能体动态](65-智能体动态.md)会实时反映远程智能体的状态。

<a id="sessions-across-app-close"></a>

## 关闭应用后保留会话

关闭桌面应用不再终止远程 PTY 会话。这些会话位于主机上由 Orca 管理的服务器中，因此即使关闭笔记本电脑上的 Orca 也能保留。重新打开应用并连接目标后，会话会以**已附加**（attached）状态恢复到原有标签页，回滚历史完整保留。托管服务器上的结构化聊天在生成回复或等待问题答复时会让服务提供程序保持加载，因此桌面端断开后，审批请求仍会保留。与主机失去联系并不能说明工作已经停止，请先检查主机状态，再决定是否在同一工作树中启动第二个智能体。

<a id="reconnect-and-restart"></a>

## 重新连接与重启

SSH 重连和应用重启后，已打开的文件、活动中的智能体标签页，以及暂停的 Claude 或 Codex 会话的恢复提示都会保留，工作区会恢复为离开时的样子。连接中断期间输入的按键会在连接恢复后按顺序送达，每个按键只发送一次。窗格的回滚历史和尺寸也会保留。托管服务器更新后，已打开的标签页会重新连接。很久以前关闭的标签页不会再以空 shell 的形式重新出现。若已关闭某棵 SSH 工作树的最后一个标签页，再点击该工作树会打开一个新终端。

会输出文字的 shell 启动文件、包含数万个条目的文件夹和 64 位 ARM Linux 服务器都不再导致连接失败或中断。如果两台计算机中存在相同的路径，文件、浏览器标签页、链接及拖放操作仍会留在各自所属的计算机上。

<a id="the-orca-cli-on-an-ssh-host"></a>

## SSH 主机上的 orca CLI

默认情况下，在 SSH 主机上执行的 `orca` 命令只能访问该主机自己的终端和编排消息。远端智能体仍可向派发它的协调者汇报，但不能访问你的其他主机、桌面控制功能、账号或设置。若要让远端智能体使用这台 SSH 主机工作区中的浏览器标签页，请打开 Settings → Remote hosts，编辑该主机，在 Advanced（高级）中开启 **Browser tab control**（浏览器标签页控制）。自 v1.4.224 沿用的终端没有 `orca`。请在同一主机上打开新终端运行 `orca` 命令。

如果删除 SSH 工作区时 Orca 无法在主机上删除它，选择 **Remove from Orca**（从 Orca 中移除）即可将它从应用中移除，同时保留主机上的文件。

<a id="downloading-remote-files-and-folders"></a>

## 下载远程文件和文件夹

在 SSH 工作树的文件浏览器中单击右键。

- **File → Download**（文件 → 下载）打开系统保存对话框，将文件复制到笔记本电脑上。
- **Folder → Download Folder**（文件夹 → 下载文件夹）递归下载到你选定的文件夹中，仅桌面端支持。

Orca 使用与当前连接相同的 SSH 传输通道。只有连接声明支持递归文件夹传输（通常为完整的 SFTP）时，才会显示下载文件夹的选项。仅使用系统 OpenSSH 传输的连接仍可能支持下载**文件**，但不显示 **Download Folder**。

下载功能仅桌面端可用。由于依赖 Electron 的保存对话框，Web 客户端不提供 Download 操作。

<a id="open-a-remote-workspace-in-vs-code-cursor-or-zed"></a>

## 在 VS Code、Cursor 或 Zed 中打开远程工作区

对于 SSH 工作树，如果你配置的应用是 VS Code、VS Code Insiders、Cursor 或 Zed（`code` / `code-insiders` / `cursor` / `zed`，或指向这些启动程序的直接路径），工作树菜单中的 **Open in**（打开方式）列表可以将远程路径交给能自行连接 SSH 主机的编辑器。

1. 在 **Settings → General → Workspaces → Open in** 中配置编辑器，使其出现在列表中，可用预设或自定义命令。
1. 右键单击 SSH 工作树（或打开工作树的更多菜单），选择 **Open in**，再选择编辑器。
1. Orca 会针对相应主机和工作树路径启动编辑器。菜单项旁可能显示 **Remote SSH** 标记。
   - VS Code 和 Cursor 使用 Remote-SSH，命令形式为 `--remote ssh-remote+<host> <path>`。若主机使用非 22 端口，需要在本地 SSH 配置中为其设置别名。
   - Zed 使用 SSH 网址 `zed ssh://[user@]host[:port]/<path>`，因此自定义端口无需别名。若手动添加的主机使用身份文件、跳板机或代理命令，仍需设置别名，因为网址无法携带这些参数。

**此远程打开方式不支持**其他编辑器、复合 shell 命令，或通过当前正在使用的**远程 Orca 服务器**运行时打开（这些选项仍为 **Local only**，即仅限本地）。Finder / 文件资源管理器选项仅用于本地路径。

<a id="kerberos--gssapi"></a>

## Kerberos / GSSAPI

如果 OpenSSH 配置中的某台主机设置了 `GSSAPIAuthentication yes`，Orca 会优先为该目标使用**系统 OpenSSH** 传输方式，因为内置的 ssh2 客户端不支持 GSSAPI。连接前请确保已有有效的 Kerberos 票据（通过 `kinit` 或组织的 SSO 获取）。手动添加的目标若配置为使用系统 SSH，也可以开启 GSSAPI。

从配置导入的主机无需单独打开“Kerberos 模式”开关，导入过程和 `ssh -G` 会传递该标记。

<a id="fido2--security-keys"></a>

## FIDO2 / 安全密钥

硬件支持的 OpenSSH 身份（`ed25519-sk`、`ecdsa-sk`，包括由 SSH 代理提供的安全密钥）也使用**系统 OpenSSH**，内置 ssh2 客户端无法处理。Orca 会从身份文件中检测密钥类型，并将连接交给操作系统的 OpenSSH 可执行程序，以便触摸确认和 PIN 提示照常工作。普通 Ed25519、ECDSA 和 RSA 密钥继续使用内置传输方式。如果本机没有 OpenSSH，这些 FIDO2 目标必须等到安装 OpenSSH 且程序位于 `PATH` 中（或 Windows、macOS、Linux 的常用位置）后才能通过身份验证。

<a id="managed-orca-server"></a>

## 由 Orca 管理的服务器

第一次连接时，Orca 会在主机上配置自己的服务器。此服务器使用 Orca 随附并负责更新的固定版本运行时，因此主机上的 Node 版本不符或缺少构建工具也不再导致连接失败。这项功能自动生效，无需通过设置开启。

如果你的计算机和主机都无法下载 Node.js 运行时，连接错误中会提供 **Use a Node.js mirror…**（使用 Node.js 镜像…）选项。检查或替换预填的镜像地址，然后选择 **Save and retry**（保存并重试）。Orca 会用预先固定的校验和验证每次下载。如果配置的镜像也失败，请先打开 **Settings → Advanced → Network** 修正镜像地址，再重新连接。

- 空白主机会完成设置并连接到它的托管服务器。
- 如果主机已有 Orca 项目，但没有打开的终端，下次连接时会将项目、文件夹、项目组和已打开的编辑器标签页迁至托管服务器。
- 由 v1.4.224 留下的运行中终端，在升级和重连后仍会在原有标签页中工作。该主机的新终端会在托管服务器上打开。
- 若主机无法运行托管服务器，Orca 不再回退到旧版 SSH 运行时。连接会失败并说明原因，**Settings → SSH Hosts** 中也会显示。若要继续连接该主机，需要使用较旧版本的 Orca。

在 **Settings → Orca on your SSH hosts** 中可以管理每台服务器，查看版本和正在运行的终端，执行 **Update**（更新）或 **Roll back**（回滚），通过 **Recover**（恢复）处理被中断的更新，或选择 **Stop…**（停止…）/ **Forget…**（忘记…）。若仍有终端运行，选择 **Update anyway**（仍然更新）即可在不关闭终端的情况下更新服务器。CLI 也提供对应操作 `orca environment status|update|rollback|recover|stop|forget`，详见 [CLI 参考](56-OrcaCLI命令参考.md#automations-environments-and-hooks)。

<a id="alpine-linux-hosts"></a>

### Alpine Linux 主机

Orca 的托管服务器需要 `libstdc++`，Alpine 默认安装中不含此库。请以 root 身份在主机上运行 `apk add libstdc++`，然后重新连接。

<a id="runtime-choices"></a>

### 运行时选项

旧版针对各主机的 **Runtime**（运行时）选择器（Auto / Orca-managed Node / Host Node）和仅限中继的生命周期设置均已移除。现在每个 SSH 连接都使用由 Orca 管理的服务器。如果主机无法运行该服务器，例如操作系统或 CPU 不受支持、主目录挂载为 `noexec`，或 SSH 服务器拒绝端口转发，Orca 会在 **Settings → SSH Hosts** 中说明连接失败的原因，不会静默回退。

<a id="linux-hosts-needing-native-build-tools"></a>

### 需要原生构建工具的 Linux 主机

如果没有适用于该 Linux 主机的预编译 `node-pty` 原生二进制文件，Orca 会在主机上编译它。此时需要 **make**、**C++ 编译器**和 **python3**。

- Debian/Ubuntu 使用 `sudo apt-get install -y build-essential python3`
- Fedora/RHEL 使用 `sudo dnf install -y make gcc gcc-c++ python3`
- SLES/openSUSE 使用 `sudo zypper install -y make gcc gcc-c++ python3`（在 SLES 15 / openSUSE Leap 15 上，安装 `gcc13 gcc13-c++` 或更高版本，并将 `CC` / `CXX` 或 `/usr/bin/g++` 指向这个版本，因为 Node 24 的原生扩展要求 GCC 12.2 或更高版本）
- Alpine 使用 `sudo apk add build-base python3`
- Arch 使用 `sudo pacman -S --needed base-devel python`

安装好工具后，请重新连接，让 Orca 构建原生模块。

<a id="windows-hosts"></a>

## Windows 主机

Orca 支持将 Windows PC 用作 SSH 主机。OpenSSH Server 要求 Windows 10 版本 1809 或更高版本，或 Windows Server 2019 及以上版本。如果这台 PC 已经运行 Orca 桌面应用，通常使用[远程 Orca 服务器](53-远程Orca服务器.md)更简单，因为无需配置 OpenSSH Server。若希望使用 SSH，请先在该 PC 上完成一次性设置。微软的 [Windows OpenSSH 入门指南](https://learn.microsoft.com/windows-server/administration/openssh/openssh_install_firstuse)详细介绍了各个步骤。

<a id="1-install-openssh-server"></a>

### 1. 安装 OpenSSH Server

在“设置”的**可选功能**中安装 **OpenSSH Server**（不同 Windows 版本的入口位置不同，可直接在设置中搜索“可选功能”），或以管理员身份在 PowerShell 中运行以下命令。

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
```

<a id="2-start-the-sshd-service"></a>

### 2. 启动 sshd 服务

无论使用哪种安装方式，都要启动服务并设置为随 Windows 自动启动。以管理员身份在 PowerShell 中运行：

```powershell
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
```

如果 Orca 提示没有服务接受连接，通常是因为 `sshd` 服务未运行。

<a id="3-check-the-firewall-rule"></a>

### 3. 检查防火墙规则

安装 OpenSSH Server 会为 22 端口创建并启用名为 `OpenSSH-Server-In-TCP` 的入站防火墙规则。可以用以下命令检查。

```powershell
Get-NetFirewallRule -Name OpenSSH-Server-In-TCP | Select-Object Name, Enabled, Profile
```

- 如果 `Enabled` 为 `False`，且 `Profile` 仅列出你希望使用 SSH 的网络类型，请用 `Enable-NetFirewallRule -Name OpenSSH-Server-In-TCP` 启用它。
- 如果找不到规则，请创建一条只允许在 Windows 视为专用网络的网络上使用 SSH 的规则。

  ```powershell
  New-NetFirewallRule -Name OpenSSH-Server-In-TCP -DisplayName 'OpenSSH Server (sshd)' -Enabled True -Direction Inbound -Protocol TCP -Action Allow -LocalPort 22 -Profile Private
  ```

其他配置（如使用不同端口或网络配置文件）请参阅微软的 [Windows 防火墙概述](https://learn.microsoft.com/windows/security/operating-system-security/network-security/windows-firewall/)。

你的笔记本仍需要能通过网络访问这台 PC，例如使用可信的家庭网络或 Tailscale。不要将 22 端口转发到公网。

<a id="4-sign-in"></a>

### 4. 登录

无需另建 Windows 用户。只要以下方法之一适用于你的现有账号，就能用它通过 SSH 登录。也可以另建一个标准账号，例如用于限制该 PC 上的智能体能访问哪些内容。

- **用户名**。在 PC 上运行 `whoami`。本地账号会输出 `computer\name`，域账号会输出 `domain\name`。本地账号请使用反斜杠后面的部分，域账号请使用完整的 `domain\name` 形式。
- **密码**。密码登录使用该账号的 Windows 密码。如果用微软账号登录 Windows，请使用微软账号密码，不能使用 Windows Hello PIN。部分账号（如无密码微软账号）没有可供 SSH 使用的密码。
- **密钥**。微软支持本地账号和 Active Directory 账号使用密钥登录。公钥的存放位置由账号类型决定。
  - **标准账号**。使用登录账号的用户配置文件夹下的 `.ssh\authorized_keys`，通常是 `C:\Users\<name>\.ssh\authorized_keys`。
  - **管理员账号**。`sshd` 会忽略用户配置文件夹里的文件，改为读取 `C:\ProgramData\ssh\administrators_authorized_keys`。默认情况下，PC 上所有管理员账号共用这一个文件，所以添加到这里的密钥可以用来登录其中任意一个账号。只有 SYSTEM 和 Administrators 组可以访问该文件，且两者都应具有完全控制权限。以管理员身份在 PowerShell 中运行：

    ```powershell
    Add-Content -Force -Path "$env:ProgramData\ssh\administrators_authorized_keys" -Value '<your public key>'
    icacls.exe "$env:ProgramData\ssh\administrators_authorized_keys" /inheritance:r /grant "*S-1-5-32-544:F" /grant "*S-1-5-18:F"
    ```

    `/inheritance:r` 会移除继承的权限条目，但保留直接在文件上设置的条目。随后请运行 `icacls.exe "$env:ProgramData\ssh\administrators_authorized_keys"`，移除除 SYSTEM 和 Administrators 之外的所有条目。

Windows OpenSSH 不支持用 Microsoft Entra ID 账号登录，无论通过密码还是密钥都不行。请改用这台 PC 上的本地账号或 Active Directory 账号。

更多细节请参阅微软的[基于密钥的身份验证指南](https://learn.microsoft.com/windows-server/administration/openssh/openssh_keymanagement)。

<a id="5-tools-and-file-transfer"></a>

### 5. 工具和文件传输

请在该 PC 上安装 Git 和你使用的智能体 CLI，并在该机登录。Orca 首次连接时会通过 SSH 安装自己的服务器。请保留 `C:\ProgramData\ssh\sshd_config` 中默认的 `Subsystem sftp sftp-server.exe` 这一行。如果没有 SFTP，只有当这台 PC 已安装 PowerShell 7 时，Orca 才能可靠地写入文件。

<a id="port-forwarding"></a>

## 端口转发

对于远程工作树，右侧边栏会显示 **Ports**（端口）标签页，可用 `Cmd+Shift+I` 切换。Orca 会扫描工作区所在的主机，即工作树运行所在的托管 SSH 服务器或配对服务器，扫描范围不包括你的笔记本电脑。正在监听的端口列在 **Detected**（已检测到）下，点击即可将端口转发到本机，也可以从同一面板停止检测到的端口。你还可以手动添加、编辑或移除转发规则。保存在托管主机上的转发会在重连后恢复，应用重启后也会保留。远程特权端口会在本地自动重新映射，例如远程 80 → 本地 10080。若保存的转发无法启动，对应行会说明原因，并提供移除选项。对于托管 SSH 主机，在检测到的端口上选择 **Forward**（转发）即可打开转发对话框。在共享 Linux 主机上，检测列表会排除属于其他登录用户的端口，root 和系统服务的端口仍会显示。

<a id="macos-hosts-local-network-access"></a>

## macOS 主机的本地网络访问

在 macOS 15 及更高版本上，SSH 主机中的终端可能无法再访问主机所在局域网内的设备。例如，使用 `kubectl`、Homebrew 安装的 `node` 或 `python`，或访问 `.local` 名称时出现 `no route to host` 错误。macOS 将网络访问权限归属于当初在主机上启动 Orca 服务器的 SSH 会话。该会话结束后，从服务器的终端中启动的程序就会受阻。Apple 自带的工具（如 `/usr/bin/curl`）仍能运行，回环连接也不受影响。通过 **Allow full disk access for remote users**（允许远程用户完全访问磁盘）授予的完全磁盘访问权限也可能因相同原因失效。

检测到这种情况时，Orca 会在 **Settings → Remote hosts** 的主机状态中说明，并提供 **Restart Orca’s server…**（重启 Orca 服务器…）操作，使用你当前的连接重新启动服务器。由于已打开的终端仍会保留丢失访问权限的状态，只有主机上没有终端运行时，Orca 才会重启服务器。请先关闭这些终端。

若要从根本上避免此问题，主机管理员可以让指定的本地地址段免于本地网络检查（需 macOS 15.5 或更高版本，参阅 Apple 的 [TN3179](https://developer.apple.com/documentation/technotes/tn3179-understanding-local-network-privacy)）。这一豁免对该 Mac 上访问所列地址段的所有应用都有效。

```sh
sudo defaults write com.apple.network.local-network AllowedEthernetLocalNetworkAddresses -array "10.0.0.0/8" "172.16.0.0/12" "192.168.0.0/16"
sudo defaults write com.apple.network.local-network AllowedWiFiLocalNetworkAddresses -array "10.0.0.0/8" "172.16.0.0/12" "192.168.0.0/16"
```

重启 Mac 使改动生效。若要撤销，请运行 `sudo defaults delete com.apple.network.local-network AllowedEthernetLocalNetworkAddresses`（对 Wi-Fi 对应的键执行同样的操作），然后重启。

---

[上一篇 · Orca 的运行方式](51-Orca的运行方式.md)  ·  [下一篇 · 远程 Orca 服务器](53-远程Orca服务器.md)
