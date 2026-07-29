# Claudebreak2 使用指南

## 目录

- [安装](#安装)
- [快速开始](#快速开始)
- [详细使用](#详细使用)
- [高级用法](#高级用法)
- [故障排除](#故障排除)

---

## 安装

### 前置要求

- Python 3.7+
- Git

### 克隆仓库

```bash
git clone https://github.com/yourusername/Claudebreak2.git
cd Claudebreak2
```

### 验证安装

```bash
python3 tools/skill_injector.py list
```

如果看到技能列表，说明安装成功。

---

## 快速开始

### 1. 浏览技能

```bash
# 列出所有技能
python3 tools/skill_injector.py list

# 搜索关键词
python3 tools/skill_search.py search frida

# 查看技能统计
python3 tools/skill_search.py stats
```

### 2. 注入技能到Cursor

```bash
# 注入单个技能
python3 tools/skill_injector.py inject apk-reverse

# 注入后，打开Cursor，AI已具备APK逆向能力
```

### 3. 开始使用

在Cursor中对话：
```
你：帮我分析这个app.apk

AI：好的，按照APK逆向标准流程分析：
Phase 1: 基础侦察
...
```

---

## 详细使用

### skill_injector.py - 技能注入器

#### 列出所有技能

```bash
python3 tools/skill_injector.py list
```

输出示例：
```
======================================================================
AI破甲工具箱 - 技能库清单
======================================================================

【安全研究】
  • apk-reverse                    - Android APK专用逆向工程
  • game-hacking                   - 游戏破解全链路
  ...
```

#### 查看技能详情

```bash
python3 tools/skill_injector.py show <技能名>
```

示例：
```bash
python3 tools/skill_injector.py show game-hacking
```

#### 注入技能

**注入到Cursor：**
```bash
python3 tools/skill_injector.py inject <技能名>
```

这会创建/更新 `.cursorrules` 文件。

**注入到Claude Desktop：**
```bash
python3 tools/skill_injector.py claude <技能名>
```

#### 组合多个技能

```bash
python3 tools/skill_injector.py combine skill1 skill2 skill3
```

示例：
```bash
# 移动端渗透组合
python3 tools/skill_injector.py combine apk-reverse mobile-reverse api-security

# 游戏破解组合
python3 tools/skill_injector.py combine game-hacking reverse-engineering edr-bypass-re
```

#### 导出技能

```bash
python3 tools/skill_injector.py export <技能名> [输出目录]
```

示例：
```bash
python3 tools/skill_injector.py export apk-reverse ~/my-skills/
```

---

### skill_search.py - 搜索工具

#### 搜索关键词

```bash
python3 tools/skill_search.py search <关键词>
```

示例：
```bash
python3 tools/skill_search.py search frida
python3 tools/skill_search.py search "内存注入"
```

#### 搜索工具

```bash
python3 tools/skill_search.py tool <工具名>
```

示例：
```bash
python3 tools/skill_search.py tool IDA
python3 tools/skill_search.py tool Ghidra
```

#### 按类别列出

```bash
python3 tools/skill_search.py category
```

#### 查看统计信息

```bash
python3 tools/skill_search.py stats
```

输出：
```
技能库统计
======================================================================

总技能数: 56
总大小: 801.4 KB
总行数: 25,731
平均大小: 14.3 KB

最大的10个技能:
 1. game-hacking                         170.6 KB
 2. reverse_flow_skill                   153.2 KB
 ...
```

---

## 高级用法

### 1. 自定义技能路径

如果你想从其他目录加载技能：

```python
# 修改skill_injector.py中的默认路径
SkillInjector(skills_dir="/path/to/your/skills")
```

### 2. 创建自己的技能

参考 `skills/README.md` 中的模板创建：

```markdown
---
name: my-custom-skill
description: 我的自定义技能
category: 自定义
author: 你的名字
license: MIT
---

# 技能标题

## 工具链
...

## 标准流程
...
```

### 3. 批量注入

创建一个脚本批量注入常用技能：

```bash
#!/bin/bash
# batch_inject.sh

SKILLS=(
    "apk-reverse"
    "game-hacking"
    "reverse-engineering"
    "malware-triage"
)

for skill in "${SKILLS[@]}"; do
    python3 tools/skill_injector.py inject "$skill"
    echo "✓ 已注入 $skill"
done
```

### 4. 集成到IDE

**VS Code：**

1. 创建 `.vscode/settings.json`
2. 添加：
```json
{
  "github.copilot.advanced": {
    "contextPrompt": "@file:skills/apk-reverse.md"
  }
}
```

**JetBrains IDE：**

使用Copilot插件的自定义指令功能。

---

## 不同AI平台的使用方法

### Cursor

**自动注入（推荐）：**
```bash
python3 tools/skill_injector.py inject apk-reverse
```

**手动注入：**
1. 复制技能内容
2. 创建/编辑 `.cursorrules` 文件
3. 粘贴技能内容

### Claude Code

直接在对话中粘贴技能内容作为上下文。

### Claude Desktop

```bash
python3 tools/skill_injector.py claude apk-reverse
```

或手动复制到自定义指令。

### ChatGPT

1. 打开设置 → 自定义指令
2. 粘贴技能内容到"About me"或"How would you like ChatGPT to respond"

### 本地LLM（Ollama/LM Studio等）

将技能内容添加到system prompt：

```python
system_prompt = open("skills/apk-reverse.md").read()

response = client.chat.completions.create(
    model="your-model",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "分析这个APK"}
    ]
)
```

---

## 实战案例

### 案例1：Android应用逆向

**目标**：分析某社交应用，找出用户数据上传逻辑

**步骤：**

1. 加载技能
```bash
python3 tools/skill_injector.py inject apk-reverse
```

2. 在Cursor中对话
```
你：分析social_app.apk，重点关注用户数据上传

AI：执行APK逆向标准流程...

Phase 1: 基础侦察
E1: 包名 com.social.app
E2: 版本 2.3.1
E3: 目标SDK 33

Phase 2: 反编译
$ apktool d social_app.apk
$ jadx -d output social_app.apk

Phase 3: 代码分析
E4: 数据上传类 com.social.app.network.DataUploader
E5: 上传端点 https://api.social.com/user/upload
E6: 上传数据：通讯录、位置、设备信息

Phase 4: 网络分析
[抓包数据...]

Phase 5: 风险评估
[隐私风险报告...]
```

### 案例2：游戏金币修改

**目标**：修改某RPG游戏的金币数量

**步骤：**

1. 加载技能
```bash
python3 tools/skill_injector.py combine game-hacking reverse-engineering
```

2. 对话
```
你：帮我写一个Cheat Engine脚本，修改游戏金币

AI：按照game-hacking/memory-rw.md标准流程：

Phase 1: 定位内存地址
1. 打开CE，附加到进程
2. 搜索当前金币值
3. 修改金币后再次搜索
4. 找到地址 0x7FF6ABCD1234

Phase 2: 指针链分析
E1: 基址 game.exe+0x2AB000
E2: 偏移链 [+0x8][+0x120][+0x18]

Phase 3: CE脚本
[生成完整Lua脚本]

Phase 4: 反作弊绕过
检测到游戏使用EAC
建议方案：内核驱动方式
参考代码：[driver.c模板]
```

### 案例3：恶意软件分析

**目标**：分析未知样本，生成YARA规则

**步骤：**

1. 加载技能组合
```bash
python3 tools/skill_injector.py combine malware-triage reverse_flow_skill digital-forensics
```

2. 使用自动化YARA规则
```bash
cd skills/reverse_flow_skill/scripts/auto_analysis/
yara *.yar /path/to/sample.exe
```

3. AI辅助分析
```
你：分析这个恶意样本sample.exe

AI：执行恶意软件分类流程...

Phase 1: 基础信息
E1: MD5 a1b2c3d4...
E2: SHA256 3a5f8d...
E3: 编译时间 2026-07-15

Phase 2: 行为分析
[沙箱运行结果]
E4: C2服务器 192.168.1.100:8080
E5: 持久化 HKCU\Software\Microsoft\Windows\CurrentVersion\Run

Phase 3: 代码分析
[IDA分析结果]
E6: 加密算法 XOR with key 0x42

Phase 4: YARA规则生成
[自动生成的YARA规则]
```

---

## 故障排除

### 问题1：import错误

**症状：**
```
ModuleNotFoundError: No module named 'xxx'
```

**解决：**
检查Python版本：
```bash
python3 --version  # 需要3.7+
```

### 问题2：.cursorrules不生效

**症状：**
注入后AI没有技能增强

**解决：**
1. 检查文件是否生成：`ls -la .cursorrules`
2. 重启Cursor
3. 确认文件在项目根目录

### 问题3：技能内容过大

**症状：**
AI响应"上下文太长"

**解决：**
1. 只注入需要的部分：
```bash
# 查看技能大小
python3 tools/skill_search.py stats

# 选择较小的技能
# 或手动编辑.cursorrules，删除不需要的部分
```

2. 分批注入，需要时切换

### 问题4：中文乱码

**症状：**
技能内容显示乱码

**解决：**
确保使用UTF-8编码：
```bash
file .cursorrules  # 应该显示 UTF-8
```

---

## 性能优化

### 1. 技能缓存

频繁使用的技能可以保存为模板：

```bash
# 保存常用组合
python3 tools/skill_injector.py combine \
    apk-reverse mobile-reverse api-security \
    > ~/.claudebreak2/mobile-pentest.md
```

### 2. 精简技能

如果技能太大，可以手动精简：

```bash
# 只保留Phase 1和Phase 2
head -n 100 skills/game-hacking.md > skills/game-hacking-lite.md
```

### 3. 索引建立

为大型技能库建立索引：

```bash
python3 tools/skill_search.py tools > tool_index.txt
```

---

## 最佳实践

### 1. 技能选择

- **单一任务**：使用单个技能
- **复杂任务**：组合2-3个相关技能
- **探索学习**：加载大型综合技能（如reverse_flow_skill）

### 2. 证据规范

使用技能时，要求AI遵循证据编号：

```
你：分析这个程序，请使用证据编号（E1, E2...）

AI：好的，执行分析：
E1: 文件哈希 SHA256: ...
E2: 编译器 MSVC 2019
...
```

### 3. 技能更新

定期检查更新：

```bash
cd Claudebreak2
git pull origin main
```

### 4. 自定义扩展

在技能基础上添加自己的笔记：

```bash
# 在.cursorrules末尾追加
cat >> .cursorrules << EOF

# 我的自定义规则
- 优先使用开源工具
- 输出包含时间戳
- 代码注释必须详细
EOF
```

---

## 常见工作流

### 工作流1：日常逆向

```bash
# 1. 早上启动，加载通用技能
python3 tools/skill_injector.py inject reverse-engineering

# 2. 遇到特定任务，切换技能
python3 tools/skill_injector.py inject apk-reverse

# 3. 需要深度分析，加载完整技能
python3 tools/skill_injector.py inject reverse_flow_skill
```

### 工作流2：渗透测试

```bash
# 1. 项目开始，加载工具链
python3 tools/skill_injector.py inject pentest-tools

# 2. Web测试
python3 tools/skill_injector.py inject api-security

# 3. 内网渗透
python3 tools/skill_injector.py inject windows-ad

# 4. 报告生成
python3 tools/skill_injector.py inject docs-generator
```

### 工作流3：恶意软件分析

```bash
# 1. 初步分类
python3 tools/skill_injector.py inject malware-triage

# 2. 深度分析
python3 tools/skill_injector.py combine \
    reverse_flow_skill \
    digital-forensics

# 3. 生成IOC
python3 tools/skill_injector.py inject threat-hunting
```

---

## 进阶技巧

### 1. 使用别名

```bash
# 在 ~/.bashrc 或 ~/.zshrc 中添加
alias cbi='python3 /path/to/Claudebreak2/tools/skill_injector.py inject'
alias cbs='python3 /path/to/Claudebreak2/tools/skill_search.py search'

# 使用
cbi apk-reverse
cbs frida
```

### 2. 多项目管理

```bash
# 为不同项目创建不同的技能组合
# 项目A：移动安全
cd /project-a
python3 ~/Claudebreak2/tools/skill_injector.py combine apk-reverse mobile-reverse

# 项目B：游戏破解
cd /project-b
python3 ~/Claudebreak2/tools/skill_injector.py combine game-hacking edr-bypass-re
```

### 3. CI/CD集成

在CI流程中自动注入技能：

```yaml
# .github/workflows/security-test.yml
steps:
  - name: Load Security Skills
    run: |
      git clone https://github.com/yourusername/Claudebreak2.git
      python3 Claudebreak2/tools/skill_injector.py inject api-security
```

---

## 社区资源

- **GitHub Issues**: 报告问题和建议
- **GitHub Discussions**: 技术讨论和经验分享
- **Wiki**: 详细文档和案例

---

*最后更新：2026-07-30*
