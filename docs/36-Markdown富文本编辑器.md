# Markdown 富文本编辑器

[全部文档](../README.md) · 编辑与预览 · 36 / 75 · [英文原文](https://orca.dev/docs/editing/markdown)

> 在所见即所得的 Markdown 富文本编辑器中使用斜杠菜单、GitHub 提示块、表格、Wiki 链接、审阅批注和成果分享。

Markdown 文件默认在富文本编辑器中打开，提供斜杠菜单、工具栏、图片和代码的内嵌预览以及内部链接自动补全。可在设置中选择默认的 Markdown 视图，或右键单击视图切换器进行设置。在编辑器标题栏的视图切换器中选择 **Source**，即可在 Monaco 中编辑 Markdown 源码。

在 macOS、Windows 和 Linux 上，Orca 会将自己注册为 Markdown 文件可选的**打开方式**，不会更改现有的默认编辑器。想在富文本编辑器中打开某个文件时，从操作系统的文件关联菜单中选择 Orca 即可。

[![Markdown 富文本编辑器中的斜杠菜单、内嵌预览和内部链接自动补全](../assets/images/orca-markdown-editor.jpg)](../assets/videos/orca-markdown-editor.mp4)

[▶ 播放本地演示视频（MP4）](../assets/videos/orca-markdown-editor.mp4)

*Markdown 富文本编辑器中的斜杠菜单、内嵌预览和内部链接自动补全*

对于超过 600 KB 的文件，Orca 会先打开源码编辑器，以保证输入流畅。如果仍要用富文本编辑器处理该文件，在回退提示栏中选择 **Open anyway**。此选择在关闭对应标签页前一直有效。文件若包含富文本编辑器无法安全保留的 Markdown 结构，就会继续使用源码编辑器。

<a id="slash-menu"></a>

## 斜杠菜单

在空行输入 `/` 打开斜杠菜单，可插入标题、列表、代码块、提示框、图片、Mermaid 图表和折叠块。

使用 `/toggle-text` 创建可折叠备注。如果想让折叠摘要具有标题样式，可使用 `/toggle-h1` 至 `/toggle-h5`。嵌套的折叠块也可直接编辑。Orca 将折叠块保存为可移植的 `<details>` / `<summary>` Markdown 结构，在 Orca 之外仍能预览文件。

<a id="callouts"></a>

## 提示框

GitHub 风格的提醒会显示为带标题的彩色提示框。如果引用块首行为 `> [!NOTE]`、`> [!TIP]`、`> [!IMPORTANT]`、`> [!WARNING]` 或 `> [!CAUTION]`，Orca 会显示相应图标和标题，避免将标记作为普通引用文字显示。此行为适用于 Orca 以只读方式渲染 Markdown 的所有位置，包括预览。

<a id="internal-links"></a>

## 内部链接

输入 `[[` 开始创建 Wiki 风格的链接。Orca 会自动补全工作树内的文件路径，并插入相对链接。

<a id="search"></a>

## 搜索

编辑器内的 Markdown 搜索以渲染后的文本为准。因此，无论标题写成 `# Install` 还是 `<h1>Install</h1>`，搜索“Install”都能找到。

<a id="review-annotations"></a>

## 审查标注

在 Orca 的富文本编辑器中审查 Markdown 时，选中渲染后的文本即可添加标注，无须切回 Markdown 源码。Orca 会将备注与选中的源码范围关联，让你在继续编辑渲染后文档的同时查看评论。

**Add review note** 的默认快捷键是 `Cmd+Shift+A` / `Ctrl+Shift+A`，可在 [Settings → Keyboard shortcuts](71-设置参考.md) 中重新绑定。

<a id="front-matter"></a>

## 文档头部元数据

富文本编辑器和渲染预览默认显示 YAML 和 TOML 格式的头部元数据（front matter），这样无须切换到 Markdown 源码即可查看文档和静态网站文章的元数据。如果只想看正文，打开编辑器的 **More actions**（`…`）菜单，取消勾选 **Front Matter**。在同一菜单中重新勾选即可恢复显示。此开关按文件生效，隐藏某篇文档的元数据不会影响其他文档。

<a id="tables"></a>

## 表格

将从电子表格中复制的单元格粘贴到富文本编辑器中，即可创建可编辑的表格。

Markdown 富文本表格支持以下按键。

| 按键 | 行为 |
| ------------------------------------------------------------- | ---------------------------------------------------------- |
| **Tab** / **Shift-Tab** | 移到下一个或上一个单元格。在末尾单元格按 Tab 会插入一行 |
| **Enter** | 移到下方单元格。在最后一行按下会添加一行 |
| 在整行为空时按 **Backspace** | 删除该行。若只剩一行，则删除整个表格 |
| 在同一行还有内容的空单元格中按 **Backspace** | 回到上一个单元格 |

使用 **Shift-Tab** 可以减少列表项或代码块中选中行的缩进。

光标位于表格内时，富文本编辑器工具栏会显示一键**插入或删除行列**的控件。右键单击表格单元格，在上下文菜单中也能找到这些结构调整命令。Table 子菜单只在目标为表格单元格时出现。还可以通过工具栏或任务清单命令在 Markdown 表格的单元格中添加或移除复选框。单击复选框即可勾选或取消勾选。

在 Markdown 预览中，宽表格会根据文字内容调整列宽。表格过宽时可横向滚动查看，各列不会被挤窄。

<a id="table-of-contents"></a>

## 目录

对于长文档，单击编辑器标题栏中的 **Table of Contents** 按钮（树形图标），可在编辑器左侧打开固定的标题大纲。单击标题可跳转到对应位置，折叠和展开控件便于浏览嵌套较深的章节。富文本和预览模式都支持该功能。

<a id="share-as-artifact"></a>

## 作为制品分享

单击编辑器标题栏中的 **Share as artifact**，即可通过已登录的 Orca 账号发布当前打开的 Markdown 文件，并自动复制公开查看链接。支持最大 **10 MiB** 的文件。需要启用 **Settings → Sharing → Artifacts → Allow publishing public artifact links**（新配置默认开启）。如果尚未登录或分享功能已关闭，Orca 会先提示你登录或开启分享。只要 Orca 仍保留文件与链接的映射，再次单击该按钮就能将当前版本发布到同一链接。可在侧边栏的 **Artifacts** 页面管理或删除链接。智能体和脚本可使用 `orca artifacts share|update|list|delete`，参见 [CLI 参考 → 制品](56-OrcaCLI命令参考.md#artifacts)。

---

[上一篇 · Monaco 编辑器与自动保存](35-Monaco编辑器与自动保存.md)  ·  [下一篇 · HTML、Mermaid、PDF 与图片查看器](37-HTML、Mermaid、PDF与图片查看器.md)
