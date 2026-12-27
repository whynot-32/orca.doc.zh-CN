# 托管平台上的代码审查、议题与 Actions

[全部文档](../README.md) · 代码评审与交付 · 32 / 75 · [英文原文](https://orca.dev/docs/review/github)

> 直接在每个工作树中查看 GitHub 拉取请求、GitLab 合并请求、堆叠的 PR、CI 检查、议题和 GitHub Projects。

工作树内置了托管平台的代码审查功能。Orca 将工作树与对应的拉取请求（PR）或合并请求（MR）关联，直接显示审查状态，并允许你在应用内对议题分类和处理。

[![集成 GitHub 后，无须离开工作树即可打开 PR、关注检查结果和处理议题。](../assets/images/orca-github.jpg)](../assets/videos/orca-github.mp4)

[▶ 播放本地演示视频（MP4）](../assets/videos/orca-github.mp4)

*集成 GitHub 后，无须离开工作树即可打开 PR、关注检查结果和处理议题。*

<a id="connecting-a-provider"></a>

## 连接服务商

从[设置 → 集成](71-设置参考.md)连接仓库使用的服务商。Orca 对 GitHub Actions 和 GitHub 议题的支持最全面，GitLab 合并请求和议题也采用同样的工作树审查流程。

在同一窗格中可以直接连接 Bitbucket Cloud。选择 **Connect**，使用 **Email & API token** 或 **Access token**。Orca 会在保存前验证凭据，并支持从 Source Control 创建拉取请求。Bitbucket Cloud 不支持草稿 PR，所以表单会隐藏 Draft 开关。`ORCA_BITBUCKET_*` 环境变量仍优先于已保存的凭据。Azure DevOps 和 Gitea 的拉取请求会与 GitHub、GitLab 和 Bitbucket 的请求一同出现在工作树侧边栏和 Checks 面板中。创建工作树时，系统会在推送前检查它们是否存在远程冲突。

<a id="reviews"></a>

## 代码审查

- 推送工作树中的分支后，从 Source Control 面板发起托管审查。创建前请确认基准分支、标题、描述和草稿状态。
- 创建或打开托管审查时，Source Control 的分支信息行始终显示当前分支。Create PR 操作不会取代分支标签。
- 已关联的审查会连同状态一起显示在侧边栏，便于判断分支的审查仍然开放、已经合并还是已经关闭。
- 如果 Orca 已获取关联 PR 或 MR 的 URL，分支信息行会显示一个小巧的 **Open review page in browser** 链接。单击即可跳转至 GitHub、GitLab、Bitbucket、Azure DevOps 或 Gitea 上的审查页面，无须打开内置 PR 视图。
- 从已关联的审查或议题的更多操作菜单中选择 **Open in Orca browser**，即可在当前工作树的浏览器标签页中打开相应 URL，无须离开终端或任务视图。
- 对于 GitHub 拉取请求，可以在侧边栏的 PR 操作菜单中复制审查链接，或在确认状态变更后关闭或重新打开审查。
- 对于处于草稿状态的 GitHub 拉取请求和 GitLab 合并请求，可使用侧边栏操作 **Mark ready for review** 或 **Close**。前者会移除 GitLab 的 Draft/WIP 状态。审查仍是草稿时，合并和自动合并均不可用。
- 如需更改已关联的 GitLab 合并请求，可打开 Checks 侧边栏中的审查链接菜单，选择 **Unlink MR** 或 **Link another MR**。
- 在 SSH 工作区中，GitLab 合并请求和议题操作根据工作区主机的 `GITLAB_HOST` 进行路由，确保写入正确的服务器。
- GitHub 检查、审查和评论可直接在 PR 标签页中打开。GitLab 合并请求和议题也在同一审查界面中打开。
- GitHub PR 页面的标签页下方有状态栏，显示审查状态和下一步可用操作。Files 工具栏用于控制文件树、统一或分栏布局、空白字符、自动换行及文件折叠。将文件标记为 **Viewed** 后，等 GitHub 确认变更，文件就会自动折叠。
- 对于 GitLab 流水线，**Checks** 侧面板除了顶层作业，还会列出桥接作业和子流水线作业。如果作业提供跟踪日志，展开时即可加载。日志与 GitHub 检查详情在同一位置打开，便于查看失败原因，避免只看到“无内嵌详情”的提示。
- 在 Checks 面板中，可以回复审查讨论中的任意评论，包括根评论下的回复。
- GitHub PR 的对话评论和行内审查讨论中的评论都有表情回应选择器，提供与 GitHub 相同的八种回应（👍 👎 😄 😕 ❤️ 🎉 🚀 👀）。已经显示的表情标签可以点击来添加或取消回应。GitLab 评论不受影响。
- PR 评论分组按从新到旧排列，有新回复的讨论会排到顶部。Timeline 标签页仍按从旧到新排列。
- 当 GitHub 拉取请求有检查失败时，在 PR 视图中使用 **Fix broken checks**，可将失败的检查名称和链接交给智能体。
- 使用 PR 视图顶部的 **Review** 提交 GitHub 审查。先写摘要，选择 **Comment**、**Approve** 或 **Request changes**，然后提交（`⌘ Enter` / `Ctrl+Enter`）。Comment 和 Request changes 必须填写摘要。Approve 和 Request changes 要求文件已加载且提交已确定。提交这两种审查结论前，Orca 会检查当前提交。如果提交发生变化，需先刷新并审查新改动。自己的拉取请求只能使用 **Comment**，因为 GitHub 会拒绝其他两项。如果已在 github.com 开始审查，必须先在那里完成。同一对话框中的 **Review on GitHub** 会打开该 PR 的 Files 页面，供你逐行审查。没有可用于发送审查的本地仓库或配对服务器时，**Review** 会直接打开该页面。
- 若想在合并控件附近直接批准审查，可使用状态栏中合并按钮旁的 **Approve**。它会打开一个小框，让你填写可选评论后发送批准。批准生效后显示 **Approved**。此操作不适用于自己的拉取请求。在狭窄的 PR 视图中，这个控件会为合并按钮让出空间，请改用 **Review**。

<a id="auto-merge"></a>

### 自动合并

对于开放的 GitHub PR，PR 视图中的合并按钮提供 **Enable auto-merge**。启用后，一旦检查、必需的审查等要求全部满足，GitHub 就会自动合并分支。合并方式遵循仓库默认值，可为 **Squash and merge**、**Create merge commit** 或 **Rebase and merge**。仓库不允许的方式不会显示。使用同一控件中的 **Disable auto-merge** 可取消等待中的自动合并。基准分支使用 GitHub 合并队列时，同一控件会显示 **Merge when ready**，并将 PR 加入队列。如果 GitHub 报告 PR 处于草稿、已关闭、有冲突或不稳定状态，或仓库不允许自动合并，自动合并控件会隐藏，此时只能看到手动合并操作。

<a id="stacked-pull-requests"></a>

### 堆叠式拉取请求

创建 GitHub 拉取请求时，如果所选基准分支已有开放的 PR，表单会提供 **Stack this PR above #N**。勾选后会创建一个 GitHub Stack，或扩展父 PR 所在的现有堆叠。提交按钮会改为 **Create PR in stack**（也可能是 **Create draft PR in stack** 或 **Push & Create PR in stack**）。小型预览会显示父 PR 和新分支。此选项仅适用于 GitHub，且只在执行主机支持创建堆叠时出现。GitLab 合并请求和 Bitbucket 拉取请求仍逐个创建。

当 GitHub 将拉取请求登记为某个**堆叠**的一部分时，PR 侧边栏会显示可折叠的 **Stack #N** 关系图，标明当前 PR 在堆叠中的位置、堆叠大小及其基准分支。展开即可按顺序查看各层及其状态，包括开放、草稿、等待检查、检查失败、需要审查、有冲突、已合并和已关闭。单击某一层可在 Orca 中打开相应 PR。

支持堆叠的合并操作会将单个 PR 的合并按钮文字替换为 **Merge through #N · M PRs**。仓库使用合并队列时，显示 **Queue through #N · M PRs**。该操作涵盖当前 PR 及堆叠中位于它下方的所有 PR。如果堆叠元数据完整，确认界面会列出包含的 PR 编号。堆叠按原子方式合并，只要有一层无法合并，整个堆叠就都不会合并。对于普通的依赖式 PR 链，如果没有 GitHub 登记的堆叠元数据，仍使用常规的单 PR 合并流程。GitLab 合并请求保持不变。

<a id="issues"></a>

## 议题

议题抽屉允许你在 Orca 中浏览、筛选和编辑 GitHub 及 GitLab 议题。从 GitHub 议题或 PR 创建工作树时，会打开可交互的工作区创建表单，不会在后台静默创建。这样就能像其他创建方式一样使用议题命令自动化、SSH 目标和文件夹工作区。表单会预填任务名称并关联议题，让审查与任务保持关联。

对于 GitHub 议题，详情对话框中的 **Activity** 区域会将评论与时间线事件穿插显示，包括指派、提及、交叉引用、状态变化和项目列之间的移动。你可以在 Orca 中查看完整历史。

使用工作区侧边栏中的关联议题菜单可以直接复制议题链接，无须打开抽屉。

对于 GitLab 仓库，抽屉会列出所选项目中的开放议题，也可以筛选出指派给你的议题。

<a id="actions"></a>

## Actions

失败的 GitHub Actions 检查会在工作树上显示为红色标签。单击即可直接查看失败作业的日志。

<a id="tasks"></a>

## 任务

在 **Tasks** 中，GitLab Issues 和 MRs 视图都提供搜索框。可以按文本或编号（如 `#123`）搜索议题，搜索由 GitLab 执行。要在配对服务器上搜索议题，需要更新服务器。

Orca 在侧边栏 **Tasks** 入口中提供完整的 GitHub Projects 视图。你可以跨仓库浏览项目卡片、按来源仓库筛选、查看草稿拉取请求的状态，并从任意卡片创建工作树。看板型项目视图会呈现为可拖动卡片的看板。放下卡片时，状态字段会写回项目。表格等其他项目视图保留列表布局。

<a id="troubleshooting"></a>

## 故障排查

如果 PR 状态、检查或 Tasks 因速率限制、`gh` 身份验证、权限或网络问题而刷新失败，请参见 [排查 GitHub 错误](75-排查GitHub错误.md)。

<a id="next-steps"></a>

## 后续步骤

- [在 Orca 中提交和推送](31-在Orca中提交和推送.md)介绍如何暂存更改、推送分支并在托管平台发起审查。
- [Linear 事项抽屉](33-Linear事项抽屉.md)介绍如何在任务不来自 Git 托管平台时使用 Linear。
- [排查 GitHub 错误](75-排查GitHub错误.md)涵盖速率限制、身份验证和 `gh` 故障。

---

[上一篇 · 在 Orca 中提交和推送](31-在Orca中提交和推送.md)  ·  [下一篇 · Linear 事项抽屉](33-Linear事项抽屉.md)
