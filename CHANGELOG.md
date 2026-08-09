# Changelog

本项目的版本变更记录。

## v0.5.0 (2026-08-09)

- **Mission 重构**：确立「岗位 JD → 定制简历 → 面试准备」核心闭环，新增 `job-prep` 主编排入口（一次调用产出定制简历 + HTML 打印版 + 面试准备材料）
- 核心闭环（job-prep / resume-tune / interview-prep / html-print-optimizer）默认走 JD **文本粘贴**，零账号风险、不依赖浏览器
- 爬取类功能（`job-greeting` URL 自动抓取、`job-search` 岗位搜索）**降级为附加功能**，description 与文档前置标注账号风险，保留抓取前强制确认门
- `anti-scraping.md` 重新定位为「附加爬取功能共享规范」，明确核心闭环不受其影响
- README 重写：功能表分区（核心 / 附加）、Quickstart 去浏览器依赖、账号风险提示前置

## v0.4.0 (2026-08-04)

- 新增 `interview-prep` 面试准备 skill（STAR 故事库 / 技术深度题 / 行为面试题 / 自我介绍 / 反向提问）
- 新增 `html-print-optimizer` HTML 简历生成 skill
- resume-tune 增加 JD 覆盖率核对质检与定制偏好记忆
- 支持 Codex 等跨平台使用（README + 记忆机制通用化）
- 合并 job-greeting 与 job-greeting-guided 为单一 skill（URL 自动抓取 + 文本粘贴）
- 涉及反爬的 skill 增加账号风险警示与抓取前强制确认门
- 抽取共享规则 greeting-rules.md / anti-scraping.md

## v0.3.0 (2026-08-04)

- 新增 `job-search` 岗位搜索 skill
- resume-tune 增加关键字检索模式
- 反爬兜底方案（截图 + OCR）

## v0.2.0 (2026-08-04)

- 新增 `resume-tune` 简历定制 skill（单岗位 / 普遍模式）
- 打招呼话生成 3 版本 + 风格偏好记忆

## v0.1.0 (2026-08-04)

- 初始版本：`job-greeting` 打招呼话生成
