# job-app-assistant-skill

Claude Code 岗位匹配助手：给一个**岗位链接 + 简历**，自动生成 **3 个版本**（复杂/中度/简单）可直接发送的打招呼话，并记住你的偏好。

## Quickstart

```bash
# 1. 安装
/plugin marketplace add DieselZhang/job-app-assistant-skill

# 2. 使用
# 读取这个岗位 https://www.zhipin.com/job_detail/xxx.html 结合 @简历.pdf 生成打招呼话
```

**浏览器依赖**（BOSS 直聘等反爬站点必需）：

```bash
npx playwright@latest install chromium
nohup npx -y @graphmemory/browser-mcp -p 7777 --profile-dir ~/.bmcp_profiles --stealth > /tmp/bmcp.log 2>&1 &
claude mcp add browser --transport http -- http://127.0.0.1:7777/mcp
```

> 添加 MCP 后需重启 Claude Code 生效。遇登录墙时用 `--no-headless` 可见模式扫码登录一次即可。

## 功能

| Skill | 适用场景 | 输入 |
|---|---|---|
| `job-greeting` | 自动抓取岗位 | 岗位 URL + 简历 |
| `job-greeting-guided` | 手动提供岗位文字 | 岗位描述 + 简历 |

- 生成 **复杂 / 中度 / 简单** 3 个版本打招呼话，选择后记住偏好，不再重复询问
- 内置 BOSS 直聘等反爬处理（stealth 浏览器 / 扫码登录 / 粘贴文字兜底）
- 规范：去 AI 化、一段连续文本无换行、突出项目经验/开发能力/大模型技术、只写真实经历

## 贡献

欢迎 [提 Issue](https://github.com/DieselZhang/job-app-assistant-skill/issues) 和 [PR](https://github.com/DieselZhang/job-app-assistant-skill/pulls)！路线图：岗位分析、简历定制、多岗位批量匹配等更多 slash command。

## License

MIT
