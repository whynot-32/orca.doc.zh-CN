# Orca 中文文档

> [!NOTE]
> 本文档由 AI 翻译，属于非官方简体中文译本，可能存在误译或更新延迟。**具体细节以 [Orca 官方英文手册](https://orca.dev/docs) 为准。**

根据 [Orca 官方文档](https://orca.dev/docs) 翻译，收录截至 2026-12-27 的全部 75 页，按官方导航顺序排列。

用浏览器打开 [index.html](index.html) 即可离线阅读和全文搜索。也可以在下面选择 Markdown 章节。

命令、配置键、快捷键、报错原文及部分界面名称保留英文，方便在应用中查找和复制。原版演示视频和截图均附有中文说明。网页中可直接播放视频，Markdown 中可点击封面或播放链接打开 MP4 文件。正文、图片和视频均可离线查看，访问官网、下载安装包和其他外部资源时需要联网。

## 最近更新

<!-- latest-update -->

**2026-12-27 · 补充 SSH 结构化聊天、远程与移动端机器人用法，更新 Antigravity 账号和配额说明**

- 更新 [工作树](docs/05-工作树.md)。关联 GitLab MR 创建工作区时，Orca 会在提交表单时重新确认分支，与 GitHub PR 的处理方式一致。
- 更新 [Antigravity 账号](docs/20-Antigravity账号.md)。通过 Google 登录时，切换已保存的 agy 账号也会影响新建聊天。使用 Gemini API 密钥或 Google Agent Platform 的聊天沿用各自配置。
- 更新 [设置 Hermes Agent](docs/21-设置HermesAgent.md)。说明如何在运行 Orca 托管服务器的 SSH 主机上使用 Hermes 聊天，以及 SSH 直连时的限制。
- 更新 [聊天界面（原生聊天）](docs/22-聊天界面（原生聊天）.md)。列出在 SSH 主机上使用结构化聊天、从历史记录续接对话的条件，以及仍需使用终端的情况。
- 更新 [用量与速率限制跟踪](docs/26-用量与速率限制跟踪.md)。列出不同 agy 版本的配额查询命令，说明统一登录需要 1.5.30 或更高版本才能查询配额，以及哪些聊天无法显示配额。
- 更新 [构建插件和插件目录](docs/44-构建插件和插件目录.md)。新增插件示例入口，可参考语法定义、TSX 面板、worker、命令和事件的实现。
- 更新 [机器人快速入门](docs/45-机器人快速入门.md)。介绍如何在文件夹内创建机器人、置顶条目和查看待处理请求，并说明在其他聊天中提及机器人不会启动它。
- 更新 [SSH 工作树](docs/52-SSH工作树.md)。说明如何在 SSH 主机上运行智能体并通过结构化聊天界面交互，以及主机、客户端和智能体各自需要支持的功能。
- 更新 [远程 Orca 服务器](docs/53-远程Orca服务器.md)。新增在已配对服务器上运行机器人的步骤，说明手机配对二维码如何选择地址以及怎样临时指定地址。
- 更新 [Orca CLI 概览](docs/55-OrcaCLI概览.md)。注明通过 npx 安装 Orca CLI 技能需要 Node.js 22.20 或更高版本。
- 更新 [多智能体编排](docs/57-多智能体编排.md)。说明 check 如何按紧急、高、普通的优先级分批选取未读邮件，再按到达顺序展示每一批。
- 更新 [定时自动化](docs/58-定时自动化.md)。说明自动化运行关联事件时，斜杠命令后会附上事件详情和重试说明，包括通过 Run now 重放的事件。
- 更新 [操作计算机](docs/59-操作计算机.md)。补充安装 orca-computer-use 技能所需的最低 Node.js 版本为 22.20。
- 更新 [Orca 技能注册表与 MCP](docs/61-Orca技能注册表与MCP.md)。补充 npx skills add 的 Node.js 版本要求，并链接到安装工具的快速入门指南。
- 更新 [移动端配套应用](docs/62-移动端配套应用.md)。介绍在 iOS 和 Android 上查看及创建机器人的步骤，以及如何在 Android 10 及以上版本将工作区视频保存到相册。
- 更新 [智能体动态](docs/65-智能体动态.md)。说明在哪里查看机器人的普通回复，以及如何在动态收件箱为空时将这些回复全部标为已读。
- 更新 [设置参考](docs/71-设置参考.md)。明确通过 Google 登录时，Antigravity 聊天与命令行共用同一个 agy 账号。
- 更新 [隐私与遥测](docs/73-隐私与遥测.md)。补充机器人操作、WSL 钩子、终端唤醒、自动化、账号切换与登录等事件的采样规则和排除字段。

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
