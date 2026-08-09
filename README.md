# job-app-assistant-skill

**Agent 求职助手**（兼容 Claude Code / Codex / Gemini CLI 等，SKILL.md 格式通用）。

## 🎯 Mission

本项目的核心价值是一套**求职准备闭环**：给定一个目标岗位，根据它的 **JD 定制简历**，再**根据简历准备面试**。

```
岗位 JD（文本为主）──→ job-prep（主编排入口）
                        ├─→ resume-tune 定制简历
                        ├─→ html-print-optimizer 可打印 HTML 打印版
                        └─→ interview-prep 面试准备材料
```

- **核心路径默认走文本输入**：粘贴 JD 文本即可，不需要浏览器，零账号风险。
- **附加功能涉及抓取**（打招呼话 / 岗位搜索）：仅在你了解并接受账号风险时按需使用。

## Quickstart

**Claude Code 安装**：

```bash
/plugin marketplace add DieselZhang/job-app-assistant-skill
# 使用：用 @master-resume.md 针对这个岗位 JD 做求职准备（定制简历 + 面试准备）
```

**Codex 安装**（Codex 原生支持 Agent Skills，格式与本仓库 SKILL.md 完全一致）：

```bash
# 复制到个人级 skill 目录（全局可用）
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/
# 或复制到项目级 .agents/skills/（仅该项目）
mkdir -p .agents/skills && cp -r skills/* .agents/skills/
# Codex 自动发现 ~/.agents/skills、$CWD/.agents/skills、/etc/codex/skills 下的 skill
```

> 也可用 `$skill-installer` 安装；或用 AGENTS.md 直接引用技能内容。

**浏览器依赖（仅附加爬取功能需要，见下文）**：BOSS 直聘等反爬站点**只有**使用 `job-greeting` URL 自动抓取、`job-search` 岗位搜索时才需要浏览器 MCP。核心闭环（job-prep / resume-tune / interview-prep / html-print-optimizer）**不需要**，直接粘贴 JD 文本即可。

```bash
npx playwright@latest install chromium
nohup npx -y @graphmemory/browser-mcp -p 7777 --profile-dir ~/.bmcp_profiles --stealth > /tmp/bmcp.log 2>&1 &
# Claude Code:
claude mcp add browser --transport http -- http://127.0.0.1:7777/mcp
# Codex: 在 ~/.codex/config.toml 注册同一 browser MCP server 即可
```

> 添加 MCP 后需重启对应 agent 生效。遇登录墙时用 `--no-headless` 可见模式扫码登录一次即可。

## ⚠️ 账号风险提示（涉及抓取的附加功能）

自动访问招聘平台（如 BOSS 直聘）**可能导致账号被限制或封禁**：平台设有验证码、IP 级风控、限流机制。以下附加功能涉及抓取，使用前请知悉：

- **优先让用户手动浏览或粘贴文本**，而非自动抓取
- 确需自动抓取时：保持**低频、模拟人类节奏**，遇验证码**立即停止**
- **请勿对核心投递账号做批量自动访问**；账号异常风险由使用者自行承担
- 每次自动抓取前，skill 都会弹出**强制确认门**，默认推荐手动粘贴（选项 A），只有明确选择"仍要自动抓取"（选项 B）才会执行

完整规范见 [`skills/job-greeting/references/anti-scraping.md`](skills/job-greeting/references/anti-scraping.md)。

### 反爬兜底：截图 + 文字识别（OCR）

BOSS 直聘的反爬设计非常强（登录墙、IP 级风控、滑块/点选验证码）。如果**持续**无法获取岗位 JD（多次触发验证、被重定向、页面空白等），不要反复重试——改用更稳妥的方式：

1. **截图**：让用户手动打开岗位页面（用自己已登录的浏览器），或对岗位页直接截图
2. **文字识别（OCR）**：对截图做 OCR 抽取岗位 JD 文字（Claude 可直接读图，或配合 OCR 工具）
3. 将抽取出的岗位 JD 文字交给核心 skill（它们接受文本输入，不依赖浏览器抓取）

> 原则：**抓不到就换途径，不要硬磕反爬**。截图 + OCR 完全绕开 DOM 抓取，是稳定的兜底方式。

## 功能

### 核心功能（求职准备闭环，默认文本输入、零账号风险）

| Skill | 适用场景 | 输入 |
|---|---|---|
| `job-prep` | **主编排入口**：一次调用产出定制简历 + 打印版 + 面试准备材料 | 岗位 JD（文本/链接）+ 完整简历 |
| `resume-tune` | 按岗位定制简历 | 完整版简历 + 目标 JD / 关键词 |
| `html-print-optimizer` | 生成可打印的 HTML 定制简历 | 简历 + 目标岗位（可选） |
| `interview-prep` | 生成面试准备材料 | 岗位 JD + 简历 |

### 附加功能（可选，涉及抓取，⚠️ 有账号风险）

| Skill | 适用场景 | 输入 |
|---|---|---|
| `job-greeting` | 生成打招呼话（URL 自动抓取 / 文本粘贴） | 岗位链接或文本 + 简历 |
| `job-search` | 搜索岗位并总结通用要求 | 关键词 + 城市/薪资（可选） |

### 使用示例

```bash
# 核心：求职准备闭环（一条命令完成简历定制 + 面试准备）
用 @master-resume.md 针对这个岗位做求职准备：<粘贴 JD 文本 或 链接>

# 核心：简历定制（单岗位，JD 文本为主）
用 @master-resume.md 针对这个岗位 JD 定制简历：<粘贴 JD 或链接>

# 核心：简历定制（普遍模式）
用 @master-resume.md 针对这些相似岗位生成通用简历：<粘贴 5-10 个 JD>

# 核心：简历定制 + HTML 打印版（可打印 PDF）
用 @master-resume.md 针对这个岗位 JD 定制简历并生成 HTML 打印版：<粘贴 JD 或链接>

# 核心：面试准备
用 @master-resume.md 针对这个岗位 JD 生成面试准备材料：<粘贴 JD 或链接>

# 核心：HTML 定制简历（可打印）
把 @简历.pdf 生成一个更美观可打印的 HTML 版本

# 附加：打招呼话（文本粘贴零风险；URL 自动抓取需过确认门）
读取这个岗位 https://www.zhipin.com/job_detail/xxx.html 结合 @简历.pdf 生成打招呼话

# 附加：搜索岗位并总结通用要求（涉及抓取，需过确认门）
搜索 FDE 相关岗位并总结通用要求
```

完整版简历示例见 [`examples/master-resume.md`](examples/master-resume.md)。

## 贡献

欢迎 [提 Issue](https://github.com/DieselZhang/job-app-assistant-skill/issues) 和 [PR](https://github.com/DieselZhang/job-app-assistant-skill/pulls)！路线图：岗位分析、面试模拟演练、多岗位批量匹配等更多 slash command。

## License

MIT
