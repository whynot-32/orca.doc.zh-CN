# 排查 GitHub 错误

[全部文档](../README.md) · 故障排查与常见问题 · 75 / 75 · [英文原文](https://orca.dev/docs/github-errors)

> 诊断 Orca 的 PR 检查、任务和源代码管理中出现的 GitHub CLI 限流、认证失败、权限范围缺失和 API 错误。

Orca 通过本机或远程 Orca 主机上的 **GitHub CLI（`gh`）** 与 GitHub 通信。如果 PR 状态、检查、议题或任务刷新失败，原因几乎总是 GitHub 身份验证、权限或 API 速率限制，通常与 PR 面板本身无关。

本页介绍最常见的报错及解决方法。

<a id="quick-triage"></a>

## 快速判断

| 看到的提示 | 可能原因 | 先尝试什么 |
| -------------------------------------------------------------------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| “GitHub is rate-limiting requests”、“rate limit exceeded (core)” 或 “(graphql)” | 当前用户的 GitHub REST（core）或 GraphQL 配额已用完 | 等待重置，暂停额外的 `gh`、智能体或 Orca 操作，检查 [Settings → Git & review → GitHub API budget](71-设置参考.md) |
| “GitHub authentication is unavailable” 或 `gh auth` 提示 | `gh` 未登录、令牌过期或 `GITHUB_TOKEN` 有误 | 先运行 `gh auth status`，再运行 `gh auth login` |
| “GitHub did not allow access” 或 HTTP 403（不涉及速率限制） | 缺少权限范围或无权访问仓库 | 使用 `repo` 权限重新认证，必要时完成组织 SSO，并确认浏览器能打开 PR |
| “repository is unavailable” 或 HTTP 404 | 远端错误、无权访问私有仓库，或仓库已改名 | 检查 `git remote -v` 以及浏览器能否访问 |
| “GitHub is unreachable” 或超时 | 网络、代理、VPN 问题或 GitHub 服务中断 | 查看 [githubstatus.com](https://www.githubstatus.com/)，断开 VPN 后重试 |
| “GitHub CLI is unavailable” | Orca 使用的 PATH 中找不到 `gh` | 安装 `gh` 并重启 Orca |

<a id="rate-limits-most-common"></a>

## 速率限制（最常见）

GitHub 为每个**已认证用户**分配按小时计算的共享配额。**同一账号上的所有工具共用这份配额**，包括 Orca、终端中的 `gh`、调用 `gh` 的 Claude、Codex 和 Grok 智能体、CI 脚本、浏览器扩展及其他应用。

<a id="buckets-orca-cares-about"></a>

### Orca 关注的配额类别

| 类别 | 涵盖的操作 | 典型限制（已认证） |
| --------------- | ------------------------------------------------------------------------------------------------------------------------- | ----------------------------- |
| **REST（core）** | `gh api` REST 端点，包括查询分支对应的 PR、检查运行记录、PR 文件、议题评论和标签 | 每小时 5,000 次 |
| **GraphQL** | `gh pr view`、`list`、`checks`、`merge`、`edit`，以及 `gh issue view`、`close`、`reopen`、`edit`，项目和任务查询 | 每小时 5,000 点 |
| **搜索（Search）** | 通过搜索生成的列表 | 每分钟 30 次 |

主要配额耗尽时，REST 请求会返回 HTTP **403** 和 `API rate limit exceeded`，GraphQL 请求则会返回 `API rate limit already exceeded`。Orca 将这两种情况都归为速率限制，尽可能保留上次已知的 PR 状态，并在短时间内**暂停发起新的 `gh` 调用**，避免一次限流引起大量连续失败。

<a id="why-settings-can-look-ok-while-the-pr-panel-is-blocked"></a>

### 为什么设置显示正常，PR 面板却受限

**Settings → Git & review → GitHub API budget** 读取 GitHub 专用的 `rate_limit` 端点。该探测请求**不计入**速率限制，有时即便同一用户的实际 REST 请求已经返回 `remaining: 0`，探测结果仍显示有剩余额度。

几处信息不一致时，请按以下优先顺序判断。

1. **PR 或检查面板上的错误**，表示实际请求失败。
2. 实际的 CLI 检查结果（见下文）。
3. 设置中的配额数值，可用于参考，但仅来自探测请求。

还要注意区分 **GitHub API budget** 和账号页面下的 **Claude、Codex 或 Grok 用量**，后者是 AI 服务商的限制，与 GitHub REST 配额相互独立。

<a id="confirm-a-rate-limit-from-a-terminal"></a>

### 从终端确认限流

下列三条命令依次检查不消耗配额的探测端点、实际 REST 调用（PR 刷新、检查记录、PR 文件和评论）以及实际 GraphQL 调用（PR 详情和列表、合并、关闭或重新打开议题）。

```bash
# Probe (does not consume quota; can look healthier than reality)
gh api rate_limit --jq '.resources | {core, graphql, search}'

# Real REST call — PR refresh, check runs, PR files, and comments depend on this
gh api user -i 2>&1 | head -40

# Real GraphQL call — PR details, PR lists, merges, and issue close/reopen depend on this
gh api graphql -f query='{ viewer { login } }'
```

如果 `gh api user` 返回 **403**，并包含 `API rate limit exceeded` 和 `X-Ratelimit-Remaining: 0`，表示该账号的 REST 请求会一直受限到 `X-Ratelimit-Reset` 指定的时刻（Unix 时间戳，单位为秒）。如果 GraphQL 调用失败并提示 `API rate limit already exceeded`，则耗尽的是 GraphQL 配额。

<a id="what-usually-burns-the-quota"></a>

### 哪些操作容易耗尽配额

- 同时打开多个 Orca 窗口或 electron-dev 开发版本，每个实例都可能刷新 PR 或任务。
- 智能体自动执行 `gh`，例如分派 PR 或议题、轮询检查、批量查询 GraphQL。
- 大量使用任务功能或同时操作多个仓库，并刷新 PR 面板。
- 其他应用使用同一个 GitHub 用户令牌。

<a id="what-to-do"></a>

### 处理方法

1. **等待**错误提示或 `X-Ratelimit-Reset` 中所示的每小时重置时间。
2. **减少并发 GitHub 客户端**，退出多余的 Orca 实例并暂停批量 `gh` 自动化。
3. 限流期间不要反复刷新 PR 面板，Orca 已在自动降低请求频率。
4. 脚本尽量使用 GraphQL 批量查询。处理大量 PR 时，避免在个人账号上循环为每个 PR 单独发起 REST 请求。
5. 重置后若 PR 仍无法刷新，请按下一节重新检查身份验证。

<a id="authentication-problems"></a>

## 身份验证问题

Orca 沿用相应主机上 `gh` 所使用的认证信息。

<a id="check-status"></a>

### 检查状态

```bash
gh auth status -h github.com
gh api user --jq '{login, id}'
```

正常时应显示已经登录、令牌有效，且 `gh api user` 返回你的登录名。

<a id="common-footguns"></a>

### 常见误区

**Shell 配置文件中的 `GITHUB_TOKEN` 和 `GH_TOKEN`**<br />
如果导出了这些变量（例如将 `export GITHUB_TOKEN=$(gh auth token)` 写入 `~/.bash_profile` 或 `~/.zshrc`），`gh` 会优先使用它们而非系统密钥环中的值。环境变量中的令牌过期或有误，可能导致难以理解的认证或限流问题。请取消设置这些变量并重新登录。

```bash
unset GITHUB_TOKEN GH_TOKEN
gh auth logout -h github.com
gh auth login -h github.com
```

**令牌已过期或已撤销**<br />
`gh auth status` 可能显示令牌无效。请运行 `gh auth login` 或 `gh auth refresh`，再重启 Orca 以读取新凭据。

**组织的 SAML 单点登录（SSO）**<br />
组织的私有仓库可能要求为令牌完成 SSO 授权。在 GitHub 令牌设置中打开该组织的 SSO 授权链接，然后重试。

**远程工作树和 SSH 工作树**<br />
GitHub 身份验证**按主机分别进行**。在笔记本电脑上登录并不会让远程机器上的 `gh` 自动登录。通过 SSH 连接主机并在该机运行 `gh auth login`，或使用 Orca 为该环境提供的远程服务器 GitHub 配额视图。

<a id="permission-and-repository-errors"></a>

## 权限与仓库错误

| 现象 | 含义 |
| ---------------------------------------------- | ----------------------------------------------------------- |
| HTTP 403，未提及“rate limit” | 令牌缺少所需权限范围，或你无权查看该资源 |
| HTTP 404 或“could not resolve to a Repository” | 仓库不存在、已改名或对此令牌不可见 |
| “resource not accessible by integration” | 该应用或令牌类型无法执行此操作 |

可尝试以下解决方法。

- 在浏览器中使用与 `gh api user` 相同的用户登录，确认可打开相应 PR 或仓库。
- 重新认证，选择包含 `repo` 的经典权限范围。使用相关功能时也要包含 `read:org` 和 `project`。
- 对于 GitHub Enterprise，请确保 `gh` 已针对相应主机名完成认证（`gh auth login --hostname …`）。

<a id="network-and-github-outages"></a>

## 网络问题和 GitHub 服务中断

超时、“could not resolve host”或“GitHub is unreachable”都指向连接问题。

- 查看 [GitHub 服务状态](https://www.githubstatus.com/)。
- 尝试断开 VPN 或停用企业代理后连接。
- 在远程主机上确认可以通过 HTTPS 访问 `api.github.com`。

<a id="github-cli-missing"></a>

## 找不到 GitHub CLI

如果 Orca 报告 GitHub CLI 不可用，可依次检查以下项目。

1. 安装 [`gh`](https://cli.github.com/)。
2. 确认在普通终端中可以执行 `which gh`。
3. 彻底退出并重新打开 Orca，使 PATH 保持一致。
4. Windows 上请安装到 Orca 实际启动的环境中，注意区分 WSL 和原生 Windows。

<a id="how-orca-behaves-when-github-fails"></a>

## GitHub 出错时 Orca 的行为

- **限流或服务中断**时，PR 和检查面板优先显示**上次已知的状态**以及简短横幅，尽量保留界面内容。
- **明确的认证或权限错误**会在空白状态说明或横幅中清楚提示你修复登录或访问权限。
- **熔断机制**。主要速率限制导致 403 后，Orca 会短暂拒绝为相应类别（`gh` 所用的 `core`、`search` 或 `graphql` 配额）启动新的调用，以保持应用响应并避免情况恶化。

<a id="check-github-api-budget-in-orca"></a>

## 在 Orca 中检查 GitHub API 配额

打开 **[Settings → Git & review](71-设置参考.md)**，找到 **GitHub API budget**。

- 查看 GitHub 探测请求返回的 **REST、搜索和 GraphQL** 剩余额度。
- 等限流结束后刷新。
- 使用远程 Orca 服务器时，请在远程高级配额视图中查看**服务器端**的 `gh` 身份。本地设置只显示桌面客户端。

<a id="still-stuck"></a>

## 问题仍未解决时

1. 在 Orca 使用的同一台机器上，以同一用户在终端执行 `gh pr view` 或 `gh api user` 复现一次。
2. 复制 Orca 中已分类的错误文本和已脱敏的 `gh auth status` 输出，并收集 [Orca 日志](74-故障排查与常见问题.md#logs)。
3. 附上这些资料提交问题，并说明终端中的 `gh` 是否以相同方式失败。

- [GitHub Issues](https://github.com/stablyai/orca/issues)
- [Discord](https://discord.gg/fzjDKHxv8Q)

<a id="related"></a>

## 相关文档

- [托管平台上的评审、议题和 Actions](32-托管平台上的代码审查、议题与Actions.md)介绍依赖 GitHub 的 PR 和检查功能。
- [设置参考](71-设置参考.md)介绍集成与 Git 面板。
- [用量与速率限制跟踪](26-用量与速率限制跟踪.md)介绍 AI 服务商（Claude 和 Codex）的用量限制，与 GitHub API 配额分开计算。
- [故障排查与常见问题](74-故障排查与常见问题.md)涵盖 Orca 的一般问题。

---

[上一篇 · 故障排查与常见问题](74-故障排查与常见问题.md)
