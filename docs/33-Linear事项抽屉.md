# Linear 事项抽屉

[全部文档](../README.md) · 代码评审与交付 · 33 / 75 · [英文原文](https://orca.dev/docs/review/linear)

> 浏览、创建、更新 Linear 议题并将其关联到工作树，使用行内图片、草稿保存、看板和列表视图及智能体 CLI。

在任务抽屉中，Linear 与托管审查服务商并列。你可以浏览、创建和更新 Linear 议题，并像关联 GitHub 议题一样将它们关联到工作树。

<a id="setup"></a>

## 配置

1. 打开[设置 → 集成 → Linear](71-设置参考.md)。
1. 粘贴从 [Linear → Settings → API](https://linear.app/settings/api) 获取的个人 API 令牌。
1. 选择要查看的一个或多个团队。

<a id="using-linear"></a>

## 使用 Linear

- 任务抽屉在同一个视图中展示 GitHub 和 Linear 议题。
- 在 Linear 任务视图中使用 **Has Workspace** 模式，仅列出已关联本地工作树或文件夹工作区的议题。单击已关联工作区的行会打开该工作区。如果需要另一份检出副本，仍可从同一议题新建工作区。
- 从 Linear 议题创建工作树会打开与 GitHub 事项相同的交互式工作区创建表单，因此可以使用议题命令自动化、SSH 和文件夹工作区。Orca 会预填名称并附上议题 ID。如果 Linear 为该议题提供分支名，Orca 会使用 Linear 建议的名称作为工作树分支名，优先于根据标题生成的简短名称。议题详情菜单提供 **Copy suggested branch name**。
- 创建后，打开工作区卡片上的 **Edit Worktree Details**，在 **Issue** 字段选择 **Linear** 标签，或直接粘贴 Linear URL，就能关联或更改议题，无须重新创建工作树。GitHub 和 Linear 共用该字段，保存新关联时会替换之前的服务商关联。
- 打开议题详情视图可以更新状态、负责人、优先级、标签和估算值等字段。优先级使用 Linear 自带的图标，与 Linear 内看到的保持一致。
- 从 Linear 议题启动智能体时，Orca 会把议题描述、评论和子议题中嵌入的图片及媒体纳入提示词上下文，智能体可以直接查看设计稿或问题复现过程，无须你手动粘贴截图。议题描述中的 Linear 私有图片也能在抽屉中加载，不会显示损坏的图片占位符。
- 如果误关 **New Linear issue** 或 **New Linear project** 对话框，包括按 Escape、选择 Cancel、单击外部或关闭按钮，标题、描述以及项目名称、摘要和简介都会保留。在同一次应用运行期间重新打开对话框即可恢复文字。创建成功后，草稿会清除。应用重启后草稿不会保留。团队和项目选择器仍使用打开时的常规默认值。
- 长列表通过 **Load more** 分页加载。当项目议题较多，抽屉首次加载无法全部显示时尤其有用。
- 列表或看板、分组方式、排序方式、可见列和属性筛选等布局选择在重启后仍会保留。属性筛选按 **Linear 工作区分别保存**，切换工作区不会套用其他工作区的筛选条件。
- Orca 按仓库记住上次使用的任务来源（GitHub、Linear 或 Jira）。

> Linear 状态同步需要按团队主动开启。启用后，创建工作树时会将议题移至“In Progress”（进行中）。

<a id="agents-and-cli"></a>

## 智能体与 CLI

智能体可以通过 `orca linear` 及 `orca-linear` 技能读写 Linear。该接口提供兼容 MCP 的创建、更新和列表筛选功能（`save-issue`、`list-issues`、添加或移除关联关系），还支持 `--activity` 和 `--full` 等议题上下文参数。参见 [CLI 参考 → Linear](56-OrcaCLI命令参考.md#linear)。

<a id="next-steps"></a>

## 后续步骤

- [托管平台上的代码审查、议题与 Actions](32-托管平台上的代码审查、议题与Actions.md)介绍如何在任务开始后将代码审查状态关联到工作树。
- [在 Orca 中提交和推送](31-在Orca中提交和推送.md)介绍如何在 Orca 内完成分支交付。

---

[上一篇 · 托管平台上的代码审查、议题与 Actions](32-托管平台上的代码审查、议题与Actions.md)  ·  [下一篇 · Jira 事项抽屉](34-Jira事项抽屉.md)
