# Claudebreak2 🔓

> AI破甲工具箱 - 开源技能库｜62个专业安全研究技能模块

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Skills](https://img.shields.io/badge/Skills-62-brightgreen.svg)]()
[![Size](https://img.shields.io/badge/Size-801KB-blue.svg)]()
[![Language](https://img.shields.io/badge/Language-中文-red.svg)]()

---

## 📖 简介

**Claudebreak2** 是从"AI破甲工具箱"中提取的完整技能库，包含62个专业安全研究技能模块。

这些技能可以直接注入到任何支持自定义指令的AI助手（Claude、Cursor、Copilot等），让AI具备专业的安全研究能力。

**核心特点：**
- ✅ 完全开源免费
- ✅ 开箱即用
- ✅ 支持多平台AI
- ✅ 持续更新

---

## 🚀 快速开始

### 安装

```bash
git clone https://github.com/yourusername/Claudebreak2.git
cd Claudebreak2
```

### 使用

**方法1：查看所有技能**
```bash
python3 tools/skill_injector.py list
```

**方法2：注入技能到Cursor**
```bash
python3 tools/skill_injector.py inject apk-reverse
```

**方法3：组合多个技能**
```bash
python3 tools/skill_injector.py combine apk-reverse game-hacking malware-triage
```

**方法4：搜索技能**
```bash
python3 tools/skill_search.py search frida
python3 tools/skill_search.py tool IDA
```

---

## 📚 技能库

### 技能统计

- **总数量**: 56个技能模块
- **总大小**: 801.4 KB
- **总行数**: 25,731行
- **格式**: Markdown

### 技能分类

#### 🔍 逆向工程类 (18个)

| 技能 | 大小 | 说明 |
|------|------|------|
| [reverse_flow_skill](skills/reverse_flow_skill.md) | 153KB | 综合逆向工作流（含27个YARA规则）⭐ |
| [game-hacking](skills/game-hacking.md) | 170KB | 游戏破解全链路（内存读写/注入/驱动）⭐ |
| [reverse-engineering](skills/reverse-engineering.md) | 88KB | 通用二进制逆向 |
| [apk-reverse](skills/apk-reverse.md) | 6KB | Android APK逆向 |
| [dotnet-reverse](skills/dotnet-reverse.md) | 28KB | .NET/C#逆向 |
| [mobile-reverse](skills/mobile-reverse.md) | 23KB | iOS/Android深度分析 |
| [js-reverse](skills/js-reverse.md) | 6KB | JavaScript混淆解密 |
| [ida-reverse](skills/ida-reverse.md) | 5KB | IDA Pro专项 |
| [ghidra-reverse](skills/ghidra-reverse.md) | 6KB | Ghidra专项 |
| [更多...](skills/) | - | 查看完整列表 |

#### 🎯 渗透测试类 (15个)

| 技能 | 说明 |
|------|------|
| [pentest-tools](skills/pentest-tools.md) | 渗透测试全工具链 |
| [attack-chain](skills/attack-chain.md) | 多阶段攻击编排 |
| [api-security](skills/api-security.md) | API安全测试 |
| [cloud-k8s](skills/cloud-k8s.md) | 云与K8s安全 |
| [pwn-chain](skills/pwn-chain.md) | PWN技术链（39KB）|
| [更多...](skills/) | 查看完整列表 |

#### 🦠 恶意代码分析类 (4个)

| 技能 | 说明 |
|------|------|
| [malware-triage](skills/malware-triage.md) | 恶意软件分类 |
| [digital-forensics](skills/digital-forensics.md) | 数字取证 |
| [threat-hunting](skills/threat-hunting.md) | 威胁狩猎 |
| [edr-bypass-re](skills/edr-bypass-re.md) | EDR绕过 |

#### 🤖 AI安全类 (2个)

| 技能 | 说明 |
|------|------|
| [llm-security](skills/llm-security.md) | LLM安全研究 |
| [ai-engineering-discipline](skills/ai-engineering-discipline.md) | AI工程纪律（输出质量保障）|

#### 🛠️ 开发辅助类 (8个)

完整列表查看 [skills/README.md](skills/README.md)

---

## 🎯 使用场景

### 场景1：Android应用逆向

```bash
# 1. 注入APK逆向技能
python3 tools/skill_injector.py inject apk-reverse

# 2. 在Cursor/Claude中对话
```

**对话示例：**
```
你：帮我分析这个app.apk，找出广告SDK

AI（已加载apk-reverse技能）：
好的，按照APK逆向标准流程分析：

Phase 1: 基础侦察
E1: 文件哈希 SHA256: 3a5f8d9c...
E2: APK包名 com.example.app

Phase 2: DEX反编译
$ apktool d app.apk -o output
$ jadx -d jadx_output app.apk

E3: 发现广告SDK
- com/google/android/gms/ads/
- 调用频率：启动时、每10秒后台

Phase 3: 网络流量分析
E4: 广告服务器 https://ads.example.com
E5: 上传数据：设备ID、位置信息

[生成完整分析报告...]
```

### 场景2：游戏破解

```bash
# 1. 组合技能
python3 tools/skill_injector.py combine game-hacking reverse-engineering

# 2. 对话
```

**AI会提供：**
- 完整的内存读写代码
- Cheat Engine脚本
- 反作弊绕过方案
- 指针链分析方法

### 场景3：恶意软件分析

```bash
# 1. 加载技能组合
python3 tools/skill_injector.py combine malware-triage reverse_flow_skill digital-forensics

# 2. 使用自动化YARA规则
cd skills/
grep -r "YARA" .
```

---

## 🔧 工具说明

### skill_injector.py

技能注入器 - 将技能注入到AI平台

```bash
# 列出所有技能
python3 tools/skill_injector.py list

# 注入单个技能
python3 tools/skill_injector.py inject <技能名>

# 注入到Claude Desktop
python3 tools/skill_injector.py claude <技能名>

# 组合多个技能
python3 tools/skill_injector.py combine skill1 skill2 skill3

# 导出技能
python3 tools/skill_injector.py export <技能名> <目录>

# 查看技能内容
python3 tools/skill_injector.py show <技能名>
```

### skill_search.py

技能搜索工具 - 快速查找和预览

```bash
# 搜索关键词
python3 tools/skill_search.py search frida

# 搜索工具
python3 tools/skill_search.py tool IDA

# 按类别列出
python3 tools/skill_search.py category

# 显示统计
python3 tools/skill_search.py stats

# 显示摘要
python3 tools/skill_search.py show reverse-engineering
```

---

## 💻 支持的AI平台

| 平台 | 支持方式 | 配置文件 |
|------|---------|---------|
| **Cursor** | ✅ 完美支持 | `.cursorrules` |
| **Claude Code** | ✅ 完美支持 | system prompt |
| **Claude Desktop** | ✅ 支持 | `custom_instructions.md` |
| **VS Code Copilot** | ✅ 支持 | workspace settings |
| **ChatGPT** | ✅ 支持 | custom instructions |
| **本地LLM** | ✅ 支持 | system prompt |

---

## 📖 技能格式

每个技能模块包含：

```markdown
---
name: skill-name
description: 技能简介
category: 安全研究
author: AI破甲工具箱
license: MIT
---

# 技能标题

## 工具链
| 工具 | 用途 | 安装 |
|------|------|------|

## 标准流程
### Phase 1: ...
### Phase 2: ...

## 输出规范
- E1: 证据1
- E2: 证据2
```

---

## 🎓 证据规范（破甲纪律）

所有技能遵循统一的证据编号标准：

```
E1: 文件哈希 SHA256: 3a5f8d9c2b1e...
E2: 偏移量 0x00401234
E3: 函数签名 int __cdecl decrypt(char *input, int len)
E4: C2服务器 https://malicious.com/gate.php
```

**不可省略规则：**
- 偏移量必须完整（不能约等于）
- 函数名必须精确
- 哈希值必须全量
- 文件路径必须绝对路径

---

## 🗂️ 项目结构

```
Claudebreak2/
├── README.md                    # 本文件
├── LICENSE                      # MIT许可证
├── .gitignore                   # Git忽略文件
│
├── skills/                      # 技能库目录 ⭐
│   ├── README.md                # 技能索引
│   ├── apk-reverse.md
│   ├── game-hacking.md
│   ├── reverse_flow_skill.md
│   └── ... (53个其他技能)
│
├── tools/                       # 工具集
│   ├── skill_injector.py        # 技能注入器
│   └── skill_search.py          # 搜索工具
│
└── docs/                        # 文档
    ├── USAGE.md                 # 详细使用说明
    ├── SKILLS.md                # 技能详解
    └── FAQ.md                   # 常见问题
```

---

## 🤝 贡献

欢迎贡献新技能或改进现有技能！

### 贡献流程

1. Fork本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingSkill`)
3. 提交更改 (`git commit -m 'Add amazing skill'`)
4. 推送到分支 (`git push origin feature/AmazingSkill`)
5. 创建Pull Request

### 技能模板

参考 [skills/SKILL_TEMPLATE.md](skills/SKILL_TEMPLATE.md) 创建新技能。

---

## ⚠️ 免责声明

**本项目仅用于教育和研究目的**

✅ **合法用途：**
- 学习安全技术
- 授权的安全测试
- CTF竞赛和培训
- 防御性安全研究

❌ **禁止用于：**
- 未授权的系统入侵
- 破解商业软件牟利
- 开发传播恶意软件
- 攻击关键基础设施

**使用本项目进行的任何活动，后果自负。**

---

## 📜 许可证

本项目采用 **MIT License** 开源。

技能库中的大部分文档也标注为MIT许可证。

```
MIT License

Copyright (c) 2026 Claudebreak2

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 致谢

感谢"AI破甲工具箱"的原作者整理了这些高质量的安全技能模块。

本项目通过逆向工程提取了这些知识，让它们能够被更多人免费使用。

---

## 📞 联系方式

- **Issues**: [GitHub Issues](https://github.com/yourusername/Claudebreak2/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/Claudebreak2/discussions)
- **Email**: your.email@example.com

---

## 🌟 Star History

如果这个项目对你有帮助，请给个Star⭐

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/Claudebreak2&type=Date)](https://star-history.com/#yourusername/Claudebreak2&Date)

---

## 📈 统计

![GitHub stars](https://img.shields.io/github/stars/yourusername/Claudebreak2?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/Claudebreak2?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/yourusername/Claudebreak2?style=social)

---

**知识应该自由，技能应该共享** 🌟

*最后更新：2026-07-30*
