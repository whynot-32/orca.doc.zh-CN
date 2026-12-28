# 在 Orca 中提交和推送

[全部文档](../README.md) · 代码评审与交付 · 31 / 75 · [英文原文](https://orca.dev/docs/review/commit-push)

> 在 Orca 中暂存、提交和带租约强制推送，通过 AI 操作配方生成提交及 PR 详情，查看 Git 提交图并解决冲突。

你可以在 Orca 中完成提交、推送和发起审查。提交面板紧邻差异查看器，适合常见工作流程。审查、暂存、提交和推送完成后，就可以继续下一项工作。

<a id="commit"></a>

## 提交

1. 在 Source Control 面板暂存已修改的文件。
1. 在底部面板编写提交信息，或使用 **Generate with AI**，让 Orca 根据已暂存的更改起草提交信息。
1. 焦点位于 Source Control 且主操作为 Commit 时，点击 **Commit**，或在 macOS 上按 `Cmd-Enter`，在 Windows/Linux 上按 `Ctrl-Enter`。

仓库中的提交前钩子会照常运行。钩子失败时，Orca 会直接在面板中显示输出。

提交失败时，可在失败详情中选择 **Fix with AI**，在当前工作树启动默认智能体，并附上钩子输出、此次尝试使用的提交信息和已暂存的文件列表。提示词仅要求智能体修复问题，不会要求它绕过钩子、提交、推送或发起审查。

<a id="push"></a>

## 推送

**Push** 会将工作树的分支推送到 `origin`，首次推送时还会设置上游分支。如果本地分支落后，Orca 不会擅自强制推送。

当你通过变基、修订或压缩提交等方式改写历史，并且远端只有本地提交的旧版本时，Source Control 面板会提供单独的 **Force push with lease** 操作，须由你明确选择。常规 Push 失败后不会自动改用此操作。按钮会标明即将替换的提交数量和上游分支名称，便于你确认影响范围。强制推送使用 `--force-with-lease`。如果本地记录的远端状态已过时，推送会中止，避免覆盖他人的提交。

<a id="open-a-hosted-review"></a>

## 在托管平台发起审查

推送分支后，使用 Source Control 面板中的托管审查操作创建拉取请求（PR）或合并请求（MR）。提交前请确认基准分支、标题、描述和草稿状态。Bitbucket Cloud 可以使用同一表单创建拉取请求。它不支持草稿 PR，因此表单中会隐藏 Draft。对于 GitHub，如果所选基准分支已有打开的 PR，可以选择 **Stack this PR above #N**。参见[堆叠式拉取请求](32-托管平台上的代码审查、议题与Actions.md#stacked-pull-requests)。

对于已推送的分支，**Create PR** 会在提交前运行已配置的生成智能体，起草标题和描述，避免发送占位标题和空正文。即使智能体返回的草稿状态不同，Orca 仍会保留你选择的 Draft 状态。

如果 Create PR 流程需要补做一次提交，而提交因钩子拒绝或工作树处于无法提交的状态而失败，对话框会给出详细的失败摘要，并显示钩子输出和后续操作按钮，方便你了解情况。使用摘要中的 **Fix with AI** 可将失败交给智能体处理，也可以自行解决后重新执行。

在创建审查的对话框中，使用 **Generate pull request details with AI**，可以让 Orca 根据分支差异和提交起草标题、描述和草稿状态。生成的文案会尽量用简短易懂的段落解释问题和解决方法，并指导如何引用关联的议题（关联 GitHub 议题时应使用 `Fixes` 还是 `Refs`）。Orca 会保留你选择的基准分支。如果描述为空，则拒绝提交并明确提示错误，方便重试，避免发出空正文。创建审查前请核对各个字段。如果将 OMP 选为操作智能体，Source Control AI 可以通过 OMP 执行这些生成操作。

<a id="per-repo-ai-action-recipes"></a>

## 按仓库配置 AI 操作方案

**Generate with AI**、**Generate pull request details with AI**、**Fix with AI** 和 **Resolve with AI** 都是 Source Control AI 操作。每项操作都有对应的**操作方案**，用于指定触发操作时 Orca 使用的智能体、CLI 参数和提示词模板。可在 [Settings → Git & review](71-设置参考.md) → **Action recipes** 中编辑，设为全局默认值或仅应用于当前仓库。对于提交信息、拉取请求详情、分支名称和聊天名称，可在操作卡片中选择智能体、**Model** 和 **Effort** 并保存。其他文本操作若未指定模型，默认使用提交信息的模型。原有的 Arguments 仍然有效。如果选择器替代了已识别的模型或推理强度参数，Orca 会在保存时移除对应参数。

提交信息模板可以使用 `{basePrompt}`、`{branch}`、`{stagedFiles}`、`{stagedPatch}` 和 **`{linkedIssue}`** 等变量。PR 详情还支持 `{baseBranch}`、`{currentTitle}`、`{currentBody}`、`{commitSummary}`、`{changedFiles}` 和 `{patch}`。

`{linkedIssue}` 会展开为工作区关联的 **GitHub 议题编号**。未关联时为空，包括仅使用 Linear 或 GitLab 的工作区。建议在提示词中用文字说明使用条件。直接写 `Fixes #{linkedIssue}` 会在未关联时变成 `Fixes #`。

如果仓库为某项操作设置了自己的方案，保存对全局默认值的更改不会影响它。设置窗格中的 **Repository overrides** 会列出哪些仓库使用了不同的配置，以及覆盖了哪些项目（智能体、CLI 参数或命令模板）。使用 **Review** 链接可以跳转到相应仓库的设置，更新或移除覆盖项。

<a id="amend"></a>

## 修订提交

修订提交需要明确选择 **Commit → Amend**。未经确认，Orca 不会修订已推送的提交。

<a id="source-control-panel"></a>

## 源代码管理面板

侧边栏的 **Source Control** 面板让你在当前视图中就能执行上述操作，包括暂存或放弃文件更改、编写提交信息，以及一键 **Commit**、**Push**、**Pull** 或 **Sync**。即使路径包含非 ASCII 字符，也会按 UTF-8 显示。即使变更文件列表有显示数量上限，**Stage all** 仍会暂存所有更改，因为主机会解析完整路径集合。

顶部的分支信息行在对比基准上方显示当前分支或分离的 HEAD（`branch → base`），旁边是 **Create PR** 或现有 PR 的链接。在创建 PR 或执行远程操作时，你始终能看到自己所在的分支。如果分支有可用的合并基点，一个小标签会显示相对于该分叉点新增和删除的总行数。这个数字来自一次范围差异对比，不会把暂存和未暂存区域的行数简单相加。如果主机提供分类统计，将鼠标悬停在标签上可查看 **Code breakdown**，包括 **Source**、**Tests** 和 **Generated**（仅在非零时显示）。分类仅根据路径推断，不分析文件内容。过长的分支名会截断，以免遮住标签。

**Committed** 显示从当前分支与所选基准分支的共同祖先起算的更改，排除仅发生在基准分支上的改动。如果未跟踪文件与自该共同祖先以来被删除或重命名的文件路径重叠，行数统计标签会清除原来的数字，直到重新得到准确总数。暂存该文件即可恢复准确统计。

单击 Source Control 中的分支名，可以直接切换或创建分支。文件夹工作区也提供 Source Control，每个已关联的仓库对应一张卡片。

从变更文件区的标题栏或其 **More** 菜单中打开 **Graph**，可浏览本地和远程分支、标签、提交及变更文件。选中一条提交后，可以检出它、拣选它或撤销它。

使用变更文件区的标题栏按钮可以切换 **View as tree** 和 **View as list**。右键单击已更改的文件，可选择 **Copy Path** 或 **Copy Relative Path**（相对于工作树根目录）。

面板底部的主按钮会随状态变化，让你单击一次即可执行下一步。有未暂存的更改时显示 **Stage Files**，然后变为 **Commit**，接着根据分支与上游的关系显示 **Push**、**Pull** 或 **Sync**。

当合并、变基、拣选或还原操作因冲突而暂停时，分支行会显示当前操作和下一项可用操作。如果已启用 AI 操作，可使用 **Resolve with AI**（**Resolve**）将冲突交给智能体处理，也可选择 **Review conflicts** 自行检查。准备好后使用 **Continue**。如果某一步失败，该行可能提供 **Retry**。要停止不再需要的进行中操作，请打开其 **⋯** 菜单，连续选择两次 **Abort**（**Abort merge** / **Abort rebase**）确认中止。

<a id="next-steps"></a>

## 后续步骤

- [托管平台上的代码审查、议题与 Actions](32-托管平台上的代码审查、议题与Actions.md)介绍如何连接承载审查的服务商。
- [标注 AI 生成的差异](29-标注AI生成的差异.md)介绍如何在提交前逐行添加备注。

---

[上一篇 · 代码来源归属](30-代码来源归属.md)  ·  [下一篇 · 托管平台上的代码审查、议题与 Actions](32-托管平台上的代码审查、议题与Actions.md)
