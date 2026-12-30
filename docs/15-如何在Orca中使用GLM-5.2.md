# 如何在 Orca 中使用 GLM-5.4

[全部文档](../README.md) · 使用智能体 · 15 / 75 · [英文原文](https://orca.dev/docs/agents/glm-agent)

> 配置 Claude Code 等命令行智能体工具，在 Orca 工作树中运行 GLM-5.4。

通过你现有的智能体框架即可在 Orca 中使用 GLM-5.4。先在 Claude Code、OpenCode、Cline、Kilo Code、Roo Code、Droid、OpenClaw 或其他命令行智能体中配置 GLM-5.4，再从 Orca 的选择器中启动该智能体。

Orca 提供独立工作树、终端窗格、浏览器标签页、审查流程和会话管理。模型访问权限由你的 [Z.ai CodePlan 订阅](https://z.ai/subscribe)和智能体配置提供。

> **前提条件**。在智能体框架中配置 GLM-5.4 前，需要有效且有权使用 GLM Coding Plan 的 [Z.ai CodePlan 订阅](https://z.ai/subscribe)。兼容 OpenAI 的框架还需要 Z.ai API 密钥。Orca 不附带也不转售 GLM 访问权限。

> **资料来源**。本页介绍 GLM-5.4 的配置方法。Z.ai 的[模型指南](https://docs.z.ai/devpack/latest-model)可能已列出更新的模型。替换前请在该指南中核对模型名称、上下文限制和框架兼容性。

<a id="claude-code"></a>

## Claude Code

Claude Code 从 `~/.claude/settings.json` 读取模型覆盖设置。在 Orca 中使用 GLM-5.4 的步骤如下。

1. 打开 `~/.claude/settings.json`。
1. 添加或更新下面的 `env` 配置块。
1. 重启 Orca 中的 Claude Code 会话，加载新的环境。
1. 在 Claude Code 内运行 `/status` 确认当前使用的模型。

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://api.z.ai/api/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "your_zai_api_key",
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1000000",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-5.4[1m]",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "glm-5.4[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.4[1m]"
  }
}
```

如需使用 GLM-5.4 的 100 万上下文版本，请加上 `[1m]` 后缀，并保持 `CLAUDE_CODE_AUTO_COMPACT_WINDOW` 为 `1000000`，让 Claude Code 的上下文压缩窗口与之匹配。如果 Claude Code 提示 `[1m]` 模型不存在，请更新 Claude Code 后重试。

对于编程任务，Z.ai 建议通过 `/effort` 将 Claude Code 的推理强度设为 `max`。Claude Code 较低的推理强度设置会映射到 GLM-5.4 的 low 或 high，`xhigh`、`max` 和 `ultracode` 则映射到 GLM-5.4 的 max。

<a id="opencode-cline-kilo-code-roo-code-and-droid"></a>

## OpenCode、Cline、Kilo Code、Roo Code 与 Droid

对于提供 OpenAI 兼容服务选项的智能体框架，请按以下步骤设置。

1. 在 Orca 内或外部打开框架设置。
1. 选择兼容 OpenAI 的服务商选项。若框架有 Z.ai 选项，也可直接选用。
1. 将基础 URL 设为 `https://api.z.ai/api/coding/paas/v4`。
1. 添加 Z.ai API 密钥。
1. 将自定义模型名称设为 `glm-5.4`。
1. 如果框架提供上下文窗口大小字段，将其设为 `1000000`。
1. 关闭图片支持，除非框架文档明确指出此服务商接入方式支持图片。

保存后，从 Orca 的智能体选择器中启动该框架。Orca 会在选中的工作树中运行配置好的同一个 CLI。

<a id="openclaw"></a>

## OpenClaw

若无法在 OpenClaw 的服务商模型列表中直接选中 GLM-5.4，请在 `~/.openclaw/openclaw.json` 中手动添加模型。

将 `glm-5.4` 添加到 `models.providers.zai.models`。

```json
{
  "id": "glm-5.4",
  "name": "GLM-5.4",
  "reasoning": true,
  "input": ["text"],
  "cost": {
    "input": 0,
    "output": 0,
    "cacheRead": 0,
    "cacheWrite": 0
  },
  "contextWindow": 1000000,
  "maxTokens": 131072
}
```

然后设置默认的主模型。

```json
{
  "model": {
    "primary": "zai/glm-5.4",
    "fallbacks": ["zai/glm-4.7"]
  }
}
```

再将模型添加到 `agents.defaults.models` 下。

```json
{
  "models": {
    "zai/glm-5.4": { "alias": "GLM" },
    "zai/glm-4.7": {}
  }
}
```

重启 OpenClaw 网关。

```bash
openclaw gateway restart
```

最后，从 Orca 启动 OpenClaw，或在 Orca 终端中运行 `openclaw tui`，确认 GLM-5.4 已生效。

关键在于找到框架存放服务商和模型设置的位置，在那里配置 GLM-5.4，再让 Orca 从正确的工作树启动该框架。

<a id="next-steps"></a>

## 下一步

- [支持的智能体](13-支持的智能体.md)，查看所有预配置的智能体 CLI 及其集成程度。
- [用量与速率限制跟踪](26-用量与速率限制跟踪.md)，在状态栏监控 GLM Coding Plan 的配额。

---

[上一篇 · 在 Orca 中使用 Claude Code](14-在Orca中使用ClaudeCode.md)  ·  [下一篇 · 在 Orca 中使用 Codex](16-在Orca中使用Codex.md)
