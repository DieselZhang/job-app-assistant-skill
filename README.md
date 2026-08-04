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

## 岗位读取说明（BOSS 直聘等反爬站点）

1. 优先使用已配置的浏览器 MCP（如 `graph-memory/browser-mcp` 或 playwright MCP）抓取岗位页
2. 若未配置浏览器 MCP，会提示你手动打开链接并粘贴岗位文字
3. 遇到登录墙 / IP 风控时：
   - 切换到浏览器可见模式，扫码登录一次后自动读取
   - 或直接粘贴岗位描述文字（走 `job-greeting-guided` 逻辑）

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
