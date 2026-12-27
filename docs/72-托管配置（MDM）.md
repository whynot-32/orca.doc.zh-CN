# 托管配置（MDM）

[全部文档](../README.md) · 设置参考 · 72 / 75 · [英文原文](https://orca.dev/docs/managed-configuration)

> 在 macOS、Windows 和 Linux 上通过操作系统级托管策略配置 Orca Desktop、orcad 和 Orca CLI。

Orca 默认优先在本地运行，用户可以选择是否登录。管理员可通过 MDM（Jamf Pro、Kandji、Microsoft Intune、Fleet、组策略或 Linux 的 `/etc`）部署只读的操作系统级托管配置，禁用遥测，或要求用户通过获准的组织登录。

未受管理的机器不受影响，继续使用 Orca 默认的本地优先模式。

企业如何管控插件来源，参见[集中管理的目录](43-添加自定义插件目录.md#centrally-managed-catalogs)。

<a id="policy-locations"></a>

## 策略位置

| 平台 | 位置 |
| ----------- | ---------------------------------------------------------------------------------------------- |
| **macOS** | `/Library/Managed Preferences/com.stablyai.orca.plist`（偏好设置域 `com.stablyai.orca`） |
| **Windows** | `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\StablyAI\Orca`                                           |
| **Linux** | `/etc/orca/managed-policy.json`（所有者为 `root:root`，权限模式为 `0644`，禁止符号链接） |

<a id="configuration-keys"></a>

## 配置键

| 键 | 类型 | 默认值 | 行为 |
| ------------------- | ------------------------------------ | ---------------------------------- | --------------------------------------------------------------------------------------------------------- |
| `requireSignIn` | 布尔值（或 DWORD `1`） | `true`（设置 `allowedOrgIds` 时） | 使用 Orca 桌面端、`orcad` 或 `orca` CLI 前，必须通过获准的组织登录。 |
| `allowedOrgIds` | `string[]` 或逗号分隔的字符串 | 可选 | 仅允许登录和切换到指定的组织 ID（`org_...`）。 |
| `ssoDomainHint` | 主机名字符串 | 可选 | 登录时作为 `domain_hint` 传入，以直接转到你的身份提供商。 |
| `offlineGraceHours` | 整数（`1` 至 `720`） | `72` | 已登录设备可以离线工作的小时数，超过后必须联网刷新。 |
| `disableTelemetry` | 布尔值（或 DWORD `1`） | `false` | 强制关闭桌面遥测，不受本地设置影响。可以单独使用或与 `requireSignIn` 配合。 |

键名匹配不区分大小写，`RequireSignIn` 和 `requireSignIn` 都有效。

<a id="security-model"></a>

## 安全模型

- **异常时锁定**。如果系统托管策略存在但格式错误、使用符号链接或不可读，Orca 会锁定并报告策略错误，避免回退到非托管模式。
- **固定服务端点**。在托管策略生效的打包版本中，系统会忽略 `ORCA_CLOUD_*` 环境变量的覆盖值。
- **全面限制访问**。设备不符合策略时，Orca 会阻止使用工作区 Shell、直接 PTY 进程间通信，以及 `orcad` 和 CLI 中与身份验证无关的远程过程调用。

<a id="deploying-with-orca-cloud"></a>

## 通过 Orca Cloud 部署

使用 Orca Cloud 的团队可在 **Orca Cloud Console → Settings → Enterprise → Device management (MDM)** 中下载预填的 macOS `.mobileconfig` 配置描述文件、Windows `Orca.admx` 和 `Orca.adml` 模板、`.reg` 文件以及 Linux `managed-policy.json` 配置文件，同时获取 Jamf、Kandji、Intune、组策略部署和验证的分步说明。

---

[上一篇 · 设置参考](71-设置参考.md)  ·  [下一篇 · 隐私与遥测](73-隐私与遥测.md)
