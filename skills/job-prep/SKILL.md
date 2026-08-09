---
name: job-prep
description: >-
  求职准备主编排入口：给定目标岗位 JD（文本优先，链接为附加路径）+ 完整版简历，
  一次调用依次产出针对该岗位的定制简历、可打印的 HTML 打印版、完整面试准备材料。
  内部编排 resume-tune（定制简历）、html-print-optimizer（打印版）、interview-prep
  （面试准备）三个核心 skill。当用户拿着一份岗位 JD 想"针对这个岗位定制简历并
  准备面试"时使用，是核心闭环的唯一入口。

  典型触发：帮我针对这个岗位 JD 定制简历并准备面试 / 用 @master-resume.md 针对
  <JD 文本或链接> 做求职准备 / job-prep。
---

# 求职准备主编排（job-prep）

输入：**目标岗位 JD** + **完整版简历**，产出：**定制简历 + 可打印 HTML 打印版 + 面试准备材料**。

> 这是项目的**核心入口**：把「岗位 JD → 定制简历 → 面试准备」串成一次调用。
> 具体生成逻辑复用三个核心 skill，本 skill 只做编排与统一 JD 获取。

## 与求职流程其他 skill 的关系

```
岗位 JD（文本为主）──→ job-prep（主编排入口）
                        ├─→ resume-tune 定制简历
                        ├─→ html-print-optimizer 可打印 HTML 打印版
                        └─→ interview-prep 面试准备材料
```

## 工作流

### 步骤 1：解析输入

- **目标 JD**：
  - **文本（推荐，零风险）**：用户粘贴的岗位描述
  - **链接（附加路径，涉及抓取）**：URL，需走步骤 2 的强制确认门
- **完整版简历路径**：`master-resume.md` 或 PDF（`.pdf` 用 `../job-greeting/scripts/extract_resume.py` 提取）
- 可选：输出偏好（是否生成打印版 / 详略，见偏好记忆）

### 步骤 2：获取 JD（收敛一次，全程只确认一次）

- **文本**：直接使用
- **链接（附加路径）**：⚠️ **先过强制确认门**（见 `../job-greeting/references/anti-scraping.md` 的【强制确认门】）：默认推荐用户粘贴文本；仅当用户明确选择"仍要自动抓取"才执行浏览器抓取，抓取规范与兜底（登录墙 / OCR）同共享文件
- **JD 只获取一次**：后续 resume-tune / interview-prep 复用本步骤得到的 JD，**不重复确认、不重复抓取**

> ⚠️ **账号风险**：链接自动抓取可能触发平台风控，导致账号受限 / 封禁。**核心路径默认走文本粘贴**，抓取仅为附加能力。

### 步骤 3：定制简历

- 编排调用 **`resume-tune`**（`../resume-tune/SKILL.md`）：输入 = 步骤 2 的 JD + 完整版简历
- 产出：`resume-{岗位方向}.md` 定制简历 + **JD 覆盖率核对结论**

### 步骤 4（可选 / 按偏好）：HTML 打印版

- 询问用户是否需要（或按偏好记忆默认）：
  - 需要 → 编排调用 **`html-print-optimizer`**（`../html-print-optimizer/SKILL.md`），输入 = 步骤 3 的定制简历 + 岗位方向
  - 产出：`简历_{岗位方向}_print.html` A4 可打印版

### 步骤 5：面试准备

- 编排调用 **`interview-prep`**（`../interview-prep/SKILL.md`）：输入 = 步骤 2 的 JD + 步骤 3 的定制简历
- 产出：`interview-prep-{岗位方向}.md` 完整面试准备材料（STAR 故事库 / 技术深度题 / 行为面试题 / 自我介绍 / 反向提问）

### 步骤 6：汇总交付

- 列出本次产出的文件清单：
  1. `resume-{岗位方向}.md`（定制简历 + 覆盖率结论）
  2. `简历_{岗位方向}_print.html`（如有打印版）
  3. `interview-prep-{岗位方向}.md`（面试准备 + 覆盖度说明）
- 转达 resume-tune 的 **JD 覆盖率结论** 与 interview-prep 的 **覆盖度说明**（哪些岗位能力有 STAR 故事支撑、哪些缺口需重点准备）

## 偏好记忆

- 记住用户偏好，持久化到 agent 偏好记忆（Claude Code 存记忆；Codex 等写入 `.agents/prefs/job-prep-prefs`）：
  - **是否默认生成 HTML 打印版**
  - **详略**：精简 / 完整
- 之后按偏好输出，**不再每次询问**；用户明确调整时更新

## 示例

- 调用：`用 @master-resume.md 针对这个岗位做求职准备：<粘贴 JD 文本 或 链接>`
- 预期输出：定制简历 + 打印版（可选）+ 面试准备材料 三份产出 + 文件清单

## 参考

- 简历定制：`../resume-tune/SKILL.md`
- HTML 打印版：`../html-print-optimizer/SKILL.md`
- 面试准备：`../interview-prep/SKILL.md`
- 附加抓取规范：`../job-greeting/references/anti-scraping.md`
- 简历文本提取：`../job-greeting/scripts/extract_resume.py`
- 完整版简历示例：`examples/master-resume.md`
