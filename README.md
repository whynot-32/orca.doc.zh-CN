# Orca 中文文档

> [!NOTE]
> 本文档由 AI 翻译，属于非官方简体中文译本，可能存在误译或更新延迟。**具体细节以 [Orca 官方英文手册](https://orca.dev/docs) 为准。**

根据 [Orca 官方文档](https://orca.dev/docs) 翻译，收录截至 2026-12-28 的全部 75 页，按官方导航顺序排列。

用浏览器打开 [index.html](index.html) 即可离线阅读和全文搜索。也可以在下面选择 Markdown 章节。

命令、配置键、快捷键、报错原文及部分界面名称保留英文，方便在应用中查找和复制。原版演示视频和截图均附有中文说明。网页中可直接播放视频，Markdown 中可点击封面或播放链接打开 MP4 文件。正文、图片和视频均可离线查看，访问官网、下载安装包和其他外部资源时需要联网。

## 最近更新

<!-- latest-update -->

**2026-12-28 · 新增 MiniMax Code 聊天、机器人群组自动化和远程服务器升级说明，更新设置路径**

- 更新 [安装](docs/02-安装.md)。更新 Linux AppImage 用户注册 CLI 的入口，可在 General 的 Command line 中完成注册。
- 更新 [从 Conductor 迁移](docs/04-从Conductor迁移.md)。说明迁移 Conductor 初始化脚本后，如何在项目的 Hooks & cleanup 中检查命令来源，避免重复执行。
- 更新 [工作树](docs/05-工作树.md)。更新共享路径、默认主机与工作区快捷键的设置位置，移除共享 node_modules 的示例。
- 更新 [多仓库项目与任务文件夹](docs/06-多仓库项目与任务文件夹.md)。说明带有 Skills 页面的 Orca 版本在哪里配置多仓库项目继承的全局 MCP 服务器。
- 更新 [orca.yaml 与 .worktreeinclude](docs/07-orca.yaml与.worktreeinclude.md)。更新初始化脚本和共享路径的项目设置入口，建议在初始化时构建大型依赖目录。
- 更新 [标签页、窗格与分屏布局](docs/09-标签页、窗格与分屏布局.md)。说明如何在 Keyboard shortcuts 中重新分配标签页和窗格快捷键。
- 更新 [智能体与会话](docs/10-智能体与会话.md)。更新智能体看板的快捷键设置入口和智能体权限选项名称。
- 更新 [支持的智能体](docs/13-支持的智能体.md)。将 MiniMax Code 加入支持列表，说明可通过 mcode acp 使用结构化聊天。
- 更新 [热切换 Codex 账号](docs/18-热切换Codex账号.md)。说明有 Skills 页面时，如何在 Skills & MCP 中为多个 Codex 账号配置共用的服务器。
- 更新 [设置 Hermes Agent](docs/21-设置HermesAgent.md)。更新 Hermes 内嵌图表的设置路径，可在 Chat & voice 中找到 Inline visuals。
- 更新 [聊天界面（原生聊天）](docs/22-聊天界面（原生聊天）.md)。补充 MiniMax Code 的登录、配置和权限范围，说明如何启用 Claude Artifacts，并更新聊天设置路径。
- 更新 [MCP 服务器](docs/23-MCP服务器.md)。区分全局和项目级 MCP 服务器的配置入口，补充带有 Skills 页面的版本所用路径。
- 更新 [智能体会话历史](docs/24-智能体会话历史.md)。更新跨主机会话搜索入口，说明如何用 Enable everywhere 在所有主机上启用搜索。
- 更新 [智能体休眠](docs/25-智能体休眠.md)。更新用于显示或隐藏休眠工作区的快捷键设置入口。
- 更新 [用量与速率限制跟踪](docs/26-用量与速率限制跟踪.md)。更新 Claude 用量检查开关名称，说明紧凑模式何时会显示用量窗口名称。
- 更新 [智能体钩子与记忆](docs/27-智能体钩子与记忆.md)。说明如何在项目的 Hooks & cleanup 中按用户配置工作树初始化命令。
- 更新 [差异查看器](docs/28-差异查看器.md)。说明如何在编辑器的 Diffs 分组中调整差异视图的默认换行方式。
- 更新 [标注 AI 生成的差异](docs/29-标注AI生成的差异.md)。更新为“向智能体发送审查备注”绑定快捷键的设置入口。
- 更新 [在 Orca 中提交和推送](docs/31-在Orca中提交和推送.md)。说明如何在 Git & review 的 Action recipes 中配置提交和拉取请求等操作所用的 AI 命令。
- 更新 [Jira 事项抽屉](docs/34-Jira事项抽屉.md)。说明如何在 Integrations 中隐藏 Jira 任务来源。
- 更新 [Monaco 编辑器与自动保存](docs/35-Monaco编辑器与自动保存.md)。更新自动保存、保存时格式化、Git blame 和编辑器自动换行的设置路径。
- 更新 [Markdown 富文本编辑器](docs/36-Markdown富文本编辑器.md)。新增粘贴电子表格单元格创建可编辑表格的操作，更新审查快捷键和公开分享设置路径。
- 更新 [工作树专属浏览器](docs/39-工作树专属浏览器.md)。补充智能体操作浏览器时的标签页提示，更新浏览器、快捷键和公开分享设置路径。
- 更新 [设计模式](docs/40-设计模式.md)。更新为“标注页面元素”重新绑定快捷键的设置入口。
- 更新 [浏览器配置](docs/41-浏览器配置.md)。更新浏览器身份、Cookie 导入与清理以及默认配置的设置路径。
- 更新 [机器人快速入门](docs/45-机器人快速入门.md)。说明怎样将 GitHub 任务发给机器人，以及外部聊天服务接收附件后如何在 Orca 中查看。
- 更新 [机器人的连接器](docs/47-机器人的连接器.md)。补充 Telegram 与飞书群消息触发自动化的条件、权限和回复方式，更新 GitHub 账号管理入口。
- 更新 [终端](docs/50-终端.md)。更新终端剪贴板、链接、图片预览、渲染、快捷键和悬浮工作区的设置路径。
- 更新 [Orca 的运行方式](docs/51-Orca的运行方式.md)。说明添加 SSH 主机与配对远程服务器时使用的 Remote hosts 入口。
- 更新 [SSH 工作树](docs/52-SSH工作树.md)。更新 SSH 目标、配置导入和远程命令的设置位置，以及工作区的 Open in 选项路径。
- 更新 [远程 Orca 服务器](docs/53-远程Orca服务器.md)。补充 Linux 无桌面环境的部署、远程升级、手动更新和回滚流程，说明如何从其他电脑访问 Windows 上的 WSL 项目。
- 更新 [WSL 主机](docs/54-WSL主机.md)。说明 Windows 上使用 WSL 主机需要桌面应用，以及如何共享已迁移到 WSL 主机的项目。
- 更新 [Orca CLI 概览](docs/55-OrcaCLI概览.md)。更新注册 CLI 和允许发布公开成果链接的设置路径。
- 更新 [Orca CLI 命令参考](docs/56-OrcaCLI命令参考.md)。说明列表命令和详情命令返回的 JSON 在内嵌图标上的差别，更新命令行、分享和远程主机设置路径。
- 更新 [多智能体编排](docs/57-多智能体编排.md)。说明 OpenCode 2 在聊天模式下可使用 provider/model 格式的模型 ID 和可选的 --effort 参数。
- 更新 [Orca 技能注册表与 MCP](docs/61-Orca技能注册表与MCP.md)。说明带有 Skills 页面的 Orca 版本如何通过 Skills & MCP 添加服务器。
- 更新 [移动端配套应用](docs/62-移动端配套应用.md)。补充在 iPhone 和 iPad 上保存视频及分享 WebM 的方法，更新对话列表和默认智能体视图的入口。
- 更新 [智能体动态](docs/65-智能体动态.md)。说明动态收件箱首次打开时只显示未读项，之后会记住上次选择的筛选方式。
- 更新 [通过 SSH 在远程机器上工作](docs/70-通过SSH在远程机器上工作.md)。更新远程工作树教程中添加 SSH 主机的步骤，可从 Remote hosts 进入。
- 更新 [设置参考](docs/71-设置参考.md)。补充 Claude Artifacts 开关的作用和覆盖规则，列出终端分屏动画与均分选项的默认值，并更新设置名称。
- 更新 [隐私与遥测](docs/73-隐私与遥测.md)。更新关闭遥测的设置路径，说明旧版 Claude Code 拒绝模型时的采样比例及排除字段。
- 更新 [故障排查与常见问题](docs/74-故障排查与常见问题.md)。说明 macOS 注册命令行工具时优先使用 /usr/local/bin，目录不存在时改用 ~/.local/bin，并更新远程主机排查入口。
- 更新 [排查 GitHub 错误](docs/75-排查GitHub错误.md)。更新 GitHub API 配额查看路径，可在 Git & review 中找到 GitHub API budget。

<!-- /latest-update -->

<!-- contents -->

## 入门

1. [Orca 是什么？](docs/01-Orca是什么.md)

2. [安装](docs/02-安装.md)

3. [第一次同时运行三个智能体](docs/03-第一次同时运行三个智能体.md)

4. [从 Conductor 迁移](docs/04-从Conductor迁移.md)

## Orca 核心概念

5. [工作树](docs/05-工作树.md)

6. [多仓库项目与任务文件夹](docs/06-多仓库项目与任务文件夹.md)

7. [orca.yaml 与 .worktreeinclude](docs/07-orca.yaml与.worktreeinclude.md)

8. [环境变量与密钥](docs/08-环境变量与密钥.md)

9. [标签页、窗格与分屏布局](docs/09-标签页、窗格与分屏布局.md)

10. [智能体与会话](docs/10-智能体与会话.md)

11. [会话恢复](docs/11-会话恢复.md)

12. [快速打开与跳转面板](docs/12-快速打开与跳转面板.md)

## 使用智能体

13. [支持的智能体](docs/13-支持的智能体.md)

14. [在 Orca 中使用 Claude Code](docs/14-在Orca中使用ClaudeCode.md)

15. [如何在 Orca 中使用 GLM-5.2](docs/15-如何在Orca中使用GLM-5.2.md)

16. [在 Orca 中使用 Codex](docs/16-在Orca中使用Codex.md)

17. [在 Orca 中使用 Cursor CLI](docs/17-在Orca中使用CursorCLI.md)

18. [热切换 Codex 账号](docs/18-热切换Codex账号.md)

19. [设置 Antigravity CLI](docs/19-设置AntigravityCLI.md)

20. [Antigravity 账号](docs/20-Antigravity账号.md)

21. [设置 Hermes Agent](docs/21-设置HermesAgent.md)

22. [聊天界面（原生聊天）](docs/22-聊天界面（原生聊天）.md)

23. [MCP 服务器](docs/23-MCP服务器.md)

24. [智能体会话历史](docs/24-智能体会话历史.md)

25. [智能体休眠](docs/25-智能体休眠.md)

26. [用量与速率限制跟踪](docs/26-用量与速率限制跟踪.md)

27. [智能体钩子与记忆](docs/27-智能体钩子与记忆.md)

## 代码评审与交付

28. [差异查看器](docs/28-差异查看器.md)

29. [标注 AI 生成的差异](docs/29-标注AI生成的差异.md)

30. [代码来源归属](docs/30-代码来源归属.md)

31. [在 Orca 中提交和推送](docs/31-在Orca中提交和推送.md)

32. [托管平台上的代码审查、议题与 Actions](docs/32-托管平台上的代码审查、议题与Actions.md)

33. [Linear 事项抽屉](docs/33-Linear事项抽屉.md)

34. [Jira 事项抽屉](docs/34-Jira事项抽屉.md)

## 编辑与预览

35. [Monaco 编辑器与自动保存](docs/35-Monaco编辑器与自动保存.md)

36. [Markdown 富文本编辑器](docs/36-Markdown富文本编辑器.md)

37. [HTML、Mermaid、PDF 与图片查看器](docs/37-HTML、Mermaid、PDF与图片查看器.md)

38. [文件资源管理器与外部拖放](docs/38-文件资源管理器与外部拖放.md)

## 浏览器与设计模式

39. [工作树专属浏览器](docs/39-工作树专属浏览器.md)

40. [设计模式](docs/40-设计模式.md)

41. [浏览器配置](docs/41-浏览器配置.md)

## 插件

42. [安装和管理插件](docs/42-安装和管理插件.md)

43. [添加自定义插件目录](docs/43-添加自定义插件目录.md)

44. [构建插件和插件目录](docs/44-构建插件和插件目录.md)

## 机器人

45. [机器人快速入门](docs/45-机器人快速入门.md)

46. [机器人的使用场景](docs/46-机器人的使用场景.md)

47. [机器人的连接器](docs/47-机器人的连接器.md)

48. [导入机器人](docs/48-导入机器人.md)

49. [机器人的安全性](docs/49-机器人的安全性.md)

## 终端

50. [终端](docs/50-终端.md)

## 远程运行与 SSH

51. [Orca 的运行方式](docs/51-Orca的运行方式.md)

52. [SSH 工作树](docs/52-SSH工作树.md)

53. [远程 Orca 服务器](docs/53-远程Orca服务器.md)

54. [WSL 主机](docs/54-WSL主机.md)

## 命令行与自动化

55. [Orca CLI 概览](docs/55-OrcaCLI概览.md)

56. [Orca CLI 命令参考](docs/56-OrcaCLI命令参考.md)

57. [多智能体编排](docs/57-多智能体编排.md)

58. [定时自动化](docs/58-定时自动化.md)

59. [操作计算机](docs/59-操作计算机.md)

60. [工作树检查点](docs/60-工作树检查点.md)

61. [Orca 技能注册表与 MCP](docs/61-Orca技能注册表与MCP.md)

## 移动端

62. [移动端配套应用](docs/62-移动端配套应用.md)

63. [在 Android 上安装 Orca Mobile](docs/63-在Android上安装OrcaMobile.md)

## 通知与收件箱

64. [通知与收件箱](docs/64-通知与收件箱.md)

65. [智能体动态](docs/65-智能体动态.md)

## 实操教程

66. [让三个智能体同时尝试同一任务](docs/66-让三个智能体同时尝试同一任务.md)

67. [逐行评审 AI 差异](docs/67-逐行评审AI差异.md)

68. [在 10 个工作树之间切换](docs/68-在10个工作树之间切换.md)

69. [使用设计模式修复界面缺陷](docs/69-使用设计模式修复界面缺陷.md)

70. [通过 SSH 在远程机器上工作](docs/70-通过SSH在远程机器上工作.md)

## 设置参考

71. [设置参考](docs/71-设置参考.md)

72. [托管配置（MDM）](docs/72-托管配置（MDM）.md)

## 隐私与遥测

73. [隐私与遥测](docs/73-隐私与遥测.md)

## 故障排查与常见问题

74. [故障排查与常见问题](docs/74-故障排查与常见问题.md)

75. [排查 GitHub 错误](docs/75-排查GitHub错误.md)

<!-- /contents -->

## 来源与许可

原文及配图来自 [Orca 文档站](https://orca.dev/docs)。[官方源仓库](https://github.com/stablyai/orca/tree/main/docs/site) 采用 [MIT 许可证](LICENSE)。原作版权归 Lovecast Inc. 所有。
