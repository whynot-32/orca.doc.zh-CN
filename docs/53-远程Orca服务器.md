# 远程 Orca 服务器

[全部文档](../README.md) · 远程运行与 SSH · 53 / 75 · [英文原文](https://orca.dev/docs/remote-servers)

> 在桌面或无图形界面的服务器上通过 orca serve 运行 Orca，经 Tailscale 连接，管理配对设备并让智能体会话持续运行。

使用远程 Orca 服务器，可以让一台计算机负责执行工作，另一台计算机提供操作界面。服务器保存项目、工作树、终端、标签页、服务商账号和智能体会话。你的笔记本电脑连接到这个正在运行的 Orca 实例。

最简单的设置方式是在两台计算机上都安装 Orca 桌面应用，通过 [Tailscale](https://tailscale.com/) 连接。这种方式无需运行 `orca serve`。

> **测试版。** 远程 Orca 服务器目前处于测试阶段。请让服务器和客户端通过你控制的专用网络连接，例如同一 Tailscale 私有网络（tailnet）或局域网。

<a id="what-runs-where"></a>

## 各项工作在哪里运行

客户端计算机上的 Orca 客户端显示界面，通过专用网络将你的输入发往服务器。服务器计算机上的 Orca 服务器保存仓库和工作树，运行终端和智能体。

```text
Client computer · Orca client
  Shows the UI and sends your input
                 │
                 │ private network route
                 ▼
Server computer · Orca server
  Stores repos and worktrees
  Runs terminals and agents
```

请在**服务器计算机**上安装 Codex、Claude Code、OpenCode、`git` 以及使用的各服务商 CLI，并完成身份验证。笔记本电脑上的登录状态不会自动带到服务器。

在无图形界面的 `orca serve` 主机上，请通过服务器的 shell 注册由 Orca 管理的 Claude / Codex 账号。

```bash
orca account add --agent claude
orca account add --agent codex
orca account list
```

没有设置界面时，可通过以下命令安装或更新智能体技能。

```bash
orca skills install --skill orca-cli --skill orchestration
orca skills update --all
```

服务器上运行的机器人通过服务器自己的 Orca Cloud 登录身份访问 Slack、GitHub、Linear 和 Webhook。笔记本电脑上的登录状态不会同步过去。可以在服务器的 shell 中登录，运行 `orca auth login` 会输出链接和验证码，可在任意浏览器中批准。也可以在桌面应用中打开机器人的 Connectors 标签页，点击 **Sign in on**（登录到）后接服务器名称的按钮。

```bash
orca auth login
orca auth status
```

<a id="recommended-desktop-app--tailscale"></a>

## 推荐方式：桌面应用搭配 Tailscale

需要满足以下条件。

- 两台计算机都已安装并更新 Orca。
- 两台计算机都已安装 Tailscale。
- 两台计算机都已登录到同一个 tailnet。
- 服务器计算机保持唤醒、在线且正在运行 Orca。

Tailscale 会为服务器分配一个专用地址，通常以 `100.` 开头。Orca 会将该地址放在连接地址选择器的首位。

<a id="1-create-an-access-link-on-the-server"></a>

### 1. 在服务器上创建访问链接

在需要持续运行会话的计算机上执行以下步骤。

1. 打开 Orca 桌面应用。
1. 打开 **Settings → Remote hosts**（设置 → 远程主机）。
1. 在 **This computer**（本机）下，点击本机所在行的 **Share**（共享）。已有链接后，此按钮会显示为 **Manage**（管理）。
1. 在 **Who will open the link**（谁将打开该链接）下选择 **Another device**（另一台设备）。
1. 在 **Address**（地址）中选择 Tailscale 地址。通常形如 `100.x.y.z`。
1. 点击 **Create link**（创建链接）。
1. 复制 **Access link**（访问链接）。

如果未显示 Tailscale 地址，请确认 Tailscale 已连接，然后点击 **Address** 旁的刷新按钮。

![通过专用网络与另一台客户端共享 Orca 桌面运行时。](../assets/images/remote-server-share-desktop.png)

*通过专用网络与另一台客户端共享 Orca 桌面运行时。*

> **请妥善保管访问链接。** 配对网址授予访问该 Orca 运行时的权限。请像保管密码一样保管它，只发给你打算配对的客户端。

<a id="2-add-the-server-on-your-laptop"></a>

### 2. 在笔记本电脑上添加服务器

在准备作为客户端的计算机上执行以下步骤。

1. 打开 **Settings → Remote hosts**。
1. 点击 **Add server**（添加服务器）。
1. 将服务器的访问链接粘贴到 **Access link** 中。
1. 可选填一个容易识别的 **Name**（名称），例如 `Remote Server`。
1. 点击 **Add server**。
1. 如果保存的服务器显示 **Disconnected**（已断开），请点击 **Connect**（连接）。

也可以从侧边栏添加。在添加项目菜单中，打开项目主机选择器，选择 **Add remote host… → Add remote server**（添加远程主机… → 添加远程服务器）。该对话框要求填写 **Name in Orca**（Orca 中的名称）。将同一链接粘贴到 **Access link** 中，点击 **Save**（保存）。

![在客户端为服务器命名，粘贴访问链接并添加。示例中的配对码已隐去。](../assets/images/remote-server-add-client.png)

*在客户端为服务器命名，粘贴访问链接并添加。示例中的配对码已隐去。*

添加服务器后，Orca 会保存它，新项目仍可选择其他主机。如果希望经由服务器运行的项目、终端、服务商检查以及浏览器或移动端交接都默认使用这台服务器，请打开 **Settings → Remote hosts**，在该服务器的 **⋯** 菜单中选择 **Open new projects here**（在此处打开新项目）。

<a id="use-the-remote-server"></a>

## 使用远程服务器

服务器显示 **Connected**（已连接）后，选择服务器或其中一个项目，即可照常使用 Orca。终端、智能体进程、文件、工作树和会话状态都在服务器计算机上。

如果多个已配对客户端共用该服务器，侧边栏过滤器中可能会提供 **Hide other-client workspaces**（隐藏其他客户端的工作区），让本设备只列出自己创建的工作区。参阅[工作树 → 侧边栏布局](05-工作树.md#sidebar-layout)。

这意味着：

- 客户端笔记本电脑休眠或断开连接时，智能体仍会继续运行。
- 服务器上需备有这些智能体使用的仓库、工具和凭据。
- 服务器必须保持唤醒并连接到 tailnet。
- 重新连接客户端或重新打开 Orca 时，会恢复由服务器管理的工作区、标签页和可见窗格的状态，配对标签页不会重复。桌面端重启后，配对服务器的标签页仍然保留，你关闭过的标签页仍保持关闭。
- 主机应用重新启动后，已配对的终端会重新接受输入。网络中断后，远程浏览器标签页会恢复。`orca serve` 重启后，手机端仍保留原来的终端。
- 在远程主机上创建工作区时，其他已连接的桌面端不会被切换到新工作区。
- 在服务器上删除的项目，会从每个已配对客户端的侧边栏消失，不会永久残留无效条目。

<a id="run-a-bot-on-the-server"></a>

### 在服务器上运行机器人

你可以在已配对的服务器上运行机器人。机器人的文件夹、记忆和智能体都留在服务器上，即使笔记本电脑进入休眠，机器人也能继续工作。

1. 在侧边栏的 **Bots** 区域选择 **+**，再选择 **New bot**（新建机器人）。
2. 在 **Host**（主机）下选择服务器，在 **Agent**（智能体）下选择一个已在该服务器上登录的智能体。
3. 为机器人命名，然后选择 **Create**（创建）。

如果服务器显示为不可用，请根据原因选择相应操作。Orca 无法连接到服务器时，选择 **Reconnect**（重新连接）。服务器上的 Orca 版本太旧、无法运行机器人时，选择 **Update**（更新）。

Orca 在 SSH 主机上配置好[托管服务器](52-SSH工作树.md#managed-orca-server)后，该主机也能运行机器人。在此之前，主机会显示 **Needs Orca server**（需要 Orca 服务器），无法选中。

<a id="access-and-security"></a>

## 访问与安全

Orca 会为每个已配对客户端创建一个可单独撤销的令牌。在服务器上打开 **Settings → Remote hosts → Share this computer**，即可在 **Active links**（有效链接）下查看它们。

- 点击链接旁的 **Revoke**（撤销）即可撤销该链接。正在使用它的客户端会立即断开。
- 再创建一个链接会替换之前**尚未使用**的链接。已经配对的客户端保留各自的授权，直到你撤销。
- 请在配置允许的范围内尽量缩小 Tailscale ACL 或 grants 的授权范围。
- 不要将 Orca 端口直接转发到公网。优先使用 Tailscale、WireGuard、可信局域网、SSH 转发或带身份验证的隧道。
- 为另一台计算机设置连接时不要选择 `127.0.0.1`，该地址仅在服务器自身上可用。

<a id="alternative-orca-serve"></a>

## 另一种方式：`orca serve`

如果主机需要在不打开桌面窗口的情况下运行，例如无图形界面的 Linux 服务器或由系统服务管理的虚拟机，请使用 `orca serve`。对于可以保持登录的 MacBook 或台式机，上述应用内设置方式更简单。

在无图形界面的 Linux x64 服务器上，如需让已配对客户端更新服务器，请使用 `--supervise` 运行服务器。最简单的方法是[将其作为系统服务运行](#orca-serve-as-a-service)。如果已有自定义的 systemd 用户单元，请保留该单元并跳过服务安装。安装新服务前，先停止所有在前台运行的 `orca-ide serve`（若有另一个 Orca 实例使用同一份配置提供服务，新服务会等待）。安装服务后，等它运行起来再创建配对网址。

如果 `orca-ide` 已在 `PATH` 中，依次运行 `orca-ide serve service install` 和 `orca-ide pair --address <server-tailscale-ip-or-lan-address>`。默认配置支持 Tailscale 和局域网客户端。若要通过公网地址配对，请为 `serve service install` 加上 `--pairing-address <public-hostname>` 或 `--allow-public`。如果使用[独立服务器压缩包](#install-only-the-server-on-linux)安装且未将其加入 `PATH`，请在这两条命令中直接调用 `"$HOME/.local/share/orca-server/bin/orca-ide"`，并向 `serve service install` 传入 `--command "$HOME/.local/share/orca-server/bin/orca-ide"`。也可以先将 `"$HOME/.local/share/orca-server/bin"` 加到 `PATH` 的最前面。

若要改为在前台运行，请在服务器上安装 Orca 和随附的 CLI，然后运行下方命令。

> **Linux 上请用 orca-ide serve 启动。** 由于 GNOME Orca 屏幕阅读器已经占用 `/usr/bin/orca`，Linux 版 CLI 名为 `orca-ide`。发行包中的 `orca serve` 确实会在 `~/.local/bin` 写入名为 `orca` 的命令，但只有在启动过程中才会写入它，因此这个转接命令无法用来启动服务器本身。如果主机是 Linux，请将本页所有 `orca serve` 理解为 `orca-ide serve`。参阅[安装 → Linux](02-安装.md#linux)。

```bash
orca serve --pairing-address <server-tailscale-ip-or-hostname>
# Linux
orca-ide serve --pairing-address <server-tailscale-ip-or-hostname>
```

用 `--bind <literal-ip>` 指定接受运行时连接的网络接口。如果通过 SSH 隧道或反向代理访问服务器，请绑定到本地地址。需要客户端直连时，请使用 Tailscale 或局域网 IP。`--pairing-address` 仍然只控制嵌入配对链接的地址。`--mobile-pairing` 需要监听所有接口，因此应省略 `--bind` 或使用 `--bind 0.0.0.0`。

```bash
orca-ide serve --bind 127.0.0.1 --pairing-address 127.0.0.1
```

例如：

```bash
orca serve --pairing-address 100.64.1.20
# Linux
orca-ide serve --pairing-address 100.64.1.20
```

该命令会执行以下操作。

- 启动 Orca 运行时，不打开桌面窗口。
- 在 macOS 上，从该进程打开桌面窗口之前，程序不会出现在程序坞和 Cmd-Tab 切换器中。
- 在前台持续运行，直到你按 `Ctrl-C`。
- 输出所绑定的端点和运行时配对网址。
- 仅将 `--pairing-address` 用于指定客户端应连接的地址。

将输出的配对网址粘贴到客户端的 **Settings → Remote hosts → Add server** 中。

`orca serve` 会接受来自 localhost、局域网和 Tailscale 地址的客户端连接，也接受与服务器自身某个网络前缀一致的地址（例如同一网络中的全球单播 IPv6 地址）。它会拒绝其他公网地址，以下情况除外：

- 传入了 `--allow-public`。
- `--pairing-address` 是主机名或公网 IP。
- 已有配对客户端从公网地址连接过。
- 在加入此项检查前配对的客户端仍处于配对状态。

启动日志会说明适用的规则，并记录每小时首个遭拒的公网地址。传入 `--refuse-public` 可在任何情况下拒绝公网地址，例如旧配对记录本会让服务器继续接受公网连接时。

如果防火墙、隧道或服务定义要求固定端口，请添加 `--port 6768`。

```bash
orca serve --port 6768 --pairing-address 100.64.1.20
# Linux
orca-ide serve --port 6768 --pairing-address 100.64.1.20
```

同一时间只使用一种主机模式。如果 Orca 桌面应用已在共享该计算机，请勿为同一套配置再启动一个 `orca serve` 进程。

`orca serve` 默认运行在 Orca 自带的 Node 服务器（orcad）上。如果 orcad 无法在该计算机上提供服务，则改用桌面应用的服务器，并输出一行文字说明原因。对于打包发布的 macOS 应用，为了让已配对的客户端仍能更新它，默认会使用桌面应用的服务器，除非你设置了 `ORCA_SERVE_RUNTIME=orcad`（参阅[只能通过 SSH 访问的 Mac](#a-mac-reached-only-over-ssh)）。若要始终使用桌面应用的服务器，请设置 `ORCA_SERVE_RUNTIME=electron`。

<a id="install-only-the-server-on-linux"></a>

### 在 Linux 上只安装服务器

每次发布时，还会提供适用于 Linux x64 和 arm64 的独立服务器包，其中包含 orcad、所需的运行时和 `orca-ide` CLI。该包无需安装桌面组件（GTK、X11、Xvfb），适合自有的无图形界面 Linux 服务器、虚拟机和容器。服务器需要 glibc 2.28 或更高版本（Ubuntu 20.04、Debian 10、RHEL 8 及更高版本），运行时无需使用 `sudo`。

运行以下命令可将最新版本安装到 `~/.local/share/orca-server`，并由安装程序在 `~/.local/bin/orca-ide` 创建和管理启动器。

```bash
curl -fsSL https://github.com/stablyai/orca/releases/latest/download/install-orca-server.sh | sh
```

要固定使用某个发行版本，请传入 `--version` 参数。

```bash
curl -fsSL https://github.com/stablyai/orca/releases/latest/download/install-orca-server.sh | sh -s -- --version v1.4.327
```

安装程序只安装 `orca-ide` CLI 和服务器运行时，解压前会根据 `orca-server-sha256sums.txt` 校验安装包。它不会修改 Shell 启动文件，也不会启动后台服务。如果 `PATH` 中没有 `~/.local/bin`，安装程序会提示你如何更新 `PATH`。

安装完成后，将服务器作为用户服务启动（也可直接运行 `orca-ide serve --supervise`），然后与客户端配对。在 Linux `x64` 上，启用自我监控后，已配对的客户端即可更新服务器。`arm64` 服务器和未启用自我监控的服务器仍需手动更新。

```bash
orca-ide serve service install
orca-ide pair --address <server-tailscale-ip-or-lan-address>
```

手动安装或离线安装时，请在空的工作目录中下载压缩包，将其解压到一个新建的持久目录中，无需使用 `sudo`。你需要有权在该目录中写入和运行文件。该目录应位于 Orca 配置目录之外，配置目录默认为 `~/.config/orca`，如已设置 `XDG_CONFIG_HOME` 或 `ORCA_USER_DATA_PATH`，则遵循对应设置。如果目标目录已存在，下方示例会停止执行。请将 `100.64.1.20` 替换为服务器的 Tailscale IP 地址或主机名。

```bash
arch=$(uname -m | sed 's/x86_64/x64/; s/aarch64/arm64/')
base=https://github.com/stablyai/orca/releases/latest/download
dest="$HOME/.local/share/orca-server"
curl -fsSLO "$base/orca-server-linux-$arch.tar.gz" -O "$base/orca-server-sha256sums.txt" &&
  sha256sum --check --ignore-missing orca-server-sha256sums.txt &&
  mkdir -p "$HOME/.local/share" &&
  mkdir "$dest" &&
  tar -xzf "orca-server-linux-$arch.tar.gz" -C "$dest" --strip-components=1 &&
  "$dest/bin/orca-ide" serve --pairing-address 100.64.1.20
```

要固定使用某个发行版本，请将 `latest/download` 替换为 `download/v<version>`，并将该版本的校验和保存在脚本中，避免每次随压缩包一起下载。服务器需要 glibc 2.28 或更高版本（Ubuntu 20.04、Debian 10、RHEL 8 及更高版本）。

`orca-ide serve` 支持与上文相同的选项，包括在服务管理器下使用的 `--supervise` 和 `--recipe-json`。如果已有自定义的 systemd 用户单元，请勿运行 `service install` 覆盖它。若要在不将 `"$HOME/.local/share/orca-server/bin"` 加入 `PATH` 的情况下安装新的用户服务，请先停止所有在前台运行的 `orca-ide serve`，再在以下两条命令中直接调用解压出的可执行文件。

```bash
cli="$HOME/.local/share/orca-server/bin/orca-ide"
"$cli" serve service install --command "$cli"
"$cli" pair --address <server-tailscale-ip-or-lan-address>
```

也可以先将 `"$HOME/.local/share/orca-server/bin"` 加到 `PATH` 的最前面，再运行 `orca-ide serve service install` 和 `orca-ide pair --address <server-tailscale-ip-or-lan-address>`。默认配置支持 Tailscale 和局域网客户端。若要通过公网地址配对，请为 `serve service install` 加上 `--pairing-address <public-hostname>` 或 `--allow-public`。仅安装服务器时，不提供浏览器窗格、听写或配对 Web 客户端，这些功能随桌面应用提供。

在 Linux x64 上，如果服务器使用默认的 `orcad` 运行时，通过 `--supervise` 运行（例如使用 `orca-ide serve service install`），且数据目录可写，则已配对的桌面端以及通过这些桌面端连接的手机都可以更新服务器。这适用于通过服务器压缩包（Node 或独立 Bun 版本）、AppImage、`.deb` 或 `.rpm` 软件包安装的服务器。这些服务器也会自动更新。新稳定版发布后，服务器会下载新版本，等到没有任务运行时再重启并切换到新版本。要关闭自动更新，可在手机的 **Edit computer**（编辑计算机）中关闭 **Update automatically**（自动更新），也可在桌面端的 **Settings → General → Updates** 中选择该服务器进行设置。

此类 `orcad` 更新无需 `sudo`，更新文件会在数据目录内的 `.orca-remote/` 下准备并启用，不会改动基础安装目录或已有的 `systemd` 用户服务单元。如果 `orcad` 服务器未使用 `--supervise` 运行，或 `orcad` 安装在 `arm64` Linux 上，仍需手动更新。在 Linux 上通过 `.deb` 或 `.rpm` 安装且使用桌面图形界面（**Share this computer**）或 `ORCA_SERVE_RUNTIME=electron` 运行的服务器，也需要手动更新。早于远程更新功能的版本需要先手动升级一次。

手动升级前，请先停止服务器。若使用压缩包安装，请将校验过的发行包解压到新目录，再将启动命令或现有服务指向新的启动程序。若使用软件包或 AppImage，请原地升级。保留原有的服务账号、参数、环境和配置目录路径，以便服务器继续使用已有数据和配对信息。如果编辑了 systemd 用户单元，请先运行 `systemctl --user daemon-reload`，再重启服务器。

通过已配对客户端更新 `orcad` 后，服务器会从数据目录内 `.orca-remote/` 下的当前活动副本启动，不再从基础安装目录或软件包启动。以后启动支持选择版本槽位的基础发行版时，只有当基础版本高于当前版本，服务器才会启动这个较新的版本并继续支持远程更新。较旧的基础版本会被忽略并记入启动日志，相同版本也会被忽略，因此仅覆盖基础安装目录无法手动降级。通过软件包安装的服务器仍使用已安装的软件包提供浏览器窗格和听写功能。

如果新版本未能通过启动检查，服务器会尝试自动回滚到上一版本。若恢复失败，监控进程会停止运行，服务器会保持停止状态，直到运维人员将其恢复。

如果服务器在更新后的一周内反复崩溃（15 分钟内失败 6 次），它会回滚到此次更新前的版本，并保留当前数据。如果旧版本无法接替运行，或最近一周内没有更新，监控进程就不再尝试重启，服务器会保持停止状态，直到有人介入。排除故障后，只有在自动生成的服务未被修改且仍使用原始选项时，才能使用 `orca-ide serve service install`。如果未使用系统服务，请运行 `orca-ide serve --supervise --force`。

<a id="orca-serve-as-a-service"></a>

### 将 `orca serve` 作为系统服务运行

为让服务器在服务管理器下持续运行，`orca serve` 支持自我监控，并可为当前用户安装服务。

```bash
orca serve service install --port 6768
orca serve service status
orca serve service uninstall
```

`install` 在 macOS 上写入 LaunchAgent，在 Linux 上写入 systemd 用户单元，为当前配置运行 `orca serve --supervise --no-pairing`。通过已配对客户端更新服务器时，服务单元文件和数据目录都会保留。请勿对自定义单元再次运行 `orca serve service install`，否则会重写单元文件并重启服务，你手动所做的更改（包括自定义 `Environment=` 设置）都会丢失。如果反复失败，监控进程会逐渐增加重启间隔，避免不断循环重试，更新正在替换应用时也会等待。服务不会把配对链接写入日志。请通过 [`orca pair`](#pair-without-restarting-the-server) 或桌面应用创建配对，或先停止服务再在终端中运行 `orca serve`。Linux 上，如果未开启 lingering（`loginctl enable-linger`），服务会在用户退出登录时停止。`install` 会报告该设置。`status` 显示服务是否在运行，`uninstall` 停止服务并移除服务单元，但终端守护进程及其会话会继续运行。Windows 暂不支持这些服务命令。

如果已有其他服务管理器或容器负责重启进程，可以直接使用 `orca serve --supervise`。

<a id="limit-terminal-memory-on-a-linux-server"></a>

### 限制 Linux 服务器的终端内存

默认情况下，终端进程的内存用量没有上限，一个失控的任务就可能耗尽整台服务器的内存，触发内核的 OOM 终止机制。Linux 上可以在启动 `orca serve` 的环境中（或在相应的服务单元里）设置以下变量，分别限制每个终端的内存和交换空间。示例将内存上限设为 16G（至少 256M），将交换空间设为 0，即禁用交换。

```bash
export ORCA_TERMINAL_MEMORY_MAX=16G      # memory per terminal, 256M or more
export ORCA_TERMINAL_MEMORY_SWAP_MAX=0   # swap per terminal; 0 means no swap
orca-ide serve --pairing-address 100.64.1.20
```

- 每个终端本就运行在独立的 systemd 用户作用域中。上述限制会成为该作用域的 `MemoryMax` 和 `MemorySwapMax`。
- 某个终端的内存用量超限时，内核会终止其中占用内存最多的进程。通常被终止的是正在运行的任务，shell 会继续运行。服务器和其他所有终端也会继续运行。
- 限制默认关闭，因为 Orca 无法判断何种上限适合你的工作负载。
- 此功能需要使用 cgroup v2 的 systemd，以及在退出登录后仍运行的用户管理器（`loginctl enable-linger <user>`）。如果主机无法执行某项限制，Orca 会跳过该限制，在终端主机日志中记录 `terminal-memory-limits`，并在不应用该限制的情况下启动终端。
- Orca 只在终端主机进程启动时读取这些变量。`orca serve` 重启时该进程会继续运行，因此终端仍沿用旧限制，直到终端主机进程也重启，例如服务器重启后。
- 这些限制在 macOS 和 Windows 上不生效。

<a id="use-the-gpu-on-a-linux-server"></a>

### 在 Linux 服务器上使用 GPU

在 Linux 上，`orca serve` 默认关闭硬件加速，因为多数无图形界面的主机没有 GPU，而 GPU 进程失败可能导致服务器无法启动。此时浏览器窗格使用软件渲染。如果主机为 Orca 进程提供了 GPU（例如 `/dev/dri/renderD128` 这样的渲染节点），可以在启动 `orca serve` 的环境中或相应服务单元中设置 `ORCA_SERVE_GPU=1`，保持硬件加速开启。

```bash
export ORCA_SERVE_GPU=1
orca-ide serve --pairing-address 100.64.1.20
```

此设置只会阻止 Orca 主动关闭 GPU。Orca 自带的 Xvfb 没有自己的 GPU，Chromium 在其上仍可能使用软件渲染。请在浏览器窗格打开 `chrome://gpu` 检查。若显示正在使用软件渲染，请将 `DISPLAY` 指向支持 GPU 的 X 服务器。如果通过 `orca serve service install` 安装了服务器，请自行将变量添加到服务单元。若设置后服务器无法启动，或浏览器窗格崩溃，请取消该变量，恢复软件渲染。

<a id="copies-of-a-machine-image"></a>

### 使用机器镜像创建的副本

同一个机器镜像的各个副本共用服务器身份，包括配对密钥、已配对设备和安装 ID。在某个副本上撤销设备后，该设备仍能访问其他副本。桌面应用也会将所有副本视为同一台服务器。请在启动 `orca serve` 的环境中为每个实例设置独立的 `ORCA_INSTANCE_ID`（例如 cloud-init 实例 ID），或在每个副本上运行 `orca serve reset-identity`。

- 设置 `ORCA_INSTANCE_ID` 后，Orca 会将这个值与服务器身份一同记录。如果之后启动时发现值已改变，Orca 会为该副本生成新身份，移除该副本的全部已配对设备，客户端需要与它重新配对。
- 对于现有服务器，Orca 首次读到该值时只做记录，因此稍后才设置此变量也可以保留已有配对。请选用在同一个实例重启后仍保持不变的值。若每次开机都改变，就需要每次重新配对。
- 未设置 `ORCA_INSTANCE_ID` 时，Orca 绝不会自行更改身份。
- 如果 Orca 无法写入新身份（例如磁盘已满或只读），就会保持原有身份继续提供服务，记录错误，并在下次启动时重试。
- `orca serve reset-identity` 可以按需执行同样的重置。请先停止该机器上的 Orca。命令会要求确认，也可以传入 `--yes`。
- 每次重置都会将被替换的文件移到 Orca 数据目录中 `orca-identity-backups` 下的一个新文件夹，保留最近五份备份。若要撤销误操作，请停止 Orca，再将该文件夹中的文件复制回数据目录。

<a id="mobile-from-a-headless-server"></a>

### 让手机连接无图形界面的服务器

若要连接 Orca 移动应用，请申请仅供移动端使用的二维码和链接。

```bash
orca serve --pairing-address 100.64.1.20 --mobile-pairing
# Linux
orca-ide serve --pairing-address 100.64.1.20 --mobile-pairing
```

未指定 `--pairing-address` 时，二维码使用本机的局域网或 Tailscale 地址，与 `orca pair --mobile` 选择的地址相同。传入 `--pairing-address` 可以指定其他地址，例如反向代理网址。

让手机保持在同一个 tailnet 中，打开 Orca Mobile，扫描终端中的二维码或粘贴输出的链接。如果手机已有配对的计算机，请先在 **Feed** 中轻点 **Pair a computer**（配对计算机）。参阅[移动端配套应用的配对说明](62-移动端配套应用.md#pairing)。

<a id="pair-without-restarting-the-server"></a>

### 无需重启服务器即可配对

`orca pair` 会向本机已经运行的 Orca 请求创建一组新配对，无需停止服务或重启 `orca serve`。请在服务器上以运行 Orca 的用户身份执行以下命令。带移动端选项的命令会为 Orca Mobile 生成二维码和链接，另一条命令则为其他 Orca 客户端生成访问链接。

```bash
orca pair --mobile --address 100.64.1.20   # QR code and link for Orca Mobile
orca pair --address 100.64.1.20            # access link for another Orca
# Linux
orca-ide pair --mobile --address 100.64.1.20
```

无论服务器使用桌面应用、前台运行的 `orca serve`，还是通过 `orca serve service install` 安装的服务，此命令的行为都相同。只有该计算机上的相应用户才能运行它。

已与服务器配对的浏览器可以直接显示手机配对二维码。在侧边工具栏的 **Customize**（自定义）菜单中启用 **Orca Mobile**，然后打开它。当服务器对外监听网络连接时，已配对的浏览器或桌面端请求的二维码会使用服务器的 `--pairing-address`。如果未设置该参数，或指定的是回环地址，服务器会使用已绑定的地址，或选择一个局域网或 Tailscale 地址。若想临时指定本次配对使用的地址，请在服务器上运行 `orca pair --mobile --address`。

绑定到回环地址的服务器（如通过 SSH 由 Orca 管理的服务器，或使用 `--bind 127.0.0.1` 的服务器）仍会仅监听回环地址。可通过 Orca Relay 为手机配对。先运行 `orca auth login` 让服务器登录，再运行 `orca pair --mobile --relay`。也可以使用 `--address` 指定转发到该服务器的隧道地址。

<a id="a-mac-reached-only-over-ssh"></a>

### 只能通过 SSH 访问的 Mac

在打包发布的 macOS 应用中，`orca serve` 使用桌面应用的服务器，需要用户登录桌面。如果没有人登录桌面，从 SSH 会话启动它就会在启动阶段中止。要让这样的 Mac 提供服务，请改用 Orca 的 Node 服务器。它没有应用内更新器，因此需要手动更新应用（例如使用 `brew upgrade --cask stablyai/orca/orca`），然后重启服务器。

```bash
ORCA_SERVE_RUNTIME=orcad orca serve --pairing-address 100.64.1.20
```

<a id="desktop-app-or-orca-serve"></a>

## 应该选桌面应用还是 `orca serve`？

| 比较项 | 服务器上的桌面应用 | `orca serve` |
| --- | --- | --- |
| 适用场景 | 旧笔记本、Mac mini 或台式机 | 无图形界面的 Linux 主机、虚拟机或托管服务 |
| 设置方式 | 设置界面和按钮 | 终端命令和服务配置 |
| 服务器窗口 | 打开 | 无 |
| 访问链接 | **Share this computer → Create link** | 在终端中输出 |
| 运行时间 | 桌面应用运行期间 | 前台进程或服务运行期间 |
| WSL 主机 | 支持，仅限 Windows | 不支持 |

在 Windows 上，如果有项目位于 WSL 发行版内，请使用桌面应用。[WSL 主机](54-WSL主机.md)只能在桌面应用中运行。参阅[`orca serve` 提示 WSL 项目需要 Orca 桌面应用](#orca-serve-says-wsl-projects-need-the-orca-app)。

<a id="remote-orca-server-or-ssh"></a>

## 应该选远程 Orca 服务器还是 SSH？

如果希望由笔记本电脑上的 Orca 管理运行时，只让另一台计算机运行选定的工作树和终端，请使用 [SSH 工作树](52-SSH工作树.md)。

如果希望另一台计算机承载完整的 Orca 运行时，并为桌面、浏览器、移动端或自动化客户端保留共享会话，请使用远程 Orca 服务器。

如果另一台计算机已经在使用 Orca 桌面应用，例如 Windows PC 或 Mac mini，通常选择远程 Orca 服务器更简单。它以该计算机上已经登录的用户身份运行，不需要 SSH 服务器或额外的用户账号。两种方式都要求计算机之间网络互通，例如使用 Tailscale 或连接到同一个网络。

完整比较见 [Orca 的运行方式](51-Orca的运行方式.md)。

<a id="troubleshooting"></a>

## 故障排查

<a id="the-server-cannot-start-on-a-network-home-directory"></a>

### 服务器无法在网络主目录中启动

某些网络文件系统无法创建 Unix 套接字（`listen ENOTSUP`）或映射 SQLite 共享内存（`SQLITE_IOERR_SHMMAP`）。如果在启动时看到其中任一错误，请改用服务器的持久化本地磁盘上归你所有的私有目录。

如果已经[安装服务](#orca-serve-as-a-service)，服务会保留安装时选定的用户配置。更改路径前，请记下安装选项，并保存你添加到服务单元中的自定义设置，例如 `ORCA_TERMINAL_MEMORY_MAX`、`ORCA_TERMINAL_MEMORY_SWAP_MAX` 或 `ORCA_SERVE_GPU`。因为 `uninstall` 会删除旧的单元文件，而 `install` 不会复制手动修改的内容。然后在仍选中旧配置的情况下运行 `orca-ide serve service uninstall`。如果先改路径，这条命令会指向另一个服务。

Linux 上，请用你的本地目录替换下方路径。如果使用系统服务，请将第二行替换为 `orca-ide serve service install` 并加上原有的安装选项。随后把保存的自定义设置重新应用到新的服务单元，运行 `systemctl --user daemon-reload`，再重启服务。[终端内存限制](#limit-terminal-memory-on-a-linux-server)还需等到终端主机进程也重启后才会生效。

```bash
export ORCA_USER_DATA_PATH=/path/to/local/orca-profile
orca-ide serve
```

以后启动以及针对该配置运行其他 CLI 命令时，请使用相同设置。使用空目录会创建一套新配置。原有的设置和配对仍保留在原目录中。

如果直接启动 `orcad`，请改为设置 `ORCA_USER_DATA`。CLI 的 `--data-root` 选项只用于指定 `--reclaim-stale-lock` 要检查的目录。

<a id="the-tailscale-address-is-not-listed"></a>

### 没有列出 Tailscale 地址

在服务器上确认 Tailscale 已连接，再点击 **Address** 旁的刷新按钮。两台计算机必须登录同一个 tailnet。Tailscale 的 IPv4 地址通常以 `100.` 开头。

<a id="the-server-is-disconnected"></a>

### 服务器连接已断开

请确认服务器计算机保持唤醒、Orca 仍在运行，且 Tailscale 显示两台设备都在线。如果两台设备之间无法互相访问，请检查 tailnet 的 ACL 或 grants。

如果服务器所在行提示协议版本不兼容，请更新两台计算机上的 Orca。

<a id="a-windows-server-is-not-reachable"></a>

### 无法连接 Windows 服务器

如果客户端连接超时，而服务器是 Windows PC，可能是 Windows Defender 防火墙阻止了传入 Orca 的连接。请在服务器上打开 **Windows 安全中心 → 防火墙和网络保护 → 允许应用通过防火墙**，检查 Orca 是否已获准在客户端连接所使用的网络类型上通信。

只在你信任的网络上允许 Orca 通信，例如家庭网络或自己的 tailnet。不要将咖啡馆或机场 Wi-Fi 等公共网络标为**专用网络**，也不要为了完成配对而允许 Orca 在**公用网络**上通信，否则该网络上的每台设备都能尝试连接 Orca。如果两台计算机没有共同的可信网络，请用 Tailscale 连接。微软的 [Windows 防火墙概述](https://learn.microsoft.com/windows/security/operating-system-security/network-security/windows-firewall/)介绍了网络配置文件和应用规则。

如果 Orca 已获准在该网络上通信，客户端却仍然超时，请检查有无阻止规则。匹配的阻止规则优先于允许规则。当 Orca 首次监听连接时，如果有人关闭或取消了弹出的防火墙提示，Windows 就可能创建阻止规则。在服务器上打开**高级安全 Windows Defender 防火墙 → 入站规则**，查找已启用且同时符合这些条件的规则：操作为**阻止**，程序为已安装的 Orca 可执行文件，配置文件包含**专用**。如果找到，请让负责这台 PC 防火墙的管理员（如果你是管理员，就由你自己）仅针对专用网络配置文件审查这条阻止规则。请保留所有适用于**公用网络**的阻止规则，也不要更改组织设置的规则。不要删除所有名为 Orca 的规则，也不要关闭防火墙。微软的 [Windows 防火墙规则](https://learn.microsoft.com/windows/security/operating-system-security/network-security/windows-firewall/rules)说明了阻止与允许规则如何相互作用。

将 PC 用作服务器期间，请保持 Orca 桌面应用开启并让 PC 保持唤醒。Windows 尚不支持 `orca serve service`。

<a id="orca-serve-says-wsl-projects-need-the-orca-app"></a>

### `orca serve` 提示 WSL 项目需要 Orca 桌面应用

在 Windows 上，`orca serve` 与 Orca 桌面应用共用同一批项目，但只有桌面应用能运行 [WSL 主机](54-WSL主机.md)。如果部分项目位于 WSL 发行版中，`orca serve` 会在启动时输出提示，运行 `orca status` 时也会看到这条提示。连接到此服务器的计算机还会在 **Settings → Remote hosts** 中的服务器旁显示该提示。

- **通过 `\\wsl.localhost` 路径打开的项目**仍可通过 `orca serve` 打开，但无法通过它将项目迁移到 WSL 主机上。
- **桌面应用已迁移到 WSL 主机的项目**无法通过 `orca serve` 打开。

如需从另一台计算机访问这些项目，请停止 `orca serve`，在 Windows 计算机上打开 Orca 桌面应用，选择 **Share this computer → Create link** 进行共享。

<a id="the-access-link-was-shared-with-the-wrong-person"></a>

### 将访问链接发错了人

在桌面服务器上，打开 **Settings → Remote hosts → Share this computer**，点击 **Active links** 下相应链接旁的 **Revoke**（撤销）。

对于无图形界面的服务器，或是通过 SSH 以运行 Orca 的用户身份登录了服务器的 shell，请执行以下命令。已配对的桌面端 CLI 无法通过 `--environment <server>` 管理服务器访问权限。

```bash
orca pair devices --environment local
orca pair revoke <id> --environment local
```

列表显示设备名称、ID、访问类型和时间戳，不会泄露配对凭据。撤销某个 ID 会立即断开其活动会话，并取消通过它创建的链接所获得的访问权限。运行 `orca pair`（或在桌面端点击 **Create link**），为预期的客户端创建新链接。

<a id="the-server-cannot-find-an-agent-cli"></a>

### 服务器找不到智能体 CLI

在服务器计算机上安装该 CLI，并完成身份验证。远程会话使用服务器自身的 `PATH`、用户主目录和凭据，客户端的设置不会自动传过去。

<a id="orca-serve-advertises-the-wrong-address"></a>

### `orca serve` 公布了错误的地址

停止命令，指定客户端能访问的地址后重新启动。

```bash
orca serve --pairing-address <reachable-tailscale-ip-or-hostname>
```

面向远程客户端时，请勿使用通配地址或 `127.0.0.1`。

<a id="next-steps"></a>

## 下一步

- 在 [Orca 的运行方式](51-Orca的运行方式.md)中比较所有运行模式。
- 如果希望由笔记本电脑管理 Orca 运行时，请使用 [SSH 工作树](52-SSH工作树.md)。
- `orca serve` 的选项和自动化命令请参阅 [Orca CLI 参考](56-OrcaCLI命令参考.md)。

---

[上一篇 · SSH 工作树](52-SSH工作树.md)  ·  [下一篇 · WSL 主机](54-WSL主机.md)
