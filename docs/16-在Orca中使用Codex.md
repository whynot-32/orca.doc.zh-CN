# 在 Orca 中使用 Codex

[全部文档](../README.md) · 使用智能体 · 16 / 75 · [英文原文](https://orca.dev/docs/agents/codex)

> 在 Orca 中使用 OpenAI Codex，了解多账号隔离与热切换、独立标签页服务器、嵌套 Task 子智能体、限额跟踪及 Windows WSL 支持。

Codex 是 OpenAI 的命令行智能体。它是 Orca 集成最深入的智能体之一，在查看用量、热切换和重启时，Orca 都能识别相应的账号。

<a id="setup"></a>

## 设置

1. 按照 OpenAI 文档安装 Codex。
1. 从任意终端登录。
1. Orca 从 `~/.codex` 读取账号和凭据。

<a id="launching"></a>

## 启动

打开终端标签栏的 **New tab** 菜单，在智能体选择器中选择 **Codex**。Orca 会以工作树作为当前工作目录（`cwd`）启动 `codex`，使用当前选中的账号进行身份验证。

<a id="custom-models-in-chat"></a>

## 在聊天中使用自定义模型

在运行 Codex 的机器上，编辑 `~/.codex/config.toml`，注册模型服务商。这项配置也适用于你在 Orca 中添加的账号。如果本地服务器兼容 Responses API，可以这样配置服务商。

```toml
[model_providers.local]
name = "Local"
base_url = "http://127.0.0.1:8080/v1"
wire_api = "responses"
```

如果在 `config.toml` 顶层设置了 `model` 和 `model_provider`，即使 Codex 返回的模型列表中没有该模型，Orca 也会在新建 Codex 聊天时将它显示为默认模型。保留默认选择即可使用配置的模型和服务商。

要添加其他可选模型，请在同一文件夹中为每个模型单独创建一个配置文件，例如 `local.config.toml`，并写入模型 ID 和服务商 ID。要提供特定的推理强度选项，可再加上 `model_reasoning_effort`。

```toml
model = "inkling-2-mini"
model_provider = "local"
model_reasoning_effort = "xhigh"
```

新建 Codex 聊天，在发送第一条消息前打开输入框中的模型选择器，选择 **inkling-2-mini · Local**。Orca 只从单独的配置文件中读取模型、服务商和推理强度。服务商的接口地址和身份验证信息仍在主配置文件中设置。聊天开始后，可以在同一服务商的模型之间切换。要更换服务商，请新建聊天。

服务商可以从环境变量读取密钥，并通过 `api-key` 等请求头发送密钥。在 `env_http_headers` 中指定请求头名称和对应的环境变量名。

```toml
[model_providers.gateway]
name = "Gateway"
base_url = "https://gateway.example.com/v1"
wire_api = "responses"
env_http_headers = { "api-key" = "GATEWAY_API_KEY" }
```

Codex 从自身的运行环境中读取该变量。如果变量未设置，Codex 就不会发送这个请求头。聊天默认会继承登录 shell 导出的环境变量，除非你关闭了 [**Use your shell environment**](22-聊天界面（原生聊天）.md)。

在 CLI 中也能选择这些模型。运行 `orca agent models --agent codex` 可列出每个选项及其 ID。将 ID（例如 `codex-provider:local/inkling-2-mini`）传给 `orca agent launch` 或 `orca orchestration worker-start` 的 `--model` 参数。无论在聊天还是终端中启动，智能体都会使用该服务商。

机器人也可以使用这些模型。在机器人的模型选择器中选择模型，或将 ID 传给 `orca bot set` 的 `--model` 参数。新聊天会使用所选服务商，已开始的聊天仍使用原服务商。要更换服务商，请与机器人新开一次聊天。

<a id="account-hot-swap"></a>

## 账号热切换

许多 Codex 用户会使用多个账号，以便在一个账号达到速率限制后继续工作。Orca 的账号切换器能直接更换当前账号，无需重新登录或编辑配置。参见[热切换 Codex 账号](18-热切换Codex账号.md)。

<a id="system-default-vs-extra-accounts"></a>

<a id="codex-cli-login-vs-extra-accounts"></a>

## Codex CLI 登录账号与额外账号

**Codex CLI login** 使用你实际的 `~/.codex` 登录信息（与在 Orca 外直接运行 `codex` 所用的主目录相同）。Orca 管理的每个额外账号都会在 Orca 的账号数据目录下拥有独立的主目录，用于保存凭据。会话历史[默认共享](#mirrored-codex-home-files)。新启动的 Codex 使用当前账号。已打开的 Codex 聊天会在下条消息前切换过去。手动切换时，已在运行的终端会话会继续使用启动时的主目录，直至重启。启用 **Switch accounts automatically** 后，若确认已达用量上限，Orca 可以在本轮结束后重启符合条件的 Codex 终端和执行者。

<a id="mirrored-codex-home-files"></a>

## Codex 主目录中会被镜像同步的文件

**Codex CLI login** 直接使用 `~/.codex`。如果你自定义了 `CODEX_HOME`，该账号就会改用 `~/.codex` 的共享镜像。每个额外账号都在各自的主目录中运行，Orca 每次启动前都会从 `~/.codex` 镜像同步以下项目。

| 项目 | 方式 | 两边不一致时 |
| -------------------------------------------------------------- | --------------------------------- | ------------------------------------------------------------- |
| `config.toml` | 合并后复制 | 若上次同步后双方都改动了同一设置，以 `~/.codex` 为准 |
| `AGENTS.md`、`AGENTS.override.md`、`skills`、`hooks`、`plugins`、`prompts`、`themes` | 建立链接，失败则复制 | 保留账号自己的文件或文件夹 |
| `rules/*.rules` | 复制并命名为 `_orca-global-*.rules` | 保留账号自己的规则文件 |

- **在 Codex 内更改的设置**。模型等选项会写回 `~/.codex/config.toml`。账号内新增的文件夹信任设置和 MCP 服务器保留在该账号内。
- **登录与历史记录**。账号之间绝不会共享 `auth.json`。会话历史通过 `~/.codex` 共享，除非你关闭 **Settings → Agents → Share Codex history across accounts**。
- **WSL 账号**。Orca 只从发行版自己的 `~/.codex` 镜像同步 `config.toml`、`AGENTS.md` 和 `AGENTS.override.md`，三个文件均采用复制方式。

<a id="wrapper-scripts-that-set-codex_home"></a>

## 设置 `CODEX_HOME` 的包装脚本

Orca 将状态钩子安装在每次启动所用的主目录中。**Codex CLI login** 使用 `~/.codex`，额外账号则使用各自的主目录（通过 `CODEX_HOME` 传入）。如果 `PATH` 中优先找到的 `codex` 包装脚本总是导出另一个 `CODEX_HOME`，Codex 就会读取一个 Orca 未配置的主目录，导致状态钩子始终不触发，切换账号也不起作用。要保留自定义主目录，请按以下方法处理。

- 让包装脚本优先采用已经设置的主目录，这样额外账号仍可正常使用。

  ```bash
  export CODEX_HOME="${CODEX_HOME:-$HOME/.codex-openai}"
  ```

- 让 `~/.codex` 指向你的自定义主目录（先将已有的 `~/.codex` 移到其他位置，再执行 `ln -s ~/.codex-openai ~/.codex`），让 Codex CLI login 和包装脚本读取同一文件夹。

<a id="codex-0157-and-later"></a>

## Codex 0.157 及更高版本

如果 Orca 管理的账号主目录路径过长，无法用于 Codex 后台守护进程的套接字，Orca 会为此主目录禁用该守护进程，确保 Codex 能启动。无论从智能体选择器启动 Codex，还是在 Orca 终端输入 `codex`，此规则都适用。Orca 会将账号数据保留在原位，也不会修改系统的 `~/.codex/config.toml`。

在受影响的主目录中，`codex agents` 和依赖守护进程的恢复或继续会话功能均不可用。如果 Codex 仍报告 `path must be shorter than SUN_LEN`，请参见[故障排查](74-故障排查与常见问题.md)。

<a id="each-codex-terminal-runs-its-own-server"></a>

## 每个 Codex 终端运行独立的服务器

在 Codex 0.157 及更高版本中，Orca 终端里的每个 Codex 标签页默认都运行独立的后台服务器。这样既能准确显示各标签页的智能体状态，也能防止关闭一个 Codex 标签页时其他标签页跟着断开。这只对新终端生效。更新时已经打开的终端会沿用先前的行为，直至重新打开。

- 这种方式也有限制。每个标签页独立运行服务器时，Codex 的共享服务器功能（后台运行、`codex agents`，以及从 Codex 桌面应用或 IDE 打开的会话）看不到在 Orca 中启动的会话。
- 若要共享 Codex 服务器，请在打开新终端前关闭 **Settings → Agents → Separate server per Codex terminal**，或设置 `ORCA_CODEX_ISOLATE=0`（例如在 shell 启动文件中写入 `export ORCA_CODEX_ISOLATE=0`）。共享服务器上的 Codex 智能体概览将重新可用。
- 当你自行启动的 Codex 连上共享服务器时，Orca 会在该标签页顶部显示通知。点击其中的 **Fix** 可关闭共享。若标签页在更新前就已打开，提示会改为让你打开新终端。

<a id="nested-task-subagents"></a>

## 嵌套的 Task 子智能体

当 Codex 创建 Task 子智能体时，Orca 可在工作树智能体列表和[智能体仪表板](10-智能体与会话.md#agent-dashboard)中将它们作为子行显示在父智能体下方。点击箭头展开即可查看每个子项，点击子项会将焦点切换到父终端（子智能体没有独立窗格）。

<a id="hand-off-to-another-agent"></a>

## 交接给另一个智能体

在智能体终端标题栏或右键菜单中选择 **Hand Off to Agent**。Orca 会启动全新的智能体会话（可用相同或不同的 CLI），并根据先前的对话记录或捕获的上下文注入一段长度有限的交接提示。原会话保持不变，这项操作不会执行 `codex resume`。

<a id="restart-chip"></a>

## 重新启动按钮

Codex 退出后，重新启动按钮会用同一账号再次启动智能体。如果在会话中途切换过账号，希望用新账号重启，请先使用账号切换器，再重新启动。

<a id="usage--rate-limits"></a>

## 用量与速率限制

Orca 使用你现有的 Codex 登录信息获取当前账号的 Codex 用量，并在状态栏中显示。参见[用量与速率限制跟踪](26-用量与速率限制跟踪.md)。

<a id="codex-on-windows-wsl"></a>

## 在 Windows 上使用 Codex（WSL）

和 macOS、Linux 一样，Windows 上的 Codex 在实际的 `~/.codex` 主目录中运行。更新后首次打开 Codex 终端时，Orca 会显示一次性提示。Codex 可能再次要求你信任文件夹或批准命令，只在 Orca 内添加的 MCP 服务器也需要重新添加。原本已打开的 Codex 终端会继续使用 Orca 先前的主目录，直至重新打开。

在 Windows 上，Orca 可以运行宿主系统中安装的 Codex，也可运行 WSL 发行版中的 Codex。在账号切换器中添加由 WSL 托管的 Codex 账号后，Orca 会在该发行版内创建一个独立的账号主目录（位于 `~/.local/share/orca/codex-accounts/<id>/home`），将其映射为宿主系统中的 `\\wsl.localhost\<distro>\...` 路径以读取身份验证信息，并通过选中的发行版启动 Codex、热切换账号和获取速率限制数据。若目标发行版中未安装 Codex，**Add account** 对话框会报告失败，并提示哪个发行版缺少可执行文件，便于你补装。

---

[上一篇 · 如何在 Orca 中使用 GLM-5.4](15-如何在Orca中使用GLM-5.2.md)  ·  [下一篇 · 在 Orca 中使用 Cursor CLI](17-在Orca中使用CursorCLI.md)
