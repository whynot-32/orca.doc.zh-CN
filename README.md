# Orca 中文文档

> [!NOTE]
> 本文档由 AI 翻译，属于非官方简体中文译本，可能存在误译或更新延迟。**具体细节以 [Orca 官方英文手册](https://orca.dev/docs) 为准。**

根据 [Orca 官方文档](https://orca.dev/docs) 翻译，收录截至 2026-12-31 的全部 75 页，按官方导航顺序排列。

用浏览器打开 [index.html](index.html) 即可离线阅读和全文搜索。也可以在下面选择 Markdown 章节。

命令、配置键、快捷键、报错原文及部分界面名称保留英文，方便在应用中查找和复制。原版演示视频和截图均附有中文说明。网页中可直接播放视频，Markdown 中可点击封面或播放链接打开 MP4 文件。正文、图片和视频均可离线查看，访问官网、下载安装包和其他外部资源时需要联网。

## 最近更新

<!-- latest-update -->

**2026-12-31 · 补充跨工作区拖放、工作区清理规则和 Linux 服务器安装说明**

- 更新 [安装](docs/02-安装.md)。选择 Install 后会在后台下载更新，点击 Restart to Update 才会重启并安装。
- 更新 [工作树](docs/05-工作树.md)。说明新配置默认清理已完成任务的机器人工作区，并提醒即使关闭所有工作区清理规则，仍可能清除已删除工作区的聊天记录。
- 更新 [orca.yaml 与 .worktreeinclude](docs/07-orca.yaml与.worktreeinclude.md)。明确在 .worktreeinclude 中，否定模式无法排除按字面指定且已被 Git 忽略的路径。
- 更新 [标签页、窗格与分屏布局](docs/09-标签页、窗格与分屏布局.md)。介绍如何在同一主机的工作区之间拖放标签页和窗格，并说明终端进程、浏览器页面和未保存文件的处理方式。
- 更新 [会话恢复](docs/11-会话恢复.md)。更新 Quit Completely... 菜单项的名称，并说明完全退出后哪些终端会话不会恢复。
- 更新 [快速打开与跳转面板](docs/12-快速打开与跳转面板.md)。说明如何在 Keyboard shortcuts 中查找综合搜索快捷键，并标出默认搜索引擎的英文设置名。
- 更新 [热切换 Codex 账号](docs/18-热切换Codex账号.md)。添加 Codex 账号时，点击 Add Codex account 即可在浏览器中登录。
- 更新 [Antigravity 账号](docs/20-Antigravity账号.md)。保存和切换 Antigravity 账号的按钮分别改为 Save 和 Switch。
- 更新 [聊天界面（原生聊天）](docs/22-聊天界面（原生聊天）.md)。介绍如何在两秒内连按两次 Esc 停止智能体、控制 Shell 变量共享，以及隐藏或恢复聊天中的 MCP 应用。
- 更新 [智能体会话历史](docs/24-智能体会话历史.md)。介绍新用户默认开启的统一侧边栏，以及如何切换视图、暂时搁置对话串或将其标记为已完成。
- 更新 [智能体休眠](docs/25-智能体休眠.md)。说明如何用 Put idle agents to sleep 开启休眠，并用 Sleep after 设置空闲等待时间。
- 更新 [用量与速率限制跟踪](docs/26-用量与速率限制跟踪.md)。补全 OpenCode Go 会话 Cookie 的设置路径，更新 Copilot 点数和账号管理入口的名称。
- 更新 [差异查看器](docs/28-差异查看器.md)。在差异编辑器的操作菜单中选择 Collapse unchanged lines，可折叠连续的未改动行。
- 更新 [工作树专属浏览器](docs/39-工作树专属浏览器.md)。补全内存节省、链接打开方式和密码管理的设置路径，更新 SSH 工作区与标注工具的名称。
- 更新 [设计模式](docs/40-设计模式.md)。说明如何从浏览器工具栏的 Annotate, grab or draw 进入设计模式并切换工具。
- 更新 [浏览器配置](docs/41-浏览器配置.md)。说明如何在 Session & cookies 中刷新已导入的站点，或清除当前配置的全部 Cookie。
- 更新 [机器人的安全性](docs/49-机器人的安全性.md)。说明如何从机器人的提问名单中移除人员，事件自动化和 Webhook 仍需另行暂停。
- 更新 [终端](docs/50-终端.md)。更新远程终端输入预测和自定义 Shell 的设置路径，分别位于 Terminal interaction 和 Terminal shell。
- 更新 [远程 Orca 服务器](docs/53-远程Orca服务器.md)。新增 Linux 独立服务器的安装脚本、版本指定方法和启动配对步骤，说明哪些服务器仍需手动更新。
- 更新 [Orca CLI 命令参考](docs/56-OrcaCLI命令参考.md)。新增 cleanup rules 用法，说明如何用 JSON 查看完整预览，并提醒执行清理可能永久删除聊天记录。
- 更新 [多智能体编排](docs/57-多智能体编排.md)。移除启用编排开关的旧步骤，说明编排面板和开关暂不可用，以及如何确认 CLI 已连接 Orca。
- 更新 [使用设计模式修复界面缺陷](docs/69-使用设计模式修复界面缺陷.md)。更新修复界面缺陷教程中的标注入口，使用 Annotate, grab or draw 选取页面元素。
- 更新 [设置参考](docs/71-设置参考.md)。补充统一侧边栏的默认状态、智能体加载动画和 chat.showToolApps 配置，更新账号、终端、浏览器和听写等设置名称。
- 更新 [隐私与遥测](docs/73-隐私与遥测.md)。说明托管智能体更新和 Codex 终端恢复的采样范围，补充窗格按钮操作和 Antigravity 登录时记录的信息。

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

15. [如何在 Orca 中使用 GLM-5.4](docs/15-如何在Orca中使用GLM-5.2.md)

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
