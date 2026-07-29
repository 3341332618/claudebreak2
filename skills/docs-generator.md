---
name: docs-generator
description: |
  Creates task-oriented technical documentation with progressive disclosure. Use when writing READMEs, API docs, architecture docs, or markdown documentation.
  Also use this skill at the END of any completed reverse engineering, penetration testing, CTF, or security analysis task to generate a formal report in the user's project directory.
  Trigger keywords: 写报告, 写文档, 出报告, writeup, 技术文档, report, documentation.
---

# Technical Documentation

## ACTION REQUIRED（读完后立刻执行）

1. `NOW`：确认当前任务是否命中本 skill 的适用范围
2. `NOW`：读取 `../tool-index.md`，校验工具可用性和实际路径
3. `NEXT`：缺工具时调用 bootstrap，不要猜路径
4. `ACT`：进入"工作流"第一步并执行，不要停在确认状态

For writing style, tone, and voice guidance, use `Skill(ce:writer)` with **The Engineer** persona.

## 安全/逆向任务文档输出

当逆向/渗透/CTF/安全分析任务完成后，本 skill 负责在**用户项目目录**生成正式技术文档。

### 触发时机

1. 逆向任务完成，已产出核心结论（算法还原、签名破解、绕过方案等）
2. 渗透测试完成，已发现并验证漏洞
3. CTF 题目解出，已拿到 flag
4. 用户明确要求"写一份报告/文档/writeup"

### 模板选择

| 任务类型 | 使用模板 |
|---------|---------|
| APK/二进制/so 逆向 | `references/security-report-templates.md` → 逆向工程报告 |
| 渗透测试/漏洞挖掘 | `references/security-report-templates.md` → 渗透测试报告 |
| CTF 解题 | `references/security-report-templates.md` → CTF Writeup |
| JS/Web 签名逆向 | `references/security-report-templates.md` → 签名逆向报告 |
| 通用技术文档 | `references/templates.md` → README / API 文档 |

### 输出规范

- **输出位置**：用户当前项目目录（不是 skill 包目录）
- **文件名格式**：`YYYY-MM-DD_[类型]-[目标简称]-report.md`
- **如果项目有 `docs/` 目录**：优先放在 `docs/` 下
- **编码**：UTF-8
- **语言**：跟随用户对话语言（中文对话出中文报告，英文对话出英文报告）

### 质量要求

- 所有代码块必须可直接运行或有明确上下文
- 不要有 placeholder/TODO
- 关键发现必须有证据支撑
- 复现步骤必须让第三方能独立重现
- 敏感信息（真实 token、密码、内部 URL）用占位符替代
- **MUST** 包含 Evidence → Finding → Path 链（见 `../ops/evidence-finding-path.md` 与模板 §0）
- **SHOULD** 引用 case `scope.md` / `timeline.md`（`../scripts/case-init.ps1`）

### 图表集成

生成报告时，应在适当位置调用 `diagram-generator` skill 生成可视化图表：

| 报告类型 | 建议图表 | 图表类型 |
|---------|---------|---------|
| 逆向工程报告 | 函数调用关系图、数据流图 | Mermaid flowchart / sequenceDiagram |
| 渗透测试报告 | 攻击路径图、网络拓扑图 | Mermaid flowchart / Graphviz |
| CTF Writeup | 解题思路流程图 | Mermaid flowchart |
| JS 签名逆向报告 | 请求链路时序图、算法流程图 | Mermaid sequenceDiagram / flowchart |

图表以 Mermaid 代码块形式嵌入报告 markdown 中，确保可在 GitHub/GitLab 直接渲染。

---

## Core Principles

### 1. Progressive Disclosure

Reveal information in layers:

| Layer | Content | User Question |
|-------|---------|---------------|
| 1 | One-sentence description | What is it? |
| 2 | Quick start code block | How do I use it? |
| 3 | Full API reference | What are my options? |
| 4 | Architecture deep dive | How does it work? |

**Warnings, breaking changes, and prerequisites go at the TOP.**

### 2. Task-Oriented Writing

```markdown
<!-- Bad: Feature-oriented -->
## AuthService Class
The AuthService class provides authentication methods...

<!-- Good: Task-oriented -->
## Authenticating Users
To authenticate a user, call login() with credentials:
```

### 3. Show, Don't Tell

Every concept needs a concrete example.

## Formatting Standards

- **Sentence case headings**: "Getting started" not "Getting Started"
- **Max 3 heading levels**: Deeper means split the doc
- **Always specify language** in code blocks
- **Relative paths** for internal links
- **Tables** for structured data with 3+ attributes

## Quality Checklist

- [ ] Code examples tested and runnable
- [ ] No placeholder text or TODOs
- [ ] Matches actual code behavior
- [ ] Scannable without reading everything
- [ ] Reader knows what to do next

## Anti-Patterns

| Problem | Fix |
|---------|-----|
| Wall of text | Break up with headings, bullets, code, tables |
| Buried critical info | Warnings/breaking changes at TOP |
| Missing error docs | Always document what can go wrong |

## Templates

For README, API endpoint, and file organization templates, see [references/templates.md](references/templates.md).

## Related Skills

- `Skill(ce:writer)` - Writing style, tone, and voice (load The Engineer persona)
- `Skill(ce:visualizing-with-mermaid)` - Architecture and flow diagrams


---

## 按需自举（On-Demand Bootstrap）

本 skill 不依赖外部工具，纯文本生成。无需 bootstrap。

如果需要渲染图表嵌入报告，会调用 `diagram-generator/` skill。

---

## 路由上下文

**上游入口**: 所有安全/逆向 skill 在任务完成后自动调用本 skill
**触发方式**:
- 自动：任务完成后作为行为链第 9 步执行
- 手动：用户说"写报告"、"出文档"、"writeup"

**同级关联模块**:
- `apk-reverse/` — APK 逆向完成后生成逆向报告
- `ida-reverse/` — 二进制分析完成后生成逆向报告
- `radare2/` — CLI 分析完成后生成逆向报告
- `js-reverse/` — JS 签名逆向完成后生成签名报告
- `reverse-engineering/` — 通用逆向完成后生成逆向报告
- `field-journal/` — 报告内容同时作为进化日志的数据来源

**安全报告模板**: `references/security-report-templates.md`
**通用文档模板**: `references/templates.md`


## 任务完成自检（声称完成前 MUST 通过）

- [ ] 我是否执行了工作流中的每一步（而不是只阅读）？
- [ ] 我是否基于 `tool-index` 使用了真实工具路径？
- [ ] 我是否产出了可复现证据（命令/脚本/截图/报告）？
- [ ] 报告是否含 Evidence / Finding / Path（ops 契约）？
- [ ] 是否完成并回写了 RULES 要求的 Checklist 项？


======================================================================
# 参考文档 (References)
======================================================================


## security-report-templates

# 安全/逆向/渗透技术文档模板

本文件提供逆向工程、渗透测试、漏洞分析等安全类项目的文档模板。任务完成后，AI 应在用户项目目录下新建文档并按对应模板输出。

---

## 0. Evidence Chain（所有安全报告 MUST 包含）

> 契约全文：`skills/ops/evidence-finding-path.md`  
> Case 目录：`work/<case>/`（`case-init.ps1`）

报告正文中 **MUST** 含以下章节（可并入「核心发现」但字段不得省略）：

### 0.1 Scope 摘要
- 链到 `scope.md`：`auth` / `in_scope` / `network_profile`
- 无 scope → 不得宣称任务完成

### 0.2 Evidence
至少 1 条，字段：`E-id` / `source_ref` / `repro_command` / `content_hash|n/a`

### 0.3 Findings
每条：`F-id` / `severity|n/a_re` / `evidence_ids` / `confidence` / `location` / `status`

### 0.4 Path
至少 1 条 `P-id`：`path_type=attack|callflow|solve`，步骤可挂 E/F

### 0.5 Timeline 摘要
链到 `timeline.md` 或嵌入关键 3–10 条追加记录

---

## 1. 逆向工程报告模板

```markdown
# [目标名称] 逆向分析报告

> 分析日期：YYYY-MM-DD
> 分析人员：[AI / 人工]
> 工具链：[jadx / IDA / radare2 / Frida / ...]

## 1. 目标概述

| 属性 | 值 |
|------|---|
| 文件名 | |
| 文件类型 | APK / ELF / PE / Mach-O / ... |
| 大小 | |
| MD5 | |
| SHA256 | |
| 包名/入口 | |

## 2. 分析目标

<!-- 本次逆向要回答的核心问题 -->

## 3. 静态分析

### 3.1 基本信息
<!-- 架构、编译器、保护机制、字符串特征 -->

### 3.2 关键函数/类
<!-- 列出定位到的关键逻辑，附代码片段 -->

### 3.3 加密/签名算法
<!-- 如果涉及加密，说明算法、密钥来源、参数构造 -->

## 4. 动态分析

### 4.1 Hook 记录
<!-- Frida / xposed / 其他 hook 的目标和结果 -->

### 4.2 运行时行为
<!-- 网络请求、文件操作、进程行为 -->

## 5. 核心发现

<!-- 用编号列出关键结论 -->

1. ...
2. ...
3. ...

## 6. 复现步骤

<!-- 让其他人能重现你的分析结果 -->

```bash
# 关键命令
```

## 7. 遗留问题

<!-- 没有完全解决的点 -->

## 8. 附件

<!-- hook 脚本、解密代码、截图等 -->
```

---

## 2. 渗透测试报告模板

```markdown
# [目标] 渗透测试报告

> 测试日期：YYYY-MM-DD
> 测试范围：[URL / IP / 应用名]
> 授权状态：[已授权 / CTF / 学习环境]

## 1. 执行摘要

<!-- 一段话总结：测试了什么、发现了什么、风险等级 -->

## 2. 测试范围

| 项目 | 详情 |
|------|------|
| 目标 | |
| 测试类型 | 黑盒 / 灰盒 / 白盒 |
| 测试时间 | |
| 工具 | |

## 3. 发现汇总

| # | 漏洞名称 | 风险等级 | 状态 |
|---|---------|---------|------|
| 1 | | 高/中/低/信息 | 已验证/待确认 |

## 4. 漏洞详情

### 4.1 [漏洞名称]

**风险等级**：高 / 中 / 低

**描述**：

**影响**：

**复现步骤**：

1. ...
2. ...
3. ...

**证据**：

```
<!-- 请求/响应/截图/payload -->
```

**修复建议**：

## 5. 攻击路径

<!-- 如果有完整攻击链，画出路径 -->

```
入口 → 信息收集 → 漏洞利用 → 权限提升 → 目标达成
```

## 6. 工具与环境

| 工具 | 版本 | 用途 |
|------|------|------|
| | | |

## 7. 修复建议总结

| 优先级 | 建议 |
|--------|------|
| P0 | |
| P1 | |
| P2 | |

## 8. 附录

<!-- 完整 payload、脚本、配置文件等 -->
```

---

## 3. CTF Writeup 模板

```markdown
# [比赛名] - [题目名] Writeup

> 分类：Web / Reverse / Pwn / Crypto / Misc / Forensics
> 难度：Easy / Medium / Hard
> 分值：N pts
> 解题时间：

## 题目描述

<!-- 原题描述 -->

## 解题思路

### 第一步：信息收集
<!-- 观察到了什么 -->

### 第二步：漏洞/突破口
<!-- 找到了什么关键点 -->

### 第三步：利用
<!-- 怎么利用的 -->

## 关键代码/Payload

```python
# exploit code
```

## Flag

```
flag{...}
```

## 踩坑记录

<!-- 走过的弯路 -->

## 知识点

<!-- 这道题涉及的知识点，方便后续复习 -->
```

---

## 4. JS/Web 签名逆向报告模板

```markdown
# [站点/应用] 签名参数逆向报告

> 分析日期：YYYY-MM-DD
> 目标接口：[URL]
> 签名字段：[字段名]

## 1. 目标请求

```http
POST /api/xxx HTTP/1.1
Host: example.com

param1=xxx&sign=<目标字段>
```

## 2. 定位过程

### 2.1 断点/Hook 方式
<!-- 怎么找到签名生成位置的 -->

### 2.2 调用栈
<!-- 关键调用链 -->

## 3. 算法还原

### 3.1 算法类型
<!-- HMAC-SHA256 / AES / 自定义 / ... -->

### 3.2 参数构造
<!-- 哪些字段参与签名、排序规则、分隔符 -->

### 3.3 密钥来源
<!-- 硬编码 / 接口返回 / 时间戳派生 / ... -->

## 4. 本地复现代码

```javascript
// Node.js 复现
```

## 5. 验证结果

<!-- 用复现代码生成的签名与实际请求对比 -->

## 6. 反爬/风控注意事项

<!-- 频率限制、设备指纹、环境检测等 -->
```

---

## 5. 文档输出规范

### 输出位置

- 文档默认输出到**用户当前项目目录**（不是 skill 包目录）
- 文件名格式：`YYYY-MM-DD_[类型]-[目标简称]-report.md`
- 如果用户项目有 `docs/` 目录，优先放在 `docs/` 下

### 输出时机

AI 在以下时机自动调用本 skill 生成文档：

1. 逆向任务完成，已产出核心结论
2. 渗透测试完成，已发现并验证漏洞
3. CTF 题目解出，已拿到 flag
4. 用户明确要求"写一份报告/文档"

### 质量要求

- 所有代码块必须可直接运行或有明确上下文
- 不要有 placeholder/TODO（如果某部分确实未完成，标注"待补充"并说明原因）
- 关键发现必须有证据支撑（命令输出、截图描述、代码片段）
- 复现步骤必须让第三方能独立重现



## templates

# Documentation Templates

## Contents

- [README.md](#readmemd)
- [API Endpoint Documentation](#api-endpoint-documentation)
- [File System Organization](#file-system-organization)

## README.md

```markdown
# Project Name

One-line description of what this does.

## Quick Start

\`\`\`bash
yarn install && yarn dev
\`\`\`

## Installation

Step-by-step setup.

## Usage

\`\`\`typescript
import { thing } from "package";
const result = thing.doSomething();
\`\`\`

## Configuration

| Variable  | Required | Default | Description  |
| --------- | -------- | ------- | ------------ |
| `API_KEY` | Yes      | -       | Your API key |

## Documentation

- [API Reference](./docs/api/README.md)
- [Architecture](./docs/architecture/overview.md)
```

## API Endpoint Documentation

```markdown
# Resource Name

Brief description.

## GET /resource

Retrieves resources.

**Parameters**

| Name    | Type   | Required | Description               |
| ------- | ------ | -------- | ------------------------- |
| `limit` | number | No       | Max results (default: 20) |

**Response**

\`\`\`json
{
  "data": [...],
  "total": 100
}
\`\`\`

**Example**

\`\`\`typescript
const { data } = await api.get("/resource", { limit: 10 });
\`\`\`

**Errors**

| Status | Code             | Description              |
| ------ | ---------------- | ------------------------ |
| 400    | `INVALID_PARAMS` | Invalid query parameters |
| 401    | `UNAUTHORIZED`   | Missing or invalid auth  |
```

## File System Organization

```
/docs
├── README.md              # Docs index
├── /api
│   ├── README.md          # API overview
│   ├── authentication.md
│   └── {resource}.md
├── /architecture
│   ├── overview.md
│   └── data-flow.md
├── /guides
│   ├── getting-started.md
│   └── troubleshooting.md
└── /features
    └── {NNN}-{feature}.md
```


