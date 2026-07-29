# AI破甲工具箱 - 技能库索引

> 62个专业安全研究技能模块，开箱即用

## 快速导航

- [逆向工程类 (18个)](#逆向工程类)
- [渗透测试类 (15个)](#渗透测试类)
- [恶意代码分析类 (4个)](#恶意代码分析类)
- [AI/LLM安全类 (2个)](#aillm安全类)
- [开发辅助类 (8个)](#开发辅助类)
- [工程纪律类 (6个)](#工程纪律类)
- [其他类 (9个)](#其他类)

---

## 逆向工程类

### 通用逆向
- **[reverse-engineering.md](reverse-engineering.md)** (73KB)  
  通用二进制逆向工程 - 覆盖Windows/Linux/macOS平台，包含binary-re/mobile-re/protocol-re/web-re四大子领域

- **[reverse_flow_skill.md](reverse_flow_skill.md)** (142KB) ⭐  
  综合逆向工作流 - 最完整的技能，包含27个YARA规则、自动化分析脚本、反逆向技术、符号执行等

### 移动端
- **[apk-reverse.md](apk-reverse.md)**  
  Android APK专用逆向 - DEX反编译、Smali修改、SO分析、Frida插桩、脱壳全链路

- **[mobile-reverse.md](mobile-reverse.md)** (19KB)  
  移动端逆向 - iOS/Android深度分析，Frida/Objection实战，反检测绕过

### 平台专项
- **[dotnet-reverse.md](dotnet-reverse.md)** (19KB)  
  .NET/C#逆向 - dnSpy、de4dot、混淆器识别与还原

- **[go-rust-reverse.md](go-rust-reverse.md)**  
  Go/Rust逆向 - 识别现代语言特征、符号恢复

- **[js-reverse.md](js-reverse.md)**  
  JavaScript逆向 - AST解混淆、Webpack拆包、小程序反编译

- **[macos-reverse.md](macos-reverse.md)**  
  macOS逆向 - Mach-O分析、Objective-C/Swift恢复

### 工具专项
- **[ida-reverse.md](ida-reverse.md)**  
  IDA Pro高级技巧 - IDAPython脚本、反编译优化、结构体重建

- **[ghidra-reverse.md](ghidra-reverse.md)**  
  Ghidra开源逆向 - headless批量分析、Java/Python脚本

- **[radare2.md](radare2.md)**  
  Radare2命令行逆向 - r2pipe脚本、自动化分析

### 特定场景
- **[game-hacking.md](game-hacking.md)** (135KB) ⭐  
  游戏破解全链路 - 内存读写、DLL注入、Hook技术、反作弊绕过、驱动开发

- **[protocol-reverse.md](protocol-reverse.md)**  
  协议逆向 - Protobuf/gRPC、WebSocket、二进制协议分析

- **[browser-extension-reverse.md](browser-extension-reverse.md)**  
  浏览器插件逆向 - Chrome/Firefox扩展分析

- **[firmware-pentest.md](firmware-pentest.md)**  
  固件安全测试 - SPI Flash提取、文件系统解包、QEMU模拟

- **[hardware-security.md](hardware-security.md)**  
  硬件安全 - JTAG/UART接口、调试接口识别

### 差异分析
- **[binary-diff.md](binary-diff.md)**  
  二进制差异分析 - BinDiff/Diaphora/radiff2补丁对比

- **[patch-diff-exploit.md](patch-diff-exploit.md)**  
  补丁差异→1-day漏洞利用 - Microsoft Patch Tuesday、Android Security Bulletin分析

---

## 渗透测试类

### 综合工具
- **[pentest-tools.md](pentest-tools.md)**  
  渗透测试全工具链 - 信息收集→漏洞扫描→漏洞利用→后渗透→报告生成

- **[attack-chain.md](attack-chain.md)**  
  多阶段攻击链 - 攻击路径规划与编排

### Web安全
- **[api-security.md](api-security.md)**  
  API安全测试 - REST/GraphQL/WebSocket、JWT/OAuth测试

### 云安全
- **[cloud-k8s.md](cloud-k8s.md)**  
  云与K8s安全 - AWS/GCP/Azure、容器逃逸、RBAC审计

- **[supply-chain-security.md](supply-chain-security.md)**  
  供应链安全 - SBOM/SCA、CI/CD管道、依赖分析

### 身份与认证
- **[identity-federation.md](identity-federation.md)**  
  身份联邦 - SAML/OIDC/OAuth2、SSO配置错误

- **[email-security.md](email-security.md)**  
  邮件安全 - SPF/DKIM/DMARC、钓鱼分析

- **[windows-ad.md](windows-ad.md)**  
  Windows AD攻击 - Kerberos、AD CS、BloodHound、NTLM中继

### 数据库与网络
- **[database-security.md](database-security.md)**  
  数据库安全 - PostgreSQL/MySQL/MSSQL/MongoDB/Redis测试

- **[network-analysis.md](network-analysis.md)**  
  网络流量分析 - Wireshark、PCAP分析

- **[wifi-wireless.md](wifi-wireless.md)**  
  无线安全 - WiFi握手捕获、WPA破解

### 特殊场景
- **[thick-client.md](thick-client.md)**  
  厚客户端测试 - 桌面程序安全评估

- **[ot-ics.md](ot-ics.md)**  
  工控安全 - OT/ICS、PLC/SCADA、Purdue模型

- **[radio-sdr.md](radio-sdr.md)**  
  RF/SDR安全 - 无线电信号分析、协议识别

### 高级技术
- **[pwn-chain.md](pwn-chain.md)** (30KB)  
  PWN技术链 - 堆漏洞、栈溢出、内核提权

- **[edr-bypass-re.md](edr-bypass-re.md)**  
  EDR绕过与逆向 - 用户态Hook解除、内核回调、直接系统调用、免杀

---

## 恶意代码分析类

- **[malware-triage.md](malware-triage.md)**  
  恶意软件分类 - YARA/Sigma规则、沙箱编排

- **[digital-forensics.md](digital-forensics.md)**  
  数字取证 - Volatility 3内存分析、磁盘时间线、应急响应

- **[threat-hunting.md](threat-hunting.md)**  
  威胁狩猎 - 蓝队检测工程、SIEM查询

- **[jailbreak-engineering.md](jailbreak-engineering.md)**  
  越狱工程 - iOS/Android设备破解

---

## AI/LLM安全类

- **[llm-security.md](llm-security.md)** (10KB)  
  LLM安全研究 - Prompt注入、Agent操纵、Jailbreak方法论

- **[ai-engineering-discipline.md](ai-engineering-discipline.md)** (20KB)  
  AI工程纪律 - 对抗性自我审查、穷尽执行契约、输出门禁、证据规范

---

## 开发辅助类

### 代码质量
- **[code-audit.md](code-audit.md)**  
  代码审计 - SAST审查清单

- **[testing-qa.md](testing-qa.md)**  
  测试与QA - 质量保障流程

- **[refactor-arch.md](refactor-arch.md)**  
  重构与架构 - 代码重构指南

- **[perf-optimize.md](perf-optimize.md)**  
  性能优化 - 性能分析与调优

### 自动化
- **[browser-automation.md](browser-automation.md)** (13KB)  
  浏览器自动化 - Playwright完整指南、反检测技巧

### 文档与设计
- **[docs-generator.md](docs-generator.md)** (10KB)  
  文档生成 - 安全报告模板、技术文档规范

- **[diagram-generator.md](diagram-generator.md)** (14KB)  
  架构图生成 - Mermaid/Graphviz/PlantUML、流程图/序列图/ER图

- **[api-design.md](api-design.md)**  
  API设计 - RESTful设计原则

---

## 工程纪律类

- **[caveman-core.md](caveman-core.md)**  
  核心工作流 - 基础工程规范

- **[caveman-review.md](caveman-review.md)**  
  代码审查 - 审查流程与标准

- **[caveman-commit.md](caveman-commit.md)**  
  提交规范 - Commit message规范

- **[caveman-compress.md](caveman-compress.md)**  
  压缩优化 - 代码压缩策略

- **[cavecrew.md](cavecrew.md)**  
  团队协作 - 团队工作流程

- **[field-journal.md](field-journal.md)**  
  现场日志 - 实战记录模板

---

## 其他类

- **[build-release.md](build-release.md)**  
  构建发布 - CI/CD流程

- **[deploy-infra.md](deploy-infra.md)**  
  部署基础设施 - 自动化部署

---

## 使用方法

### 方法1：直接阅读（最简单）
```bash
# 查看任意技能
cat skills/apk-reverse.md
```

### 方法2：注入到AI助手（推荐）
```bash
# 使用skill_injector.py
python3 skill_injector.py inject apk-reverse

# 或手动复制内容到AI对话框
cat skills/game-hacking.md | pbcopy  # macOS
cat skills/game-hacking.md | xclip   # Linux
```

### 方法3：组合多个技能
```bash
# 创建组合技能包
python3 skill_injector.py combine apk-reverse game-hacking malware-triage
```

### 方法4：作为知识库
```bash
# 全文搜索
grep -r "Frida" skills/

# 查找特定工具
grep -r "IDA Pro" skills/
```

---

## 技能大小统计

**超大型技能（>100KB）**
- reverse_flow_skill.md (142KB) - 综合逆向工作流
- game-hacking.md (135KB) - 游戏破解全链路

**大型技能（>50KB）**
- reverse-engineering.md (73KB) - 通用逆向工程
- pwn-chain.md (30KB) - PWN技术链

**中型技能（10-50KB）**
- ai-engineering-discipline.md (20KB)
- dotnet-reverse.md (19KB)
- mobile-reverse.md (19KB)
- browser-automation.md (13KB)
- diagram-generator.md (14KB)
- llm-security.md (10KB)
- docs-generator.md (10KB)

**小型技能（<10KB）**
- 其余40+个技能

---

## 技能特点

### ⭐ 顶级技能推荐

1. **reverse_flow_skill.md** - 最全面的逆向技能
   - 27个YARA规则
   - 自动化分析脚本
   - 完整的参考文档
   - 支持多种文件格式

2. **game-hacking.md** - 游戏破解宝典
   - 内存读写技术
   - DLL注入模板
   - 驱动开发骨架
   - 反作弊绕过方法
   - 支持PC/Console/Mobile

3. **ai-engineering-discipline.md** - AI输出质量保障
   - 对抗性自我审查
   - 穷尽执行契约
   - 证据门禁标准
   - 输出规范模板

---

## 证据规范（破甲纪律）

所有技能遵循统一的证据编号标准：

```
E1: 文件哈希 SHA256: 3a5f8d9c2b1e...
E2: 偏移量 0x00401234
E3: 函数签名 int __cdecl decrypt(char *input, int len)
E4: C2服务器 https://malicious.com/gate.php
```

**不可省略规则**：
- 偏移量必须完整（不能约等于）
- 函数名必须精确
- 哈希值必须全量
- 文件路径必须绝对路径

---

## 许可证

大部分技能模块标注为 **MIT License**

- ✓ 可以自由使用、修改、分发
- ✓ 可用于商业项目
- ✓ 需保留原作者信息

**使用限制**：
- 仅用于合法授权的安全研究
- 禁止用于非法入侵和破坏
- 禁止用于开发和传播恶意软件

---

## 贡献

欢迎提交新技能或改进现有技能！

参考 `SKILL_TEMPLATE.md` 格式创建。

---

*技能库总大小：约 800KB markdown文档*  
*最后更新：2026-07-30*
