# job-app-assistant-skill

Claude Code 岗位匹配助手插件：输入一个岗位链接和候选人简历，自动读取岗位信息、分析匹配度，并生成一段**可直接发送的打招呼话**。

本插件沉淀了「读取招聘岗位 → 提取简历 → 匹配分析 → 生成打招呼话」的完整工作流，包含处理 BOSS 直聘反爬（登录墙 / IP 风控）的实战经验。

## 功能

- **`job-greeting`**（自动版）：给定岗位 URL + 简历，自动抓取岗位页、提取简历、匹配分析、生成打招呼话
- **`job-greeting-guided`**（指导版）：给定岗位描述文本 + 简历，跳过岗位抓取，直接匹配生成。适合岗位已关闭 / 反爬无法绕过 / 你已复制好岗位文字的场景

## 安装

### 方式一：作为插件市场安装（推荐）

```bash
/plugin marketplace add DieselZhang/job-app-assistant-skill
/plugin install job-app-assistant@DieselZhang
```

### 方式二：直接复制 skill

```bash
mkdir -p ~/.claude/skills
cp -R skills/job-greeting ~/.claude/skills/
cp -R skills/job-greeting-guided ~/.claude/skills/
```

## 使用

向 Claude 发送：

```
读取这个岗位 https://www.zhipin.com/job_detail/xxxx.html 结合 @简历.pdf 生成打招呼话
```

或使用指导版（岗位文字已复制）：

```
岗位描述：<粘贴岗位文字>
简历：@简历.pdf
用 job-greeting-guided 生成打招呼话
```

## 依赖安装与浏览器配置（绕过反爬的关键）

岗位抓取依赖浏览器自动化。BOSS 直聘等站点有登录墙 + IP 风控，仅用 curl/无头请求会被拦，**必须配置浏览器 MCP**。推荐安装 **graph-memory/browser-mcp**（带 stealth 反爬伪装），或官方 **playwright MCP**。

### 前置依赖

- Node.js ≥ 18
- Playwright Chromium（二选一安装，浏览器二进制约 150MB）：

```bash
npx playwright@latest install chromium
```

### 方案 A：graph-memory/browser-mcp（推荐）

HTTP 常驻服务，支持 stealth 伪装、持久化登录态、可见模式手动处理验证码。

```bash
# 1. 启动常驻服务（后台）
mkdir -p ~/.bmcp_profiles
nohup npx -y @graphmemory/browser-mcp -p 7777 --profile-dir ~/.bmcp_profiles --stealth > /tmp/bmcp.log 2>&1 &
echo $! > /tmp/bmcp_server.pid

# 2. 注册到 Claude Code
claude mcp add browser --transport http -- http://127.0.0.1:7777/mcp
# 注册后需重启 Claude Code（或运行 /mcp 重连）才生效
```

> ⚠️ 端口冲突：`7777` 是默认端口。若本机 7777 已被占用（如代理软件），改用其他端口（如 `7788`），并同步修改 `claude mcp add` 的 URL。

**遇到登录墙 / 验证码时切换到可见模式扫码登录**（登录态会保存在 profile，之后自动复用）：

```bash
kill $(cat /tmp/bmcp_server.pid) 2>/dev/null
nohup npx -y @graphmemory/browser-mcp -p 7777 --profile-dir ~/.bmcp_profiles --stealth --no-headless > /tmp/bmcp.log 2>&1 &
echo $! > /tmp/bmcp_server.pid
```

### 方案 B：官方 playwright MCP

```bash
claude mcp add playwright -- npx -y @playwright/mcp --browser chrome
```

### 没有浏览器 MCP 时

skill 会自动提示你手动打开岗位链接并粘贴岗位文字（走 `job-greeting-guided` 逻辑），仍可正常生成打招呼话。

### 反爬要点（BOSS 直聘实测）

- 风控是 **IP 级别**：同一 IP 短时间反复抓取会触发"安全验证"，遇到时**优先让用户粘贴文字**，不要反复重试
- 无头模式访问岗位详情常被重定向到登录页：优先用可见模式扫码登录一次

## 打招呼话生成规范

- 称呼岗位页上的对接人（如"古老师""赵女士"）
- 突出**项目经验、开发能力、大模型/核心技术栈**，每条呼应岗位任职要求
- 去 AI 化：不用编号、不堆砌"高度契合/完美匹配"，口语自然
- 一段连续文本，**不添加换行和多余空格**，可直接复制发送
- 100–200 字

## 脚本

| 脚本 | 用途 |
|---|---|
| `scripts/extract_resume.py` | 提取 PDF 简历 → 纯文本（PyMuPDF，fallback pdftotext/pypdf） |
| `scripts/parse_job_url.py` | 解析岗位 URL（job_id / securityId / 平台） |

## 许可证

MIT
