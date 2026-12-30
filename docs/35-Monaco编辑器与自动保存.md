# Monaco 编辑器与自动保存

[全部文档](../README.md) · 编辑与预览 · 35 / 75 · [英文原文](https://orca.dev/docs/editing/monaco)

> 使用 Orca 内置的 Monaco 编辑器编写代码，了解自动保存、冲突检测、保存时格式化、行尾符、行内 Git 责任追踪、更改视图和 TextMate 语法。

Orca 的代码编辑器采用与 VS Code 相同的 Monaco，并针对 Orca 做了少量调整。

<a id="autosave"></a>

## 自动保存

自动保存**默认关闭**（`editor.autoSave: false`）。可按 `Cmd-S`（macOS）或 `Ctrl-S`（Windows/Linux）手动保存，也可以开启 **Settings → General → Editor → Auto save**，在暂停编辑片刻后自动保存。默认延迟为 `1000` 毫秒，可通过 `~/.orca/settings.json` 中的 `editor.autoSaveDelayMs` 调整。

每次保存前，Orca 都会检查磁盘上的文件自该标签页上次读写以来是否发生变化。若有变化，自动保存会暂停，文件变更提示栏允许你比较差异、重新加载、保留自己的编辑，或明确选择覆盖磁盘版本。做出选择前，你的编辑会一直保留在标签页中。

<a id="final-newline"></a>

## 文件末尾换行

在 [Settings → General → Editor and diffs](71-设置参考.md) 中开启 **Insert final newline**（插入末尾换行符），即可在代码编辑器保存非空文件时补上缺失的末尾换行符。此选项默认关闭，会保留文件原有的 LF 或 CRLF 换行格式，并保持光标位置不变。Markdown 富文本编辑器、笔记本编辑器和 CSV 编辑器不受影响。

<a id="line-endings"></a>

## 换行符

新文件和还没有换行符的文件采用其工作区所在系统的换行格式。Linux 和 macOS 主机、WSL 主机以及通过 WSL 运行的 Windows 项目使用 LF，其他 Windows 环境使用 CRLF。要固定使用一种格式，请在 [Settings → General → Editor and diffs](71-设置参考.md) 的 **Line endings**（换行符）中选择 LF 或 CRLF。只有文件最多一行时才会设置换行格式。一旦已有换行符，Orca 就不会主动更改它们，你输入的行会保留原有格式。打开时已有换行符的文件，或因编辑器外部写入文本而获得换行符的文件，即使清空也会保留原有换行格式。外部带换行符的文本写入最多只有一行的文件时，文件会采用该文本的换行格式。如果在远程 SSH 主机或 Orca 服务器报告系统类型前就输入了多行，这些行会保留编辑器的初始换行格式。WSL 主机从一开始就按 Linux 处理，因此不受影响。Shell 脚本最初始终使用 LF。

<a id="format-on-save"></a>

## 保存时格式化

开启 **Settings → General → Editor and diffs → Format on save**，为各项目配置格式化程序命令和要包含的文件匹配模式，然后选择 **Save formatter**。格式化程序从标准输入读取文件文本，将格式化后的文本写入标准输出。请勿使用直接写入文件的参数。命令参数中可以使用 `${file}` 或 `${relativeFile}`。匹配的文件在手动保存和自动保存时都会执行格式化。

如果格式化程序失败，Orca 会给出提示并保存原始文本。目前尚不支持对 SSH 主机上的文件运行格式化程序。即使已为 SSH 配置格式化程序，Orca 也会提示并保存原始文本。请只配置你信任的命令。

<a id="per-host-editor-state"></a>

## 各主机独立的编辑器状态

不同主机上路径相同的文件会分别保存编辑器文本和撤销历史。打开与本地文件路径相同的远程文件时，不会暴露另一份文件的撤销记录。同一本地文件的多个标签页仍共享一个文本模型。

<a id="multi-cursor-go-to-find"></a>

## 多光标、跳转和查找

- `Cmd-D` 选中下一处匹配项。
- `Cmd-F` / `Cmd-Shift-F` 分别用于在文件内或工作树内查找。有选中文本时，文件内查找会将其预填到搜索框。
- `Cmd-Click` 在支持的情况下跳转到定义。可通过编辑器右键菜单查找引用，用 Back 和 Forward 在之前跳转过的位置间往返。对于支持的语言，编辑器还提供文件大纲和悬停详情，包括文件夹工作区和远程主机上的文件。

<a id="vim-keybindings"></a>

## Vim 键位

在 [Settings → General → Editor and diffs → Editor keybindings](71-设置参考.md) 中选择 **Vim**，或从文件标签页的 **⋯** 菜单切换 **Vim mode**。Vim 键位适用于文件和可编辑的差异视图。切换模式会保留编辑内容和撤销历史。

<a id="json-schemas"></a>

## JSON 架构

JSON 和 JSONC 文件可以使用自身的 `$schema` 或匹配的 SchemaStore 架构进行验证、自动补全及显示悬停信息。打开问题弹窗可检查验证问题。

<a id="git-blame"></a>

## Git 行级追溯

Git blame 状态项显示光标所在行的作者和日期。在仓库工作区中，选择它可打开对应提交。在 **Settings → General → Editor and diffs** 中开启 **Inline Git blame**，即可在代码旁显示注释。

<a id="changes-view-mode"></a>

## 更改视图模式

在任意编辑器标签页上切换 **Changes view mode**，可在保留光标位置的同时，直接在标签页中查看 HEAD 与工作树版本的文件差异。再次切换即可返回常规文件视图。

<a id="word-wrap"></a>

## 自动换行

文件编辑器默认会将长行自动折行。可从编辑器标签页的 **⋯** 菜单切换 **Word Wrap**，也可按 `Alt+Z`（与 VS Code 相同，可在 [Settings → Keyboard shortcuts](71-设置参考.md) 中重新绑定），或在 [Settings → General → Editor and diffs → Wrap lines in the editor](71-设置参考.md) 中设置默认值。此设置与仅影响差异编辑器的 **Wrap lines in diffs** 彼此独立。

<a id="minimap"></a>

## 代码缩略图

可在 [Settings → General → Editor and diffs](71-设置参考.md) 中为文件编辑器开启代码缩略图。此功能默认关闭，喜欢 VS Code 式概览栏的用户可以打开。

<a id="custom-editor-font"></a>

## 自定义编辑器字体

编辑器和差异视图默认使用与终端相同的字体。在 [Settings → General → Editor and diffs](71-设置参考.md) 中将 **Editor font family**（编辑器字体）留空，即可保持同步。指定字体则只会覆盖编辑器使用的字体，界面字体仍单独设置。

<a id="language-support"></a>

## 语言支持

除 Monaco 原生支持的语言外，Orca 还为 Solidity、Twig 模板、Quarto（`.qmd`）、R Markdown（`.Rmd`）及 `.bashrc`、`.zshrc` 等 Shell 启动配置文件提供语法高亮。Nim 和 Typst 通过 Orca 共享的 TextMate 语法层实现高亮，避免单个超长行导致窗口卡死。Orca 优先提供编辑器功能。请在终端窗格中运行类型检查器和静态分析工具。

<a id="next-steps"></a>

## 后续步骤

- [Markdown 富文本编辑器](36-Markdown富文本编辑器.md)介绍如何使用斜杠命令、表格和行内审查备注编辑 Markdown。
- [差异查看器](28-差异查看器.md)介绍如何对照基准引用审查改动，并为智能体标注差异块。

---

[上一篇 · Jira 事项抽屉](34-Jira事项抽屉.md)  ·  [下一篇 · Markdown 富文本编辑器](36-Markdown富文本编辑器.md)
