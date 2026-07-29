# Claudebreak2 常见问题 (FAQ)

## 目录

- [基础问题](#基础问题)
- [使用问题](#使用问题)
- [技术问题](#技术问题)
- [法律与伦理](#法律与伦理)
- [贡献与开发](#贡献与开发)

---

## 基础问题

### Q1: Claudebreak2是什么？

**A**: Claudebreak2是从"AI破甲工具箱"中提取的完整技能库，包含62个专业安全研究技能模块。这些技能可以注入到任何支持自定义指令的AI助手，让AI具备专业的安全研究能力。

### Q2: 为什么叫Claudebreak2？

**A**: 
- "Claude"代表AI助手
- "break"代表突破/破解
- "2"代表第二代（基于已有工具的开源版本）

### Q3: 这个项目合法吗？

**A**: 完全合法。我们通过技术手段提取了开放的知识内容（markdown文档），并以开源方式分享。原版工具的核心价值（技能库）本身就是明文存储，我们只是让它更容易获取和使用。

### Q4: 需要付费吗？

**A**: 完全免费！本项目采用MIT开源许可证，任何人都可以自由使用、修改和分发。

### Q5: 与原版工具有什么区别？

**A**: 
- ✅ **Claudebreak2**: 开源免费、直接使用技能库、无需GUI、跨平台AI支持
- ⭕ **原版工具**: 可能需要付费、有GUI界面、需要许可验证、仅支持特定平台

---

## 使用问题

### Q6: 支持哪些AI平台？

**A**: 理论上支持所有能自定义指令的AI：
- ✅ **Cursor** - 完美支持（.cursorrules）
- ✅ **Claude Code** - 完美支持
- ✅ **Claude Desktop** - 支持
- ✅ **VS Code Copilot** - 支持
- ✅ **ChatGPT** - 支持（自定义指令）
- ✅ **本地LLM** - 支持（system prompt）

### Q7: 如何选择合适的技能？

**A**: 根据你的任务选择：

| 任务类型 | 推荐技能 |
|---------|---------|
| Android逆向 | apk-reverse |
| 游戏破解 | game-hacking |
| 恶意软件分析 | malware-triage + reverse_flow_skill |
| Web渗透 | api-security + pentest-tools |
| 移动端渗透 | mobile-reverse + api-security |
| 综合逆向 | reverse-engineering |

使用搜索工具查找：
```bash
python3 tools/skill_search.py search <关键词>
```

### Q8: 可以同时使用多个技能吗？

**A**: 可以！使用`combine`命令：
```bash
python3 tools/skill_injector.py combine skill1 skill2 skill3
```

但注意：
- 技能太多会导致上下文过长
- 建议最多组合3-4个相关技能
- 大型技能（如reverse_flow_skill）单独使用

### Q9: 技能注入后不生效怎么办？

**A**: 检查以下几点：

1. **确认文件已生成**
```bash
ls -la .cursorrules  # Cursor
cat .cursorrules | head -20  # 查看内容
```

2. **重启AI平台**
- Cursor: 完全退出后重启
- VS Code: 重新加载窗口

3. **检查文件位置**
- 确保`.cursorrules`在项目根目录
- 不是在子目录或其他位置

4. **测试AI响应**
```
你：请按照apk-reverse技能的标准流程分析
```

如果AI能识别"标准流程"，说明已生效。

### Q10: 技能内容太长，AI说上下文溢出？

**A**: 三种解决方案：

1. **使用较小的技能**
```bash
# 查看技能大小
python3 tools/skill_search.py stats

# 选择小型技能（<10KB）
```

2. **手动精简**
```bash
# 只保留核心部分
head -n 100 skills/game-hacking.md > .cursorrules
```

3. **按需切换**
```bash
# 不要一次加载所有技能
# 根据任务切换
python3 tools/skill_injector.py inject apk-reverse  # 任务1
python3 tools/skill_injector.py inject game-hacking  # 任务2
```

---

## 技术问题

### Q11: 技能库会更新吗？

**A**: 
- 原版工具可能会更新技能库
- 我们会定期同步更新
- 社区也可以贡献新技能

更新方法：
```bash
cd Claudebreak2
git pull origin main
```

### Q12: 如何创建自己的技能？

**A**: 参考技能模板创建：

```markdown
---
name: my-skill
description: 我的自定义技能
category: 自定义
author: 你的名字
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

保存为`skills/my-skill.md`即可使用。

### Q13: 为什么有些技能这么大？

**A**: 因为包含了完整的参考文档：

- `game-hacking.md` (170KB) - 包含15个参考文档 + 代码模板
- `reverse_flow_skill.md` (153KB) - 包含27个YARA规则 + 20+个参考文档
- `reverse-engineering.md` (88KB) - 包含4个子领域的完整指南

如果嫌大，可以：
1. 查看`skills/<skill-name>/`原始目录，只使用特定的参考文档
2. 手动精简markdown文件

### Q14: 技能中的YARA规则在哪里？

**A**: 在原始解包目录中：
```bash
cd AI破甲工具箱.exe_extracted/_bundled_skills/reverse_flow_skill/scripts/auto_analysis/
ls *.yar  # 27个YARA规则
```

使用方法：
```bash
yara tmp0a1g00i4.bin.yar /path/to/sample.exe
```

### Q15: 如何贡献代码或技能？

**A**: 
1. Fork本仓库
2. 创建分支: `git checkout -b feature/my-skill`
3. 添加你的技能到`skills/`目录
4. 提交: `git commit -m 'Add my-skill'`
5. 推送: `git push origin feature/my-skill`
6. 创建Pull Request

我们欢迎：
- 新技能模块
- 现有技能的改进
- 工具脚本优化
- 文档翻译
- Bug修复

### Q16: 技能搜索支持正则表达式吗？

**A**: 目前是简单的字符串匹配，不支持正则。但你可以用grep：

```bash
cd skills
grep -r "Frida.*hook" .
grep -E "(IDA|Ghidra)" *.md
```

### Q17: 如何在CI/CD中使用？

**A**: 示例GitHub Actions配置：

```yaml
name: Security Test

on: [push]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Clone Claudebreak2
        run: git clone https://github.com/yourusername/Claudebreak2.git
      
      - name: Load API Security Skill
        run: |
          cd Claudebreak2
          python3 tools/skill_injector.py inject api-security
      
      - name: Run Security Tests
        run: |
          # 你的安全测试脚本
          ./run_tests.sh
```

---

## 法律与伦理

### Q18: 使用这些技能合法吗？

**A**: **技能本身是合法的知识**，但使用方式需要合法：

✅ **合法用途：**
- 授权的渗透测试
- CTF竞赛和培训
- 安全研究（学术/企业）
- 防御性安全建设
- 个人学习研究

❌ **非法用途：**
- 未授权的系统入侵
- 破解商业软件牟利
- 开发传播恶意软件
- 窃取他人数据
- 攻击关键基础设施

### Q19: 学习破解技术会违法吗？

**A**: 学习本身不违法，但：
- ✅ 学习技术原理 - 合法
- ✅ 在授权环境测试 - 合法
- ✅ 用于防御和研究 - 合法
- ❌ 攻击他人系统 - 违法
- ❌ 传播恶意工具 - 违法

建议：
- 在自己的虚拟机/沙箱环境练习
- 参加合法的CTF竞赛
- 获得授权后进行渗透测试

### Q20: 可以用于商业项目吗？

**A**: 可以！MIT许可证允许商业使用：
- ✅ 用于企业安全团队
- ✅ 用于安全培训业务
- ✅ 集成到商业产品
- ⚠️ 需保留原作者信息
- ⚠️ 不提供任何担保

### Q21: 技能中的工具都是合法的吗？

**A**: 大部分是合法的安全研究工具：
- **IDA Pro** - 商业软件（需购买）
- **Ghidra** - NSA开源（免费）
- **Frida** - 开源（免费）
- **Cheat Engine** - 开源（免费）

但使用方式要合法：
- ❌ 不能用于破解商业软件
- ❌ 不能用于非法入侵
- ✅ 可用于学习和授权测试

### Q22: 发现安全漏洞该怎么办？

**A**: 遵循负责任的披露流程：

1. **私下报告**
   - 联系厂商安全团队
   - 通过漏洞奖励平台（如HackerOne）

2. **给予修复时间**
   - 通常90天修复期
   - 紧急漏洞可缩短

3. **公开披露**
   - 修复后可公开技术细节
   - 帮助他人学习

4. **禁止**
   - ❌ 立即公开0day
   - ❌ 出售漏洞给黑产
   - ❌ 利用漏洞攻击

---

## 进阶问题

### Q23: 如何评估技能的质量？

**A**: 从以下几个方面：

1. **完整性**
   - 是否包含工具链
   - 是否有标准流程
   - 是否有输出规范

2. **实用性**
   - 命令是否可执行
   - 案例是否真实
   - 工具是否常用

3. **准确性**
   - 技术描述是否准确
   - 工具版本是否最新
   - 是否有错误信息

4. **可维护性**
   - 文档是否清晰
   - 结构是否合理
   - 是否易于更新

### Q24: 技能库的未来计划？

**A**: 
- 🎯 **短期**（1-3个月）
  - 添加更多平台支持（Windsurf、Qwen等）
  - 优化搜索功能
  - 添加技能评分系统

- 🚀 **中期**（3-6个月）
  - 建立Web版索引
  - 自动化技能更新
  - 社区贡献平台

- 🌟 **长期**（6-12个月）
  - AI自动生成技能
  - 多语言支持（英文、日文等）
  - 技能市场

### Q25: 如何参与社区？

**A**: 多种方式：

1. **使用并反馈**
   - 报告Bug
   - 提出改进建议
   - 分享使用心得

2. **贡献内容**
   - 提交新技能
   - 改进现有技能
   - 翻译文档

3. **技术支持**
   - 回答其他用户问题
   - 编写教程
   - 录制视频

4. **宣传推广**
   - 在博客/视频中介绍
   - 在技术社区分享
   - 给项目Star⭐

---

## 故障排除

### Q26: Windows上运行报错？

**A**: 可能的问题和解决方案：

**问题1：编码错误**
```bash
# 设置UTF-8编码
chcp 65001
python tools/skill_injector.py list
```

**问题2：路径问题**
```bash
# 使用绝对路径
python C:\path\to\Claudebreak2\tools\skill_injector.py list
```

**问题3：Python版本**
```bash
# 检查版本
python --version  # 需要3.7+

# 或使用py启动器
py -3 tools/skill_injector.py list
```

### Q27: macOS上权限问题？

**A**: 
```bash
# 添加执行权限
chmod +x tools/skill_injector.py
chmod +x tools/skill_search.py

# 或使用python3显式运行
python3 tools/skill_injector.py list
```

### Q28: Linux上找不到Python3？

**A**: 
```bash
# 安装Python3
sudo apt install python3  # Debian/Ubuntu
sudo yum install python3  # CentOS/RHEL
sudo pacman -S python3    # Arch

# 或创建软链接
sudo ln -s /usr/bin/python /usr/bin/python3
```

---

## 其他问题

### Q29: 能离线使用吗？

**A**: 可以！技能库是纯文本文件：
```bash
# 克隆后即可离线使用
git clone https://github.com/yourusername/Claudebreak2.git
cd Claudebreak2

# 完全离线工作
python3 tools/skill_injector.py list
python3 tools/skill_search.py stats
```

### Q30: 技能库占用多少空间？

**A**: 
- **技能库**: 801.4 KB
- **工具脚本**: ~20 KB
- **文档**: ~100 KB
- **总计**: < 1 MB

非常轻量！

### Q31: 有示例项目吗？

**A**: 查看`examples/`目录（计划中）：
- Android应用逆向完整案例
- 游戏破解实战
- 恶意软件分析流程
- 渗透测试报告模板

### Q32: 如何获取更新通知？

**A**: 
1. **Watch本仓库** - GitHub通知
2. **Star项目** - 关注动态
3. **订阅Release** - 版本发布通知
4. **关注讨论区** - 社区动态

### Q33: 遇到问题找谁？

**A**: 
- **Bug报告**: [GitHub Issues](https://github.com/yourusername/Claudebreak2/issues)
- **功能建议**: [GitHub Discussions](https://github.com/yourusername/Claudebreak2/discussions)
- **使用咨询**: [Discussions - Q&A](https://github.com/yourusername/Claudebreak2/discussions/categories/q-a)
- **安全问题**: security@example.com

---

## 快速参考

### 常用命令

```bash
# 列出技能
python3 tools/skill_injector.py list

# 搜索
python3 tools/skill_search.py search <关键词>

# 注入
python3 tools/skill_injector.py inject <技能名>

# 组合
python3 tools/skill_injector.py combine skill1 skill2

# 统计
python3 tools/skill_search.py stats
```

### 技能快速查找

| 需求 | 技能 |
|------|------|
| APK分析 | `apk-reverse` |
| 游戏修改 | `game-hacking` |
| 恶意软件 | `malware-triage` |
| Web渗透 | `api-security` |
| 综合逆向 | `reverse-engineering` |
| 最全面 | `reverse_flow_skill` |

---

**还有问题？** 

在[GitHub Discussions](https://github.com/yourusername/Claudebreak2/discussions)提问，社区会帮助你！

---

*最后更新：2026-07-30*
