# job-app-assistant-skill

**Agent 求职助手**（兼容 Claude Code / Codex / Gemini CLI 等，SKILL.md 格式通用），五个能力：
- **打招呼话**：岗位链接 + 简历 → 生成 **3 个版本**（复杂/中度/简单）可直接发送的打招呼话，并记住你的偏好
- **简历定制**：完整版简历 + 目标岗位 JD → 输出针对该岗位的定制简历（单岗位 / 普遍 / 关键字检索模式），含 **JD 覆盖率核对**质检
- **岗位搜索**：搜索关键词岗位（如 FDE），抽取岗位列表并总结通用岗位要求
- **HTML 简历**：简历 → 生成美观可打印的 **HTML 定制简历**（A4 排版、模块不跨页、浏览器直接打印 PDF）
- **面试准备**：岗位 JD + 简历 → 生成 **STAR 故事库 / 技术深度题 / 行为面试题 / 自我介绍 / 反向提问** 完整面试准备材料

## Quickstart

**Claude Code 安装**：

```bash
/plugin marketplace add DieselZhang/job-app-assistant-skill
# 使用：读取这个岗位 https://www.zhipin.com/job_detail/xxx.html 结合 @简历.pdf 生成打招呼话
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

**浏览器依赖**（BOSS 直聘等反爬站点必需，MCP 标准、跨平台通用）：

```bash
npx playwright@latest install chromium
nohup npx -y @graphmemory/browser-mcp -p 7777 --profile-dir ~/.bmcp_profiles --stealth > /tmp/bmcp.log 2>&1 &
# Claude Code:
claude mcp add browser --transport http -- http://127.0.0.1:7777/mcp
# Codex: 在 ~/.codex/config.toml 注册同一 browser MCP server 即可
```

> 添加 MCP 后需重启对应 agent 生效。遇登录墙时用 `--no-headless` 可见模式扫码登录一次即可。

## ⚠️ 账号风险提示

自动访问招聘平台（如 BOSS 直聘）**可能导致账号被限制或封禁**：平台设有验证码、IP 级风控、限流机制。使用涉及抓取的 skill（`job-greeting` / `job-search` / `resume-tune`）时：

- **优先让用户手动浏览或粘贴文本**，而非自动抓取
- 确需自动抓取时：保持**低频、模拟人类节奏**，遇验证码**立即停止**
- **请勿对核心投递账号做批量自动访问**；账号异常风险由使用者自行承担

完整规范见 `skills/job-greeting/references/anti-scraping.md` 的【账号风险警示】。

## 反爬兜底：截图 + 文字识别（OCR）

BOSS 直聘的反爬设计非常强（登录墙、IP 级风控、滑块/点选验证码）。如果通过 skill 或 MCP 服务**持续**无法获取岗位 JD（多次触发验证、被重定向、页面空白等），不要反复重试——改用更稳妥的方式：

1. **截图**：让用户手动打开岗位页面（用自己已登录的浏览器），或对岗位页直接截图
2. **文字识别（OCR）**：对截图做 OCR 抽取岗位 JD 文字（Claude 可直接读图，或配合 OCR 工具）
3. 将抽取出的岗位 JD 文字交给 `job-greeting` / `resume-tune`（它们接受文本输入，不依赖浏览器抓取）

> 原则：**抓不到就换途径，不要硬磕反爬**。截图 + OCR 完全绕开 DOM 抓取，是稳定的兜底方式。

## 功能

| Skill | 适用场景 | 输入 |
|---|---|---|
| `job-greeting` | 生成打招呼话（URL 自动抓取 / 文本粘贴） | 岗位链接或文本 + 简历 |
| `resume-tune` | 按岗位定制简历 | 完整版简历 + 目标 JD / 关键词 |
| `job-search` | 搜索岗位并总结通用要求 | 关键词 + 城市/薪资（可选） |
| `html-print-optimizer` | 生成可打印的 HTML 定制简历 | 简历 + 目标岗位（可选） |
| `interview-prep` | 生成面试准备材料 | 岗位 JD + 简历 |

- 打招呼话生成 **复杂 / 中度 / 简单** 3 个版本，选择后记住偏好，不再重复询问
- `resume-tune` 支持三种定制模式：**单岗位** / **普遍**（5-10 个相似 JD）/ **关键字检索**（关键词自动搜索岗位）；定制后可一键生成 **HTML 打印版**（调用 html-print-optimizer）
- `html-print-optimizer` 生成 **A4 打印版 HTML 简历**：分页不跨模块、浏览器直接打印成 PDF，可按岗位定制
- 内置招聘平台合规访问与兜底（仅用户授权浏览、低频操作、手动粘贴 / 截图+OCR 兜底，见 `anti-scraping.md` 合规声明）
- 规范：去 AI 化、一段连续文本无换行、突出项目经验/开发能力/大模型技术、只写真实经历

### 使用示例

```bash
# 打招呼话
读取这个岗位 https://www.zhipin.com/job_detail/xxx.html 结合 @简历.pdf 生成打招呼话

# 简历定制（单岗位）
用 @master-resume.md 针对这个岗位 JD 定制简历：<粘贴 JD 或链接>

# 简历定制（普遍模式）
用 @master-resume.md 针对这些相似岗位生成通用简历：<粘贴 5-10 个 JD>

# 简历定制（关键字检索模式）
用 @master-resume.md 按 "FDE" 关键字定制简历

# 简历定制 + HTML 打印版（可打印 PDF）
用 @master-resume.md 针对这个岗位 JD 定制简历并生成 HTML 打印版：<粘贴 JD 或链接>

# 搜索岗位并总结通用要求
搜索 FDE 相关岗位并总结通用要求

# HTML 定制简历（可打印）
把 @简历.pdf 生成一个更美观可打印的 HTML 版本
用 @master-resume.md 按 "AI 解决方案工程师" 岗位定制一份打印版 HTML 简历

# 面试准备
用 @master-resume.md 针对这个岗位 JD 生成面试准备材料：<粘贴 JD 或链接>
```

完整版简历示例见 [`examples/master-resume.md`](examples/master-resume.md)。

## 贡献

欢迎 [提 Issue](https://github.com/DieselZhang/job-app-assistant-skill/issues) 和 [PR](https://github.com/DieselZhang/job-app-assistant-skill/pulls)！路线图：岗位分析、简历定制、多岗位批量匹配等更多 slash command。

## License

MIT
