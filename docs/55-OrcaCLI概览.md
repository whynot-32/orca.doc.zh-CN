# Orca CLI 概览

[全部文档](../README.md) · 命令行与自动化 · 55 / 75 · [英文原文](https://orca.dev/docs/cli/overview)

> 在终端中使用 Orca CLI 编写脚本，管理工作树、控制智能体终端、自动操作内置浏览器并安装智能体技能。

Orca CLI 是名为 `orca` 的命令行接口，可以从任意 shell 通过脚本操作正在运行的 Orca 编辑器。你可以用它创建和查看工作树、操作智能体终端、打开文件和差异视图、自动操作内置浏览器、运行定时自动化任务、分享 HTML / Markdown 成果，以及通过脚本或 AI 智能体控制 Orca 原生工具。

CLI 随桌面应用提供，请在 [Settings → General → Command line](71-设置参考.md) 下注册。Linux 上的命令名为 `orca-ide`，因为 GNOME Orca 屏幕阅读器已经占用了 `/usr/bin/orca`，参阅[安装 → Linux](02-安装.md#linux)。即使 shell 启动文件将较旧的全局安装加入路径，Orca 也会确保自身的 `orca` 命令在终端的 `PATH` 中优先，使脚本和智能体调用的 CLI 与正在运行的应用版本相匹配。

智能体可以使用以下命令安装配套的 Orca CLI 技能。其中，`npx` 命令需要 [Node.js 22.20 或更高版本](61-Orca技能注册表与MCP.md#installable-orca-skills)。没有图形界面或设置界面时，可使用第二条命令。

```bash
npx skills add https://github.com/stablyai/orca --skill orca-cli
# headless / no Settings UI:
orca skills install --skill orca-cli
```

可安装的所有 Orca 技能以及 `orca skills install` / `orca skills update` 的用法，请参阅[技能注册表与 MCP](61-Orca技能注册表与MCP.md)。

[![Orca CLI 可以从任意 shell 操作工作树、终端和内置浏览器。](../assets/images/orca-cli-demo.jpg)](../assets/videos/orca-cli-demo.mp4)

[▶ 播放本地演示视频（MP4）](../assets/videos/orca-cli-demo.mp4)

*Orca CLI 可以从任意 shell 操作工作树、终端和内置浏览器。*

<a id="install--verify"></a>

## 安装与验证

```
command -v orca
orca status --json
```

<a id="worktree-commands"></a>

## 工作树命令

```
orca worktree ps --json
orca worktree create --repo id:<repoId> --name my-task --issue 123 --json
orca worktree create --repo id:<repoId> --name review-pr-123 --pr 123 --json
orca worktree current --json
orca worktree set --worktree active --comment "reproduced bug" --json
orca worktree set --worktree active --gitlab-issue 42 --gitlab-mr 77 --json
orca worktree set --worktree active --pr null --json
orca worktree rm --worktree id:<id> --force --json
```

有关选择器、设置选项、父子工作树和更完整的命令列表，请参阅 [Orca CLI 参考](56-OrcaCLI命令参考.md)。

<a id="terminal-commands"></a>

## 终端命令

```
orca terminal list --json
orca terminal read --json
orca terminal send --text "npm test" --enter --json
orca terminal wait --for tui-idle --timeout-ms 30000 --json
orca terminal create --worktree path:/projects/app --command "npm test" --json
orca terminal split --direction vertical --command "npm run dev" --json
```

`terminal send` 适用于 shell、开发服务器和交互式解释器（REPL）。向另一个智能体发送消息请使用 `orca orchestration send`。需要跟踪多智能体协作时，请参阅[编排](57-多智能体编排.md)。

<a id="file-commands"></a>

## 文件命令

可以从 shell 在相应的 Orca 工作树中以标签页形式打开文件和差异视图。默认保持当前查看的内容不变。要直接切换到打开的文件，请附加 `--focus`。

```
orca file open src/App.tsx
orca file diff src/App.tsx --staged
orca file open-changed --mode both
```

如果 shell 的当前目录不在目标工作树内，请使用 `--worktree <selector>`。

<a id="browser-profiles"></a>

## 浏览器配置文件

浏览器配置文件可以隔离标签页的会话状态，让脚本或智能体使用不同的 Cookie、本地存储和登录身份进行测试。CLI 在 `orca browser tab profile` 下提供相关命令。先运行 `orca browser tab profile list --json`，再根据需要使用 `create`、`set`、`clone` 或 `use-default`。

<a id="scheduled-automations"></a>

## 定时自动化任务

使用 `orca automations` 可以从 shell 创建、查看、运行和移除 Orca 定时任务。如果想对仓库或已有工作树周期性执行同一条提示词，请先阅读[定时自动化任务](58-定时自动化.md)。

<a id="artifacts"></a>

## 成果分享

通过已登录的 Orca 账号，可以将 HTML 或 Markdown 成果分享为公开查看链接（`orca artifacts share|update|list|delete`）。能否发布取决于 **Settings → Sharing → Artifacts → Allow publishing public artifact links**（允许发布公开的成果链接）设置。新建的用户配置默认开启此选项，在该默认值生效前创建的配置沿用原有设置。命令详情参阅 [CLI 参考 → 成果分享](56-OrcaCLI命令参考.md#artifacts)。

<a id="browser-automation"></a>

## 浏览器自动化

CLI 也可以通过“获取快照 → 交互 → 再次获取快照”的循环操作内置浏览器。快照命令会返回元素引用，例如 @e1 和 @e3。

```
orca browser goto --url https://example.com --json
orca browser snapshot --json     # returns refs like @e1, @e3
orca browser click --element @e3 --json
orca browser fill --element @e1 --value "user@example.com" --json
orca browser screenshot --json
```

要检查浏览器的响应式布局，请将当前标签页切换到指定名称的设备配置。

```
orca browser set device --name "iPhone 12" --json
orca browser screenshot --json
```

<a id="mobile-emulator"></a>

## 移动设备模拟器

CLI 还可以通过 Orca 的移动模拟器桥接功能操作 iOS 模拟器。其作用范围限定在当前活动工作树内，智能体和脚本无需离开 Orca 即可连接模拟器、使用 `orca emulator list` 列出与工作树连接的设备、点击归一化坐标、输入文本、发送手势、旋转设备或关机。

```
orca emulator list --json
orca emulator attach "<device-name-or-udid>" --json
orca emulator tap 0.5 0.7 --json
orca emulator type "hello" --json
orca emulator gesture '[{"type":"begin","x":0.5,"y":0.8},{"type":"move","x":0.5,"y":0.4},{"type":"end","x":0.5,"y":0.2}]' --json
orca emulator rotate landscape_left --json
orca emulator kill --json
```

如果脚本需要明确指定目标，请使用 `--worktree <selector>`、`--device <udid-or-name>` 或 `--emulator <id>`。

> 完整命令涵盖标签页、等待、Cookie 和框架等功能，详见 [Orca CLI 参考](56-OrcaCLI命令参考.md)。然后，请安装 Orca CLI 技能（参阅[技能注册表](61-Orca技能注册表与MCP.md)）并告诉智能体使用它。

---

[上一篇 · WSL 主机](54-WSL主机.md)  ·  [下一篇 · Orca CLI 命令参考](56-OrcaCLI命令参考.md)
