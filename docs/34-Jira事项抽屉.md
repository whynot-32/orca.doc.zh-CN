# Jira 事项抽屉

[全部文档](../README.md) · 代码评审与交付 · 34 / 75 · [英文原文](https://orca.dev/docs/review/jira)

> 像处理 Linear 或 GitHub 事项一样，浏览、编辑 Jira Cloud 或自托管 Server/Data Center 的议题，并与工作树关联。

Jira 在任务抽屉中与 GitHub、Linear 并列。你可以在 Orca 内浏览和更新 Jira 议题，也可以从任意议题创建工作树。

<a id="connect-a-jira-site"></a>

## 连接 Jira 站点

1. 在侧边栏打开 **Tasks**，从来源选择器中选取 **Jira**。即使尚未保存凭据，Jira 也默认与 GitHub 和 Linear 并列。
2. 单击 **Connect Jira**。此时会弹出 **Connect Jira site** 对话框。
3. 选择 **Atlassian Cloud** 或 **Self-hosted**。

**Atlassian Cloud**（云端）

- **Jira Cloud site URL** 填写 Jira Cloud 站点 URL，例如 `https://example.atlassian.net`。
- **Atlassian email** 填写 Atlassian 账号的邮箱地址。使用限定权限范围的令牌时，此项可选。留空则使用 Bearer 身份验证。
- **Atlassian API token** 可在 [id.atlassian.com → Security → API tokens](https://id.atlassian.com/manage-profile/security/api-tokens) 创建，既可限定权限范围，也可不限定。

对于限定权限范围的令牌，浏览议题需要 `read:jira-work`，创建或编辑议题和评论需要 `write:jira-work`，验证账号和选择负责人需要 `read:jira-user`。要按看板列顺序排列，还需 `read:board-scope:jira-software`、`read:board-scope.admin:jira-software` 和 `read:project:jira`。缺少这些权限时，状态按字母顺序排列。

Orca 查询站点的云 ID 时不会发送令牌。之后，使用限定权限范围令牌的 API 请求将通过 `https://api.atlassian.com/ex/jira/<cloudId>` 路由。若提供了邮箱，Orca 会先尝试直接访问站点，只有收到 401 后才通过网关重试。浏览链接仍使用站点 URL。若缺少某项权限，Orca 会说明涉及的端点和所需权限，已保存的凭据不会被移除。

使用 SSH 连接时，令牌和 API 请求由远程运行时管理。旧版远程运行时仍要求提供邮箱和不限定权限范围的令牌。更新远程运行时即可使用限定权限范围的令牌。

**Self-hosted（自托管）**

- **Jira site URL** 填写 Server/DC 的基础 URL。如果 Jira 不在根路径 `/` 下，还需包含具体路径。
- 可选的身份验证方式如下。
  - **Personal access token** 使用 Bearer 个人访问令牌（PAT），较新的 Server/DC 推荐此方式。
  - **Username & password** 使用基本身份验证，适用于不支持 PAT 的旧版实例。

> **请使用 HTTPS。** Jira Cloud 和自托管 Jira 都应尽可能使用 `https://` URL。Orca 会在 `Authorization` 请求头中发送凭据，使用明文 HTTP 可能导致凭据在网络上传输时泄露。如果服务器只提供 HTTP，请先通过可信的 HTTPS 隧道或 VPN 保护连接，再接入 Orca。

4. 单击 **Connect**。Orca 会验证凭据并加载你的站点。

你可以连接多个 Atlassian 站点。连接至少一个站点后，Tasks 标题栏就会出现站点选择器。选择 **All sites** 可以合并查看所有站点的议题。

如果完全不用 Jira，可在 [Settings → Integrations](71-设置参考.md) 中将 Jira 从来源选择器里隐藏。

<a id="using-jira"></a>

## 使用 Jira

- 分别启用各个来源后，任务抽屉会在统一列表中显示 GitHub、Linear 和 Jira 议题。
- 搜索框既接受 JQL，也支持普通词语。不含 JQL 运算符的输入将用于搜索议题文本，支持部分词匹配。输入 `ABC-1` 这类符合议题键格式的内容时，会先精确查找该议题，未找到时再搜索文本。如果 Jira 对看似 JQL 的查询返回 400，Orca 会改为显示文本匹配结果，并在 **Details** 中保留 Jira 提供的原因。
- 打开议题，可在侧边抽屉中查看完整描述、评论和元数据。可直接编辑状态（通过可用的状态转换）、优先级、负责人和自定义字段。
- 使用抽屉中的评论输入框添加评论。
- 如果误关 **New Jira issue** 对话框，包括按 Escape、选择 Cancel、单击外部或关闭按钮，标题和描述都会保留。在同一次应用运行期间重新打开对话框即可恢复文字。创建成功后草稿会清除，应用重启后不保留。议题类型等选择器仍使用打开时的常规默认值。
- 同一对话框还允许你预先指定负责人。可选 **Automatic**（项目默认值）、**Assign to me**（`<name>`），或搜索任意可指派的用户。仅当 Jira 的创建界面允许填写负责人时才会显示此选择器，范围限定在所选项目和站点内。
- 从 Jira 议题创建工作树会预填任务名称，并将工作树关联到该议题，使代码审查与议题保持关联。
- 在 **Create workspace** 对话框中，也可将 Jira 议题 URL（`https://…/browse/ABC-123`）粘贴到名称字段，或将字段切换为 **Jira** 搜索，按文本选择议题。Orca 会填写工作区名称、关联议题，并在工作树卡片上显示议题键和摘要。单击议题标题即可打开相应链接。粘贴时支持匹配多个站点。如果多个已连接站点与 URL 同源，Orca 会询问使用哪个站点。如果没有匹配项，则会提示该站点尚未连接。
- Orca 按仓库记住上次使用的任务来源。以 Jira 为任务来源的仓库下次打开时会默认选择 Jira。

> **凭据的存储位置。** Atlassian API 令牌或自托管凭据通过系统钥匙串加密并保存在本地，仅用于调用你配置的 Jira 站点。如果停止使用 Orca，请从 Atlassian 账号设置中撤销令牌。

<a id="response-language"></a>

## 响应语言

Jira 可以根据请求指定的语言返回名称和消息，例如在账号未保存语言偏好时。Orca 自带的 Node 服务器（orcad）发送 Jira 请求时，默认请求英语。要指定其他语言，请在发送 Jira 请求的进程环境中设置 `ORCA_JIRA_ACCEPT_LANGUAGE`，例如 `ORCA_JIRA_ACCEPT_LANGUAGE=de`。对于远程主机，请在该主机上服务器进程（如 orcad）的环境中设置此变量。桌面环境中的变量不会传递到远程主机。此变量也适用于桌面应用。未设置时，桌面应用会发送来自操作系统的 Chromium 区域设置。Orca 设置中选择的语言不会改变这个请求头。

<a id="next-steps"></a>

## 后续步骤

- [Linear 事项抽屉](33-Linear事项抽屉.md)介绍在 Linear 中使用相同流程。
- [托管平台上的代码审查、议题与 Actions](32-托管平台上的代码审查、议题与Actions.md)介绍如何在 Jira 议题进入进行中状态后，将工作树交给托管平台审查。
- [在 Orca 中提交和推送](31-在Orca中提交和推送.md)介绍如何在 Orca 内完成分支交付。

---

[上一篇 · Linear 事项抽屉](33-Linear事项抽屉.md)  ·  [下一篇 · Monaco 编辑器与自动保存](35-Monaco编辑器与自动保存.md)
