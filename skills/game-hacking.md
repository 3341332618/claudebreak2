---
name: game-hacking
description: |
  游戏辅助开发全链路助手——覆盖内存读写、协议分析、反编译、Hook 技术、驱动级隐藏、自动化脚本。
  支持 C/C++、Python、x86/x64 汇编、DirectX/OpenGL。适用于 PC 端游、Android/iOS 手游、主机游戏。
  当用户提到以下任何关键词时必须触发：游戏外挂、游戏辅助、内存修改、CE教程、游戏Hook、
  协议分析、反编译、驱动隐藏、游戏脚本、按键精灵、游戏逆向、内存扫描、指针追踪、DLL注入、
  游戏破解、脱壳、抓包分析、Frida、Xposed、il2cpp、Unity逆向、UE4逆向、DirectX Hook、
  OpenGL Hook、游戏自动化、坐标识别、模板匹配、游戏安全测试。
category: 安全研究
author: Administrator
license: MIT
---

# 游戏辅助开发全链路指南

> **按需读取** — 本技能共 10 个章节。跳至需要的部分：`#### DLL 注入` | `#### 内存读写` | `#### Hook 技术` | `#### 反外挂对抗` | `#### 逆向工程工具链`

## 与 AI破甲工具箱的兼容性

本技能专注于技术实现。当与破甲纪律配合使用时：
- 内存偏移量、指针链、函数地址 → 附带证据编号 (E1/E2…)
- 反外挂绕过方案 → 使用 Auto-Clarity 给完整上下文 (不可压缩)
- 工具链/命令输出 → 保持原样，不简化

## 概述

游戏辅助开发是逆向工程的一个分支，核心是**理解游戏的运行机制，然后在此基础上扩展或修改其行为**。

开发流程遵循「由外到内、由浅入深」的原则：

```
目标分析 → 方案选择 → 环境搭建 → 逆向分析 → 功能实现 → 测试验证
```

## 何时使用

- 开发游戏辅助工具（自瞄、透视、加速等）
- 分析游戏网络协议（抓包、重放、伪造）
- 逆向游戏客户端逻辑（反编译、动态调试）
- 修改游戏内存数据（血量、坐标、物品等）
- 编写游戏自动化脚本（挂机、刷副本、日常任务）
- 学习游戏安全与逆向工程

## 技术栈速查

| 语言/工具 | 用途 |
|-----------|------|
| C/C++ | 内存读写、DLL注入、Hook实现、驱动开发 |
| Python | 协议分析、自动化脚本、Frida脚本、图像识别 |
| x86/x64 汇编 | 代码分析、Shellcode编写、指令级修改 |
| DirectX/OpenGL | 渲染Hook、透视实现、Overlay绘制 |
| Frida | 手游动态插桩、函数Hook |
| IDA Pro / Ghidra | 静态反编译分析 |
| x64dbg / WinDbg | 动态调试跟踪 |
| Wireshark / mitmproxy | 网络协议抓包分析 |
| OpenCV | 图像识别、模板匹配 |

## 开发工作流

### 第一步：目标分析

在动手之前，先弄清楚目标游戏的基本信息：

1. **游戏引擎** — Unity（C#/IL2CPP）、Unreal Engine（C++）、自研引擎
2. **保护机制** — 反调试、加壳、完整性校验、驱动保护
3. **运行平台** — Windows / Android / iOS / 主机
4. **网络架构** — 客户端权威 / 服务器权威 / P2P
5. **内存特征** — 关键数据结构、基址、偏移

```bash
# 快速判断引擎
# Unity: 存在 global-metadata.dat、il2cpp 相关文件
# UE4: 存在 .pak 文件、UE4 编辑器特征
# 自研: 需要更深入的逆向分析

# 查看进程模块
# Windows: 使用 Process Hacker 或 tasklist /m
# Android: adb shell cat /proc/<pid>/maps
```

### 第二步：方案选择

根据需求选择技术路线：

| 需求 | 推荐方案 | 参考文档 |
|------|----------|----------|
| 修改游戏数值 | 内存读写 | `references/memory-rw.md` |
| 分析/伪造网络包 | 协议分析 | `references/protocol-analysis.md` |
| 理解游戏逻辑 | 反编译 | `references/decompilation.md` |
| 拦截/修改函数 | Hook技术 | `references/hook-techniques.md` |
| 隐藏辅助进程 | 驱动开发 | `references/driver-dev.md` |
| 自动执行操作 | 自动化脚本 | `references/automation.md` |

### 第三步：环境搭建

**基础工具链（Windows PC）：**

```
逆向分析:
  - IDA Pro 7.x 或 Ghidra（免费）— 静态分析
  - x64dbg — 动态调试
  - Cheat Engine — 内存扫描
  - Process Hacker — 进程分析

网络分析:
  - Wireshark — 底层抓包
  - mitmproxy — HTTP/HTTPS 代理
  - Fiddler — Web 调试代理

开发工具:
  - Visual Studio — C/C++ 开发
  - Python 3.x + pip — 脚本开发
  - MinGW — GCC 编译器

手游特化:
  - Frida — 动态插桩
  - jadx — APK 反编译
  - Il2CppDumper — Unity IL2CPP 分析
```

**Android 手游环境：**

```bash
# 安装 Frida
pip install frida-tools

# Root 设备 + Magisk + LSPosed
# 安装 Xposed 框架用于 Hook Java 层
```

### 第四步：逆向分析

按照「静态 → 动态 → 协议」的顺序逐步深入：

1. **静态分析** — 用 IDA/Ghidra 打开目标文件，找到关键函数
2. **动态调试** — 用 x64dbg/Frida 跟踪运行时行为
3. **协议分析** — 抓包分析网络通信结构

详见各模块 reference 文档。

### 第五步：功能实现

根据分析结果选择实现方式：

- **内存修改类**：使用 `ReadProcessMemory` / `WriteProcessMemory` 或驱动级读写
- **Hook类**：Inline Hook / IAT Hook / 渲染Hook
- **协议类**：代理转发 / 自定义客户端 / 协议重放
- **自动化类**：图像识别 + 模拟输入

代码模板位于 `scripts/templates/` 目录。

### 第六步：测试验证

- 功能测试：验证功能是否正常工作
- 稳定性测试：长时间运行是否崩溃
- 兼容性测试：不同游戏版本是否兼容
- 检测测试：是否被反外挂系统检测

## 平台特化

根据目标平台选择对应的特化文档：

- **PC 端游** — `references/platform-pc.md`（DirectX Hook、进程注入、驱动开发）
- **手游** — `references/platform-mobile.md`（Frida、Xposed、so注入、il2cpp）
- **主机** — `references/platform-console.md`（存档修改、自制系统）

## 学习路径

### 入门阶段（1-2个月）

```
1. Cheat Engine Tutorial — CE 自带的 7 关教程，学习内存扫描基础
2. 基础汇编 — x86 汇编基础（寄存器、指令、栈）
3. 简单游戏逆向 — 用 CE 分析单机游戏的血量、金币
4. Python 基础 — 后续脚本开发需要
```

### 进阶阶段（3-6个月）

```
1. IDA/Ghidra 使用 — 静态分析入门
2. x64dbg 动态调试 — 跟踪函数调用、分析逻辑
3. Hook 技术 — Inline Hook, IAT Hook, DLL 注入
4. 协议分析 — Wireshark 抓包、HTTP/HTTPS 代理
5. 游戏引擎基础 — Unity/UE4 的基本结构
```

### 高级阶段（6个月+）

```
1. 驱动开发 — WDF 框架、内核通信
2. 反外挂对抗 — 分析主流反外挂系统
3. 引擎逆向 — IL2CPP/UE4 深度分析
4. 混淆与反混淆 — 代码保护与绕过
5. 安全研究 — 漏洞挖掘、安全审计
```

## 高级技术详解

### DLL 注入

DLL 注入是将自定义代码加载到目标游戏进程中的核心技术。

**6 种注入方法（从简单到高级）：**

| 方法 | 原理 | 隐蔽性 | 难度 |
|------|------|--------|------|
| **CreateRemoteThread** | 创建远程线程调用 LoadLibrary | 低 | ★★ |
| **SetWindowsHookEx** | 利用系统钩子机制注入 | 中 | ★★ |
| **APC 注入** | 异步过程调用注入 | 中 | ★★★ |
| **进程空洞 (Process Hollowing)** | 挂起进程，替换内存内容 | 高 | ★★★★ |
| **Thread Hijacking** | 劫持已有线程执行注入代码 | 高 | ★★★★ |
| **反射式注入** | DLL 自加载，不经过 LoadLibrary | 最高 | ★★★★★ |

**CreateRemoteThread 基本流程：**
```
1. OpenProcess() — 打开目标进程
2. VirtualAllocEx() — 在目标进程分配内存
3. WriteProcessMemory() — 写入 DLL 路径
4. CreateRemoteThread() — 创建线程调用 LoadLibraryA
5. CloseHandle() — 清理句柄
```

**Interception 驱动注入（硬件级）：**
```
- 内核级输入注入，和真实硬件输入无法区分
- 安装 Interception 驱动后用 Python/C++ 调用
- 游戏无法检测（反外挂只能检测软件级输入）
- 详见: https://github.com/oblitum/Interception
```

### 内存读写（高级）

**libmem 库（推荐）：**
- 跨平台游戏黑客库（C/C++/Rust/Python）
- GitHub 1.2k stars: https://github.com/rdbo/libmem
- 功能：进程查找、内存读写、模式扫描、Hook、汇编/反汇编
- Python 安装：`pip install libmem`

**核心 API：**
```
进程操作: LM_FindProcess, LM_EnumProcesses, LM_IsProcessAlive
模块操作: LM_FindModule, LM_EnumModules, LM_LoadModule
内存操作: LM_ReadMemory, LM_WriteMemory, LM_AllocMemory
扫描操作: LM_PatternScan, LM_SigScan, LM_DeepPointer
Hook操作: LM_HookCode, LM_VmtHook, LM_UnhookCode
```

**指针追踪（Pointer Chain）：**
```
游戏基址 → 第一层偏移 → 第二层偏移 → ... → 最终地址
每次游戏更新基址会变，但指针链结构通常不变
使用 Cheat Engine 的指针扫描功能找到稳定指针链
```

### Hook 技术（高级）

| 类型 | 原理 | 用途 |
|------|------|------|
| **Inline Hook** | 替换函数开头几条指令为跳转 | 拦截任意函数 |
| **IAT Hook** | 修改导入地址表 | 拦截 API 调用 |
| **VMT Hook** | 替换虚函数表指针 | 拦截 C++ 虚函数 |
| **DXGI Hook** | 拦截 DirectX 渲染管线 | 透视、ESP |
| **DirectInput Hook** | 拦截输入 API | 绕过输入捕获 |

**Inline Hook 原理：**
```
原始函数:
  push rbp        ← 保存原指令
  mov rbp, rsp    ← 保存原指令
  ...             ← 原函数逻辑

Hook 后:
  jmp my_hook     ← 替换为跳转到自定义函数
  nop             ← 填充
  ...             ← 原函数逻辑（不执行）

my_hook:
  执行自定义逻辑
  执行被替换的原指令
  jmp 回原函数继续执行
```

### 反外挂对抗

**主流反外挂系统：**
| 系统 | 保护游戏 | 检测方式 |
|------|---------|---------|
| **EasyAntiCheat (EAC)** | Fortnite, Apex | 内核驱动 + 行为分析 |
| **BattlEye** | PUBG, R6S | 内核驱动 + 内存扫描 |
| **VAC** | CS2, Dota2 | 签名扫描 + 行为分析 |
| **Vanguard** | Valorant | 内核驱动（开机启动） |
| **ACE** | 和平精英 | 驱动 + 硬件指纹 + 行为分析 |

**检测手段：**
```
1. 进程扫描 — 检查可疑进程名、窗口标题
2. 内存扫描 — 扫描游戏内存是否被修改
3. 模块扫描 — 检查是否有多余的 DLL 加载
4. API 监控 — 监控 SendInput、ReadProcessMemory 等
5. 行为分析 — 鼠标轨迹、命中率、反应时间统计
6. 驱动检测 — 检查是否有可疑内核驱动
7. 完整性校验 — 检查游戏文件是否被修改
```

**绕过思路：**
```
1. 隐藏进程 — 驱动级进程隐藏（DKOM）
2. 隐藏模块 — 手动映射 DLL（反射式注入）
3. 绕过内存扫描 — 使用硬件断点代替软件修改
4. 绕过 API 监控 — 使用原生 API（ntdll 直接调用）
5. 绕过行为分析 — 加入随机延迟和人类行为模拟
6. 绕过驱动检测 — 使用已签名的合法驱动
7. 绕过完整性校验 — 内存补丁代替文件修改
```

### 逆向工程工具链

| 工具 | 用途 | 平台 |
|------|------|------|
| **Ghidra** | 静态反编译（免费） | 全平台 |
| **IDA Pro** | 静态反编译（商业） | 全平台 |
| **x64dbg** | 动态调试 | Windows |
| **Cheat Engine** | 内存扫描和修改 | Windows |
| **Process Hacker** | 进程分析 | Windows |
| **Frida** | 动态插桩 | 全平台 |
| **Binary Ninja** | 反编译 | 全平台 |
| **GDB** | 动态调试 | Linux |
| **Wireshark** | 网络抓包 | 全平台 |
| **PCILeech** | DMA 硬件读写 | 硬件 |
| **ImGui** | 覆盖层 UI | C++ |

### 最新技术（2025-2026）

**DMA 硬件级内存读写：**
```
原理：通过 PCIe 接口直接读取 GPU/内存，绕过所有软件层检测
工具：PCILeech、FPGA 自定义设备
优势：反外挂完全无法检测（硬件层面）
缺点：需要额外硬件（~$300-500）
```

**虚拟化层攻击（Hypervisor）：**
```
原理：用 VT-x/EPT 在 Ring -1 层拦截游戏，反外挂看不到
技术：EPT Hook、VMExit 拦截、内存隐藏
优势：比内核驱动更隐蔽
缺点：开发难度极高，需要深入理解 CPU 虚拟化
```

**直接系统调用（Direct Syscalls）：**
```
原理：绕过 ntdll.dll，直接调用内核系统调用
技术：手动构造 syscall 指令、SSN 解析、栈伪造
优势：反外挂无法通过 API 监控检测
工具：SysWhispers、HellsGate、RecycledGate
```

**内核回调解除（Callback Unlinking）：**
```
原理：断开反外挂注册的内核回调函数
技术：PsSetCreateProcessNotifyoutine 回调数组解除
      ObRegisterCallbacks 回调解除
      驱动模块隐藏（DKOM）
```

**硬件指纹伪装（HWID Spoof）：**
```
原理：修改机器码让反外挂无法追踪硬件
项目：https://github.com/RejiDev/game-hacking-guidelines/blob/master/techniques/hwid.md
内容：主板序列号、硬盘序列号、MAC地址、CPU ID、GPU ID、TPM
```

**Windows 安全绕过：**
```
VBS (Virtualization Based Security) — 虚拟化安全
HVCI (Hypervisor-protected Code Integrity) — 代码完整性保护
CET (Control-flow Enforcement Technology) — 控制流保护
ETW (Event Tracing for Windows) — 事件追踪
```

### 项目开发工作流（8 阶段）

```
阶段 0: 侦察 — 目标分析、反外挂识别、环境搭建
阶段 1: 静态分析 — 二进制逆向、偏移提取
阶段 2: 动态分析 — 实时内存验证（只读）
阶段 3: 概念验证 — 最小渲染、首次写入
阶段 4: 核心构建 — 完整功能实现
阶段 5: 加固 — 检测规避、发布准备
阶段 6: 测试 — 多会话验证
阶段 7: 维护 — 补丁更新、持续维护
```

### 实战项目参考

**GitHub 开源项目：**
- **libmem** — 游戏黑客库（1.2k stars）https://github.com/rdbo/libmem
- **game-hacking-guidelines** — 最全游戏外挂参考指南 https://github.com/RejiDev/game-hacking-guidelines
- **Cat-Driver** — 内核驱动模板 https://github.com/vic4key/Cat-Driver
- **Windows_Kernel_Based_GAMEHACKING** — 内核驱动游戏外挂教程 https://github.com/lastime1650/Windows_Kernel_Based_GAMEHACKING_Season_2
- **FullKernelCheat** — 纯内核驱动外挂示例 https://github.com/DeiVid-12/FullKernelCheat
- **AssaultCube-Multihack** — libmem 实战示例 https://github.com/rdbo/AssaultCube-Multihack
- **DX11-BaseHook** — DirectX 11 Hook 基础 https://github.com/rdbo/DX11-BaseHook
- **X-Inject** — DLL 注入框架 https://github.com/rdbo/x-inject
- **Interception** — 内核级输入驱动 https://github.com/oblitum/Interception

## 推荐资源

详见 reference 文档：

- **开源项目与工具** → `references/resources.md`
- **反外挂系统分析** → `references/anti-cheat.md`
- **游戏引擎逆向** → `references/game-engines.md`
- **DLL 注入** → `references/dll-injection.md`
- **Hook 技术** → `references/hook-techniques.md`
- **libmem 库** → `references/libmem-guide.md`
- **C++ 游戏开发** → `references/cpp-game-dev.md`


======================================================================
# 参考文档 (References)
======================================================================


## advanced-techniques

# 最新逆向技术详解（2025-2026）

## DMA 硬件级内存读写

### 原理
通过 PCIe 接口直接读取系统内存，完全绕过操作系统和反外挂。

### 工具
- **PCILeech** — 开源 DMA 工具 https://github.com/ufrisk/pcileech
- **FPGA 自定义设备** — 完全定制化
- **硬件成本** — $300-500

### 优势
- 反外挂完全无法检测（硬件层面）
- 可以读取受保护的内存区域
- 不触发任何软件级监控

### 代码示例（PCILeech API）
```c
#include <pcileech.h>

// 读取游戏内存
uint64_t game_base = 0x7FF612340000;
uint32_t health = 0;
pcileech_memread(game_base + 0x1A3B5C, &health, sizeof(health));
```

## 虚拟化层攻击（Hypervisor）

### 原理
利用 CPU 的 VT-x 虚拟化技术，在 Ring -1 层（比内核更高权限）拦截游戏。

### EPT Hook
```
1. 创建虚拟机，将游戏运行在 VMX non-root 模式
2. 设置 EPT（Extended Page Table）映射
3. 当游戏访问被 Hook 的页面时，触发 VMExit
4. 在 VMExit 处理中执行自定义逻辑
5. 返回游戏继续执行
```

### 优势
- 比内核驱动更隐蔽（在驱动之上）
- 可以拦截任何内存访问
- 反外挂无法检测（需要同级权限才能发现）

### 参考项目
- **HyperBone** — 虚拟化框架
- **SimpleSvm** — AMD SVM 示例
- **hvpp** — 轻量级 hypervisor

## 直接系统调用（Direct Syscalls）

### 原理
Windows API 调用链：应用程序 → ntdll.dll → 内核
反外挂监控 ntdll.dll 的调用。

直接系统调用跳过 ntdll.dll，直接调用内核。

### 实现方式
```c
// 传统方式（被监控）
NtReadVirtualMemory(hProcess, addr, buf, size, NULL);

// 直接系统调用（不被监控）
__asm__ __volatile__(
    "mov rax, 0x3F\n"      // NtReadVirtualMemory 的系统调用号
    "mov rcx, hProcess\n"
    "mov rdx, addr\n"
    "mov r8, buf\n"
    "mov r9, size\n"
    "syscall\n"
);
```

### 工具
- **SysWhispers** — 自动生成系统调用代码 https://github.com/jthuraisamy/SysWhispers
- **HellsGate** — 运行时解析系统调用号
- **RecycledGate** — 从 ntdll 中复用系统调用指令

### 栈伪造（Stack Spoofing）
```
问题：反外挂检查调用栈，直接 syscall 的调用栈不正常
解决：伪造一个合法的调用栈，看起来像是正常 API 调用
工具：SilentMoonwalk、Stack Spoofing PoC
```

## 内核回调解除

### 原理
反外挂通过注册内核回调来监控系统事件：
- 进程创建/销毁
- 模块加载
- 对象句柄操作

解除这些回调可以绕过监控。

### 进程回调解除
```c
// 反外挂注册的回调
PsSetCreateProcessNotifyRoutine(callback, TRUE);

// 解除回调
// 1. 找到回调数组地址
// 2. 遍历数组，找到目标回调
// 3. 将其从数组中移除
PVOID* callback_array = GetCallbackArrayAddress();
for (int i = 0; i < MAX_CALLBACKS; i++) {
    if (callback_array[i] == target_callback) {
        callback_array[i] = NULL;
    }
}
```

### ObRegisterCallbacks 解除
```
反外挂用 ObRegisterCallbacks 监控句柄操作
解除方法：找到回调链表，断开目标节点
```

## 硬件指纹伪装（HWID Spoof）

### 检测项
| 项目 | 修改方式 |
|------|---------|
| 主板序列号 | 注册表修改 |
| 硬盘序列号 | VolumeID 工具 |
| MAC 地址 | 注册表修改 |
| CPU ID | 硬件级，不可修改 |
| GPU ID | 硬件级，不可修改 |
| TPM | 可以清除/重置 |
| Windows GUID | 注册表修改 |
| 显示器 EDID | 可修改 |

### 参考
https://github.com/RejiDev/game-hacking-guidelines/blob/master/techniques/hwid.md

## Windows 安全特性绕过

### VBS（Virtualization Based Security）
```
Windows 虚拟化安全，将关键安全功能放在隔离的虚拟机中
绕过方法：禁用 VBS、利用漏洞突破虚拟化边界
```

### HVCI（Hypervisor-protected Code Integrity）
```
超级管理程序保护的代码完整性
确保只有经过签名的代码才能在内核中执行
绕过方法：利用已签名的合法驱动、BYOVD（自带漏洞驱动）
```

### CET（Control-flow Enforcement Technology）
```
Intel 的控制流保护技术
防止 ROP/JOP 攻击
绕过方法：利用未启用 CET 的代码路径
```

### ETW（Event Tracing for Windows）
```
Windows 事件追踪，反用挂用它监控 API 调用
绕过方法：修补 ETW 函数、修改 ETW Provider 注册
```

## 开发工作流（8 阶段）

```
阶段 0: 侦察
  - 目标分析（引擎、反外挂、网络架构）
  - 环境搭建（虚拟机、调试器、工具链）

阶段 1: 静态分析
  - 二进制逆向（IDA/Ghidra）
  - 偏移提取（关键数据结构、函数地址）

阶段 2: 动态分析
  - 实时内存验证（只读，不修改）
  - 函数调用跟踪

阶段 3: 概念验证
  - 最小渲染（ESP 框架）
  - 首次内存写入

阶段 4: 核心构建
  - 完整功能实现
  - 性能优化

阶段 5: 加固
  - 检测规避
  - 反调试保护
  - 代码混淆

阶段 6: 测试
  - 多会话验证
  - 反外挂兼容性测试

阶段 7: 维护
  - 游戏更新适配
  - 偏移更新
  - 用户反馈处理
```

## 参考资源

- **game-hacking-guidelines** — 最全参考 https://github.com/RejiDev/game-hacking-guidelines
- **Cat-Driver** — 内核驱动模板 https://github.com/vic4key/Cat-Driver
- **PCILeech** — DMA 工具 https://github.com/ufrisk/pcileech
- **SysWhispers** — 直接系统调用 https://github.com/jthuraisamy/SysWhispers
- **libmem** — 游戏黑客库 https://github.com/rdbo/libmem
- **Interception** — 内核输入驱动 https://github.com/oblitum/Interception



## anti-cheat

# 反外挂系统分析 (Anti-Cheat Systems)

## 目录

1. [反外挂概述](#反外挂概述)
2. [BattlEye](#battleye)
3. [Easy Anti-Cheat (EAC)](#easy-anti-cheat-eac)
4. [Vanguard](#vanguard)
5. [VAC (Valve Anti-Cheat)](#vac-valve-anti-cheat)
6. [nProtect GameGuard](#nprotect-gameguard)
7. [腾讯 ACE / TP](#腾讯-ace--tp)
8. [反外挂通用检测原理](#反外挂通用检测原理)
9. [对抗思路（安全研究）](#对抗思路安全研究)

---

## 反外挂概述

反外挂系统是游戏安全的第一道防线，主要分为三个层次：

```
┌─────────────────────────────────────────┐
│          云端检测 (Cloud-side)           │
│   - 行为分析、机器学习、举报系统          │
├─────────────────────────────────────────┤
│          用户态检测 (User-mode)          │
│   - 进程扫描、内存校验、API Hook 检测     │
├─────────────────────────────────────────┤
│          内核态检测 (Kernel-mode)        │
│   - 驱动保护、回调监控、完整性校验        │
└─────────────────────────────────────────┘
```

### 检测分类

| 检测类型 | 方法 | 示例 |
|----------|------|------|
| 签名检测 | 扫描已知外挂的特征码 | VAC, ACE |
| 内存完整性 | 校验游戏内存是否被修改 | BattlEye, EAC |
| 进程检测 | 扫描可疑进程/模块 | GameGuard, TP |
| 驱动检测 | 检测未签名/可疑驱动 | Vanguard, ACE |
| 调试器检测 | 检测调试器存在 | 所有反外挂 |
| 行为分析 | 分析玩家操作模式 | 云端系统 |
| Hook 检测 | 检测 API Hook | EAC, BattlEye |
| 代码完整性 | 校验代码段 CRC/Hash | VAC, ACE |

---

## BattlEye

### 基本信息

- **开发商**: BattlEye Innovations (德国)
- **使用游戏**: PUBG, Arma 3, Rainbow Six Siege, DayZ, Escape from Tarkov
- **架构**: 内核驱动 + 用户态服务

### 检测机制

```
1. 内核驱动 (BEDaisy.sys):
   - 拦截内核回调（进程创建/模块加载）
   - 检测可疑驱动加载
   - 监控内核对象修改
   - 扫描隐藏进程/模块

2. 用户态服务 (BEService.exe):
   - 扫描游戏进程内存
   - 检测 DLL 注入
   - 检测调试器（硬件断点、调试端口）
   - 扫描已知外挂特征码
   - 校验游戏文件完整性

3. 游戏内嵌:
   - Lua 脚本检测
   - 游戏逻辑校验
   - 截图功能（用于举报分析）
```

### 关键检测点

- `NtQueryInformationProcess` — 调试端口检测
- `NtQuerySystemInformation` — 进程/模块枚举
- 驱动对象遍历 — 检测可疑驱动
- 内存页属性扫描 — 检测 RWX 页
- 导入表完整性 — 检测 IAT Hook

---

## Easy Anti-Cheat (EAC)

### 基本信息

- **开发商**: Epic Games
- **使用游戏**: Fortnite, Apex Legends, Rust, Fall Guys
- **架构**: 内核驱动 + 用户态 + 云端

### 检测机制

```
1. 内核驱动 (EasyAntiCheat.sys):
   - 进程/线程创建回调
   - 模块加载回调
   - 注册表过滤
   - 文件系统过滤
   - 网络过滤

2. 用户态 (EasyAntiCheat.exe):
   - 完整性校验（游戏文件 + 内存）
   - 调试器检测（多种方法）
   - 注入检测（DLL/SO 注入）
   - 模拟器检测
   - 沙箱检测

3. 云端分析:
   - 行为模式分析
   - 统计异常检测
   - 机器学习模型
```

### 特殊检测

- Hyperion 保护引擎（EAC 的核心组件）
- 基于硬件的检测（TPM, UEFI 安全启动）
- 运行时代码混淆
- 反调试器的多层嵌套

---

## Vanguard

### 基本信息

- **开发商**: Riot Games
- **使用游戏**: Valorant, League of Legends (部分地区)
- **架构**: 内核驱动（开机启动）

### 检测机制

```
Vanguard 的独特之处: 开机即启动内核驱动

1. 内核驱动 (vgk.sys):
   - 系统启动时加载（早于游戏）
   - 拦截所有驱动加载（黑名单机制）
   - 监控调试器注册
   - 检测内核调试
   - 阻止可疑进程运行

2. 用户态:
   - 游戏运行时的内存保护
   - 完整性校验
   - 行为监控

3. 云端:
   - 硬件 ID 封禁
   - 行为分析
   - 机器学习
```

### 争议点

- 开机启动引发隐私争议
- 可能阻止合法软件运行
- 内核级权限过高

---

## VAC (Valve Anti-Cheat)

### 基本信息

- **开发商**: Valve
- **使用游戏**: CS2, Dota 2, TF2, 所有 Steam 游戏
- **架构**: 纯用户态 + 云端

### 检测机制

```
VAC 相对"温和"，不使用内核驱动:

1. 签名检测:
   - 维护已知外挂的签名数据库
   - 扫描游戏进程内存中的特征码
   - 定期更新签名库

2. 代码完整性:
   - 校验游戏模块的完整性
   - 检测代码段修改

3. Steam 信任系统 (Trust Factor):
   - 基于玩家行为的信任评分
   - 低信任玩家匹配在一起
   - 不直接封禁，而是隔离

4. Overwatch 系统:
   - 玩家举报 → 高信誉玩家审核
   - 人工判定是否作弊
```

### 特点

- 延迟封禁（收集证据后批量封禁）
- 不实时阻止外挂运行
- 依赖云端分析

---

## nProtect GameGuard

### 基本信息

- **开发商**: INCA Internet (韩国)
- **使用游戏**: 韩国网游 (MapleStory, Black Desert, Lineage)
- **架构**: 内核驱动

### 检测机制

```
1. 内核驱动:
   - 拦截系统调用
   - 检测调试器
   - 阻止内存修改工具
   - 进程保护

2. 用户态:
   - 扫描已知外挂
   - 检测模拟器
   - 完整性校验
```

---

## 腾讯 ACE / TP

### 基本信息

- **开发商**: 腾讯安全
- **使用游戏**: 和平精英, 英雄联盟, 穿越火线, DNF 等
- **架构**: 内核驱动 + 用户态 + 云端

### 检测机制

```
1. 内核驱动 (TesMon.sys / ACE-*):
   - 进程/线程监控
   - 模块加载拦截
   - 内存保护
   - 驱动黑名单
   - 注册表/文件过滤

2. 用户态:
   - 特征码扫描
   - 调试器检测（多种方法）
   - 注入检测
   - 模拟器检测
   - 完整性校验
   - 行为分析

3. 云端:
   - 机器学习模型
   - 行为画像
   - 硬件指纹
   - 实时分析
```

### 特殊机制

- 游戏内举报 + AI 审核
- 视频回放分析
- 硬件封禁（主板/硬盘/网卡）
- 手游端: 设备指纹 + 行为分析

---

## 反外挂通用检测原理

### 调试器检测

```c
// 1. IsDebuggerPresent
if (IsDebuggerPresent()) { /* 被调试 */ }

// 2. PEB.BeingDebugged
PEB* peb = NtCurrentTeb()->ProcessEnvironmentBlock;
if (peb->BeingDebugged) { /* 被调试 */ }

// 3. NtQueryInformationProcess
DWORD debugPort = 0;
NtQueryInformationProcess(hProc, ProcessDebugPort, &debugPort, sizeof(debugPort), NULL);
if (debugPort != 0) { /* 被调试 */ }

// 4. 时间检测
DWORD start = GetTickCount();
// ... 一些操作 ...
DWORD elapsed = GetTickCount() - start;
if (elapsed > threshold) { /* 单步调试导致时间异常 */ }

// 5. 硬件断点检测
CONTEXT ctx = {};
ctx.ContextFlags = CONTEXT_DEBUG_REGISTERS;
GetThreadContext(hThread, &ctx);
if (ctx.Dr0 || ctx.Dr1 || ctx.Dr2 || ctx.Dr3) { /* 有硬件断点 */ }

// 6. INT 2D
__try {
    __int2d();
} __except (EXCEPTION_EXECUTE_HANDLER) {
    // 正常情况下会触发异常
    // 如果被调试器捕获，说明在被调试
}
```

### 注入检测

```
1. 模块枚举 — 遍历加载的 DLL，检测不在白名单中的
2. 内存扫描 — 搜索可疑的 JMP/CALL 指令（Inline Hook 特征）
3. 导入表校验 — 检查 IAT 是否被修改
4. 代码段校验 — CRC/Hash 检查代码段完整性
5. 线程起始地址 — 检测非正常起始地址的线程
```

### 驱动检测

```
1. 驱动对象枚举 — 遍历内核驱动链表
2. 驱动签名验证 — 检查驱动是否有有效签名
3. 回调函数检测 — 检查系统回调是否被注册
4. SSDT 检测 — 检查系统服务描述表是否被 Hook
5. 内核内存扫描 — 搜索内核空间的可疑代码
```

---

## 对抗思路（安全研究）

### 分层对抗模型

```
检测层级          对抗方法                    难度
──────────────────────────────────────────────
签名检测      ←  代码混淆/加密/变异          低
内存完整性    ←  驱动级读写/硬件断点          中
进程检测      ←  进程隐藏/模块隐藏           中
驱动检测      ←  自签名驱动/驱动漏洞利用      高
行为分析      ←  人类化操作/随机延迟          中
云端检测      ←  难以对抗（数据在服务器端）    极高
```

### 研究方向

1. **反调试绕过研究** — ScyllaHide, HyperHide 等工具的原理
2. **内核保护分析** — 分析反外挂驱动的保护机制
3. **完整性校验绕过** — 理解 CRC/Hash 校验的实现和绕过
4. **行为模拟** — 如何让自动化操作看起来像人类
5. **检测原理分析** — 理解反外挂的检测逻辑以改进防御

### 学习建议

```
入门: 分析 VAC（纯用户态，相对简单）
进阶: 分析 GameGuard（内核驱动，韩国游戏常用）
高级: 分析 EAC/BattlEye（多层保护）
挑战: 分析 Vanguard（开机启动，最高安全级别）
```



## automation

# 自动化脚本详解 (Automation)

## 目录

1. [自动化概述](#自动化概述)
2. [模拟输入](#模拟输入)
3. [图像识别](#图像识别)
4. [OCR 文字识别](#ocr-文字识别)
5. [坐标系与窗口适配](#坐标系与窗口适配)
6. [AutoHotKey 脚本](#autohotkey-脚本)
7. [实战案例](#实战案例)

---

## 自动化概述

游戏自动化是通过脚本模拟玩家操作，实现自动挂机、刷副本、日常任务等功能。

### 技术路线

| 方式 | 原理 | 适用场景 |
|------|------|----------|
| 键鼠模拟 | 模拟鼠标键盘输入 | 简单重复操作 |
| 图像识别 | 截图 + 模板匹配 | 需要判断画面内容 |
| 内存读写 | 直接读取游戏数据 | 数据精确获取 |
| 协议模拟 | 直接发送网络包 | 无需游戏客户端 |

### 开发流程

```
1. 分析操作流程 → 分解为步骤
2. 确定触发条件 → 何时执行什么
3. 选择识别方式 → 图像/内存/协议
4. 编写脚本 → 实现自动化逻辑
5. 测试优化 → 稳定性和效率
```

---

## 模拟输入

### Windows API

```c
#include <windows.h>

// 模拟鼠标
void mouse_move(int x, int y) {
    SetCursorPos(x, y);
}

void mouse_click(int x, int y) {
    SetCursorPos(x, y);
    mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0);
    Sleep(50);
    mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0);
}

void mouse_right_click(int x, int y) {
    SetCursorPos(x, y);
    mouse_event(MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0);
    Sleep(50);
    mouse_event(MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0);
}

// 模拟键盘
void key_press(WORD vk) {
    keybd_event(vk, 0, 0, 0);
    Sleep(50);
    keybd_event(vk, 0, KEYEVENTF_KEYUP, 0);
}

void key_press_combo(WORD vk1, WORD vk2) {
    keybd_event(vk1, 0, 0, 0);
    keybd_event(vk2, 0, 0, 0);
    Sleep(50);
    keybd_event(vk2, 0, KEYEVENTF_KEYUP, 0);
    keybd_event(vk1, 0, KEYEVENTF_KEYUP, 0);
}

// SendInput 方式（更现代）
void send_mouse_click(int x, int y) {
    INPUT input = {};
    input.type = INPUT_MOUSE;
    
    // 移动
    input.mi.dx = x * (65535 / GetSystemMetrics(SM_CXSCREEN));
    input.mi.dy = y * (65535 / GetSystemMetrics(SM_CYSCREEN));
    input.mi.dwFlags = MOUSEEVENTF_ABSOLUTE | MOUSEEVENTF_MOVE;
    SendInput(1, &input, sizeof(INPUT));
    
    // 点击
    input.mi.dwFlags = MOUSEEVENTF_LEFTDOWN;
    SendInput(1, &input, sizeof(INPUT));
    
    input.mi.dwFlags = MOUSEEVENTF_LEFTUP;
    SendInput(1, &input, sizeof(INPUT));
}
```

### Python 实现

```python
import pyautogui
import time

# 安全设置
pyautogui.FAILSAFE = True  # 鼠标移到左上角触发异常
pyautogui.PAUSE = 0.1       # 每次操作间隔

# 鼠标操作
pyautogui.moveTo(100, 200)          # 移动到坐标
pyautogui.click(100, 200)           # 点击
pyautogui.doubleClick(100, 200)     # 双击
pyautogui.rightClick(100, 200)      # 右键
pyautogui.drag(100, 0, duration=0.5)  # 拖拽

# 键盘操作
pyautogui.press('space')            # 按键
pyautogui.hotkey('ctrl', 'c')       # 组合键
pyautogui.typewrite('hello', interval=0.05)  # 输入文字

# 相对移动
pyautogui.moveRel(100, 0)  # 相对移动
```

### 后台模拟（发送到窗口句柄）

```python
import win32api
import win32gui
import win32con

def background_click(hwnd, x, y):
    """后台点击（不干扰前台操作）"""
    lparam = win32api.MAKELONG(x, y)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, lparam)
    time.sleep(0.05)
    win32gui.PostMessage(hwnd, win32con.WM_LBUTTONUP, 0, lparam)

def background_key(hwnd, vk):
    """后台按键"""
    win32gui.PostMessage(hwnd, win32con.WM_KEYDOWN, vk, 0)
    time.sleep(0.05)
    win32gui.PostMessage(hwnd, win32con.WM_KEYUP, vk, 0)

# 获取窗口句柄
hwnd = win32gui.FindWindow(None, "游戏窗口标题")
if hwnd:
    background_click(hwnd, 100, 200)
    background_key(hwnd, win32con.VK_SPACE)
```

---

## 图像识别

### OpenCV 模板匹配

```python
import cv2
import numpy as np
from PIL import ImageGrab

def screenshot(region=None):
    """截取屏幕"""
    img = ImageGrab.grab(bbox=region)
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

def find_template(template_path, region=None, threshold=0.8):
    """在屏幕上查找模板图像"""
    screen = screenshot(region)
    template = cv2.imread(template_path)
    
    result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
    
    if max_val >= threshold:
        # 计算中心点
        h, w = template.shape[:2]
        center_x = max_loc[0] + w // 2
        center_y = max_loc[1] + h // 2
        
        # 如果指定了区域，加上区域偏移
        if region:
            center_x += region[0]
            center_y += region[1]
        
        return (center_x, center_y, max_val)
    
    return None

def find_all_templates(template_path, region=None, threshold=0.8):
    """查找所有匹配位置"""
    screen = screenshot(region)
    template = cv2.imread(template_path)
    
    result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
    locations = np.where(result >= threshold)
    
    h, w = template.shape[:2]
    points = []
    for pt in zip(*locations[::-1]):
        center_x = pt[0] + w // 2
        center_y = pt[1] + h // 2
        if region:
            center_x += region[0]
            center_y += region[1]
        points.append((center_x, center_y))
    
    # 去重（相近的点合并）
    return merge_nearby_points(points, distance=10)

def merge_nearby_points(points, distance=10):
    """合并相近的点"""
    merged = []
    used = [False] * len(points)
    
    for i, p1 in enumerate(points):
        if used[i]:
            continue
        cluster = [p1]
        for j, p2 in enumerate(points):
            if i != j and not used[j]:
                if abs(p1[0]-p2[0]) < distance and abs(p1[1]-p2[1]) < distance:
                    cluster.append(p2)
                    used[j] = True
        
        # 取平均值
        avg_x = sum(p[0] for p in cluster) // len(cluster)
        avg_y = sum(p[1] for p in cluster) // len(cluster)
        merged.append((avg_x, avg_y))
        used[i] = True
    
    return merged
```

### 颜色识别

```python
import cv2
import numpy as np

def find_color(region, target_color, tolerance=20):
    """在指定区域查找目标颜色"""
    screen = screenshot(region)
    
    # 转换颜色空间
    target_bgr = target_color[::-1]  # RGB -> BGR
    
    # 创建颜色范围
    lower = np.array([max(0, c - tolerance) for c in target_bgr])
    upper = np.array([min(255, c + tolerance) for c in target_bgr])
    
    # 创建掩码
    mask = cv2.inRange(screen, lower, upper)
    
    # 查找匹配的像素
    locations = np.where(mask > 0)
    if len(locations[0]) > 0:
        # 返回第一个匹配位置
        y, x = locations[0][0], locations[1][0]
        return (x + region[0], y + region[1])
    
    return None

def find_color_bar(region, bar_color, bg_color):
    """识别进度条（血条、蓝条等）"""
    screen = screenshot(region)
    
    # 查找进度条区域
    bar_mask = cv2.inRange(screen, 
                           np.array(bar_color[::-1]) - 20,
                           np.array(bar_color[::-1]) + 20)
    
    # 计算填充比例
    bar_pixels = np.count_nonzero(bar_mask)
    total_width = region[2] - region[0]
    
    # 按列统计
    col_counts = np.count_nonzero(bar_mask, axis=0)
    filled_width = np.count_nonzero(col_counts)
    
    percentage = filled_width / total_width * 100
    return percentage
```

### 特征点匹配

```python
import cv2

def feature_match(img1_path, img2_path, min_match_count=10):
    """特征点匹配（适用于缩放、旋转场景）"""
    img1 = cv2.imread(img1_path, cv2.IMREAD_GRAYSCALE)
    img2 = cv2.imread(img2_path, cv2.IMREAD_GRAYSCALE)
    
    # SIFT 特征检测
    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(img1, None)
    kp2, des2 = sift.detectAndCompute(img2, None)
    
    # FLANN 匹配
    FLANN_INDEX_KDTREE = 1
    index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
    search_params = dict(checks=50)
    flann = cv2.FlannBasedMatcher(index_params, search_params)
    matches = flann.knnMatch(des1, des2, k=2)
    
    # 筛选好的匹配
    good_matches = []
    for m, n in matches:
        if m.distance < 0.7 * n.distance:
            good_matches.append(m)
    
    if len(good_matches) >= min_match_count:
        # 计算变换矩阵
        src_pts = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)
        M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
        return M
    
    return None
```

---

## OCR 文字识别

### Tesseract OCR

```python
import pytesseract
from PIL import Image

# 设置 Tesseract 路径
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def ocr_region(region, lang='chi_sim+eng'):
    """识别屏幕区域的文字"""
    img = ImageGrab.grab(bbox=region)
    text = pytesseract.image_to_string(img, lang=lang)
    return text.strip()

def ocr_number(region):
    """识别数字"""
    img = ImageGrab.grab(bbox=region)
    # 预处理：灰度化 + 二值化
    img = img.convert('L')
    img = img.point(lambda x: 0 if x < 128 else 255)
    
    text = pytesseract.image_to_string(img, config='--psm 7 digits')
    # 提取数字
    numbers = ''.join(c for c in text if c.isdigit())
    return int(numbers) if numbers else None
```

### PaddleOCR（中文推荐）

```python
from paddleocr import PaddleOCR

ocr = PaddleOCR(use_angle_cls=True, lang='ch')

def ocr_screen(region=None):
    """使用 PaddleOCR 识别屏幕文字"""
    img = ImageGrab.grab(bbox=region)
    img_path = '/tmp/screenshot.png'
    img.save(img_path)
    
    result = ocr.ocr(img_path, cls=True)
    
    texts = []
    for line in result[0]:
        box, (text, confidence) = line
        texts.append({
            'text': text,
            'confidence': confidence,
            'position': box
        })
    
    return texts
```

### EasyOCR

```python
import easyocr

reader = easyocr.Reader(['ch_sim', 'en'])

def ocr_image(image_path):
    """识别图片文字"""
    results = reader.readtext(image_path)
    for (bbox, text, prob) in results:
        print(f"[{prob:.2f}] {text}")
    return results
```

---

## 坐标系与窗口适配

### 窗口坐标系

```python
import win32gui

def get_window_rect(hwnd):
    """获取窗口矩形"""
    rect = win32gui.GetWindowRect(hwnd)
    return {
        'left': rect[0],
        'top': rect[1],
        'right': rect[2],
        'bottom': rect[3],
        'width': rect[2] - rect[0],
        'height': rect[3] - rect[1]
    }

def get_client_rect(hwnd):
    """获取客户区矩形（不含标题栏和边框）"""
    rect = win32gui.GetClientRect(hwnd)
    point = win32gui.ClientToScreen(hwnd, (0, 0))
    return {
        'left': point[0],
        'top': point[1],
        'right': point[0] + rect[2],
        'bottom': point[1] + rect[3],
        'width': rect[2],
        'height': rect[3]
    }

def screen_to_client(hwnd, x, y):
    """屏幕坐标转客户区坐标"""
    point = win32gui.ScreenToClient(hwnd, (x, y))
    return point

def client_to_screen(hwnd, x, y):
    """客户区坐标转屏幕坐标"""
    point = win32gui.ClientToScreen(hwnd, (x, y))
    return point
```

### DPI 适配

```python
import ctypes

def get_dpi_scale():
    """获取 DPI 缩放比例"""
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
    hdc = ctypes.windll.user32.GetDC(0)
    dpi = ctypes.windll.gdi32.GetDeviceCaps(hdc, 88)  # LOGPIXELSX
    ctypes.windll.user32.ReleaseDC(0, hdc)
    return dpi / 96.0

def scale_coord(x, y):
    """根据 DPI 缩放坐标"""
    scale = get_dpi_scale()
    return (int(x * scale), int(y * scale))
```

### 分辨率适配

```python
def relative_coord(x, y, ref_width=1920, ref_height=1080):
    """将坐标转换为相对坐标（基于参考分辨率）"""
    screen_width = win32api.GetSystemMetrics(0)
    screen_height = win32api.GetSystemMetrics(1)
    
    rel_x = int(x * screen_width / ref_width)
    rel_y = int(y * screen_height / ref_height)
    return (rel_x, rel_y)
```

---

## AutoHotKey 脚本

### 基础语法

```ahk
; 热键定义
F1::  ; 按 F1 触发
    Click, 100, 200  ; 点击坐标
    Sleep, 100
    Send, {Space}    ; 按空格
return

; 循环挂机
F2::
    Loop {
        Click, 500, 300
        Sleep, 1000
        Click, 600, 400
        Sleep, 1000
        if (GetKeyState("F3", "P"))  ; 按 F3 停止
            break
    }
return

; 图像查找点击
F3::
    ImageSearch, FoundX, FoundY, 0, 0, A_ScreenWidth, A_ScreenHeight, button.png
    if (ErrorLevel = 0) {
        Click, %FoundX%, %FoundY%
    }
return
```

### 高级功能

```ahk
; 像素颜色检测
F4::
    PixelGetColor, color, 100, 200, RGB
    if (color = 0xFF0000) {
        MsgBox, 发现红色！
    }
return

; 窗口操作
F5::
    WinActivate, 游戏窗口标题
    WinWaitActive, 游戏窗口标题
    Click, 100, 200
return

; 后台操作（不激活窗口）
F6::
    ControlClick, x100 y200, 游戏窗口标题
return
```

---

## 实战案例

### 案例：自动刷副本脚本

```python
import time
import pyautogui

class AutoDungeon:
    """自动刷副本"""
    
    def __init__(self):
        self.running = False
        self.dungeon_count = 0
    
    def find_and_click(self, template, timeout=10):
        """查找并点击模板"""
        start = time.time()
        while time.time() - start < timeout:
            pos = find_template(template)
            if pos:
                pyautogui.click(pos[0], pos[1])
                return True
            time.sleep(0.5)
        return False
    
    def enter_dungeon(self):
        """进入副本"""
        # 点击副本入口
        if not self.find_and_click('dungeon_entrance.png'):
            return False
        
        time.sleep(1)
        
        # 点击确认
        if not self.find_and_click('confirm.png'):
            return False
        
        time.sleep(3)  # 等待加载
        return True
    
    def auto_battle(self):
        """自动战斗"""
        # 点击自动战斗按钮
        self.find_and_click('auto_battle.png')
        
        # 等待战斗结束
        while True:
            # 检测战斗结束标志
            if find_template('battle_victory.png'):
                print("战斗胜利！")
                break
            if find_template('battle_defeat.png'):
                print("战斗失败！")
                break
            time.sleep(1)
        
        # 点击领取奖励
        time.sleep(1)
        self.find_and_click('claim_reward.png')
    
    def run(self, target_count=10):
        """运行自动刷副本"""
        self.running = True
        
        while self.running and self.dungeon_count < target_count:
            print(f"开始第 {self.dungeon_count + 1} 次副本...")
            
            if not self.enter_dungeon():
                print("进入副本失败，重试...")
                time.sleep(5)
                continue
            
            self.auto_battle()
            self.dungeon_count += 1
            
            print(f"完成！已刷 {self.dungeon_count} 次")
            time.sleep(2)
        
        self.running = False

# 使用
bot = AutoDungeon()
bot.run(target_count=10)
```

### 案例：自动日常任务

```python
class DailyTask:
    """自动日常任务"""
    
    def __init__(self):
        self.tasks = [
            ('签到', self.daily_sign_in),
            ('领取体力', self.claim_stamina),
            ('竞技场', self.arena_battle),
            ('公会捐献', self.guild_donate),
            ('领取邮件', self.claim_mail),
        ]
    
    def daily_sign_in(self):
        """每日签到"""
        self.find_and_click('sign_in_btn.png')
        time.sleep(1)
        self.find_and_click('claim_sign_in.png')
    
    def claim_stamina(self):
        """领取体力"""
        self.find_and_click('stamina_icon.png')
        time.sleep(1)
        self.find_and_click('claim_stamina_btn.png')
    
    def run_all(self):
        """执行所有日常任务"""
        for name, func in self.tasks:
            print(f"执行任务: {name}")
            try:
                func()
                print(f"  {name} 完成")
            except Exception as e:
                print(f"  {name} 失败: {e}")
            time.sleep(2)
        
        print("所有日常任务完成！")
```

### 案例：颜色识别血量监控

```python
def monitor_health():
    """监控血量并自动回血"""
    # 血条区域 (x, y, width, height)
    health_bar_region = (100, 50, 300, 20)
    
    while True:
        # 检测血量百分比
        health_percent = find_color_bar(
            health_bar_region,
            bar_color=(255, 0, 0),  # 红色血条
            bg_color=(50, 50, 50)    # 灰色背景
        )
        
        print(f"当前血量: {health_percent:.1f}%")
        
        if health_percent < 30:
            print("血量过低，使用回血药水！")
            pyautogui.press('1')  # 按快捷键使用药水
        
        time.sleep(0.5)
```



## cpp-game-dev

# C++ 游戏外挂开发完整指南

## 概述

C++ 是游戏外挂开发的核心语言。相比 Python，C++ 的优势：
- 编译后体积小（几百KB vs 几百MB）
- 运行速度快（原生执行 vs 解释执行）
- 可以内存读写、DLL 注入、Hook（Python 做不到或很慢）
- 编译后无法反编译（保护代码）
- 可以开发内核驱动

## 环境搭建

### Visual Studio 2022+

```
1. 下载 Visual Studio Community（免费）
2. 工作负载勾选"使用 C++ 的桌面开发"
3. 安装 Windows SDK
```

### CMake

```
# Windows: 下载 cmake.org 或 VS 自带
# Linux: sudo apt install cmake
```

### 依赖库

| 库 | 用途 | 安装方式 |
|---|------|---------|
| libmem | 内存读写/Hook | vcpkg install libmem |
| DirectX SDK | 渲染 Hook | Windows SDK 自带 |
| OpenCV | 图像处理 | vcpkg install opencv |
| ONNX Runtime | AI 推理 | 下载预编译包 |
| Interception | 硬件级输入 | github.com/oblitum/Interception |

## 基础知识

### Windows API 常用函数

```cpp
// 进程操作
HANDLE OpenProcess(DWORD access, BOOL inherit, DWORD pid);
BOOL TerminateProcess(HANDLE hProcess, UINT exitCode);
DWORD GetCurrentProcessId();

// 内存操作
LPVOID VirtualAllocEx(HANDLE h, LPVOID addr, SIZE_T size, DWORD type, DWORD protect);
BOOL VirtualFreeEx(HANDLE h, LPVOID addr, SIZE_T size, DWORD type);
BOOL ReadProcessMemory(HANDLE h, LPCVOID addr, LPVOID buf, SIZE_T size, SIZE_T* read);
BOOL WriteProcessMemory(HANDLE h, LPVOID addr, LPCVOID buf, SIZE_T size, SIZE_T* written);
BOOL VirtualProtectEx(HANDLE h, LPVOID addr, SIZE_T size, DWORD newProt, DWORD* oldProt);

// 线程操作
HANDLE CreateRemoteThread(HANDLE h, LPSECURITY_ATTRIBUTES sa, SIZE_T stack,
                          LPTHREAD_START_ROUTINE func, LPVOID param, DWORD flags, DWORD* tid);
DWORD WaitForSingleObject(HANDLE h, DWORD ms);

// 模块操作
HMODULE GetModuleHandleA(LPCSTR name);
FARPROC GetProcAddress(HMODULE mod, LPCSTR name);
HMODULE LoadLibraryA(LPCSTR name);

// 输入操作
UINT SendInput(UINT count, LPINPUT inputs, int size);
BOOL SetCursorPos(int x, int y);
```

### 内存操作基础

```cpp
#include <Windows.h>
#include <iostream>

// 读取游戏内存
template<typename T>
T ReadMemory(HANDLE hProcess, uintptr_t address) {
    T value;
    ReadProcessMemory(hProcess, (LPCVOID)address, &value, sizeof(T), nullptr);
    return value;
}

// 写入游戏内存
template<typename T>
void WriteMemory(HANDLE hProcess, uintptr_t address, T value) {
    WriteProcessMemory(hProcess, (LPVOID)address, &value, sizeof(T), nullptr);
}

// 使用示例
int main() {
    DWORD pid = 12345; // 目标进程 ID
    HANDLE hProc = OpenProcess(PROCESS_ALL_ACCESS, FALSE, pid);

    uintptr_t baseAddr = 0x7FF612340000; // 模块基址
    uintptr_t healthOffset = 0x1A3B5C;   // 生命值偏移

    int health = ReadMemory<int>(hProc, baseAddr + healthOffset);
    std::cout << "Health: " << health << std::endl;

    WriteMemory<int>(hProc, baseAddr + healthOffset, 999);

    CloseHandle(hProc);
    return 0;
}
```

### 指针链追踪

```cpp
// 多级指针追踪
uintptr_t ResolvePointer(HANDLE hProc, uintptr_t base, const std::vector<uintptr_t>& offsets) {
    uintptr_t addr = base;
    for (auto offset : offsets) {
        addr = ReadMemory<uintptr_t>(hProc, addr) + offset;
    }
    return addr;
}

// 使用
uintptr_t playerBase = moduleBase + 0x1A3B5C;
std::vector<uintptr_t> offsets = {0x10, 0x20, 0x30};
uintptr_t healthAddr = ResolvePointer(hProc, playerBase, offsets);
int health = ReadMemory<int>(hProc, healthAddr);
```

## DLL 注入

### CreateRemoteThread 注入器

```cpp
#include <Windows.h>
#include <TlHelp32.h>
#include <string>

DWORD GetProcessId(const wchar_t* processName) {
    HANDLE snapshot = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0);
    PROCESSENTRY32W entry = { sizeof(entry) };

    if (Process32FirstW(snapshot, &entry)) {
        do {
            if (wcscmp(entry.szExeFile, processName) == 0) {
                CloseHandle(snapshot);
                return entry.th32ProcessID;
            }
        } while (Process32NextW(snapshot, &entry));
    }
    CloseHandle(snapshot);
    return 0;
}

bool InjectDLL(DWORD pid, const char* dllPath) {
    HANDLE hProc = OpenProcess(PROCESS_ALL_ACCESS, FALSE, pid);
    if (!hProc) return false;

    // 分配内存
    LPVOID remoteMem = VirtualAllocEx(hProc, NULL, strlen(dllPath) + 1,
                                       MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE);
    if (!remoteMem) { CloseHandle(hProc); return false; }

    // 写入 DLL 路径
    WriteProcessMemory(hProc, remoteMem, dllPath, strlen(dllPath) + 1, NULL);

    // 获取 LoadLibraryA 地址
    FARPROC loadLib = GetProcAddress(GetModuleHandleA("kernel32.dll"), "LoadLibraryA");

    // 创建远程线程
    HANDLE hThread = CreateRemoteThread(hProc, NULL, 0,
        (LPTHREAD_START_ROUTINE)loadLib, remoteMem, 0, NULL);

    if (hThread) {
        WaitForSingleObject(hThread, 5000);
        CloseHandle(hThread);
    }

    VirtualFreeEx(hProc, remoteMem, 0, MEM_RELEASE);
    CloseHandle(hProc);
    return hThread != NULL;
}

int main() {
    DWORD pid = GetProcessId(L"game.exe");
    if (pid) {
        InjectDLL(pid, "C:\\cheats\\myhack.dll");
    }
    return 0;
}
```

### 被注入的 DLL 模板

```cpp
#include <Windows.h>
#include <iostream>

// 全局变量
HANDLE g_hThread = NULL;
bool g_running = true;

// 主逻辑线程
DWORD WINAPI MainThread(LPVOID lpParam) {
    // 等待游戏模块加载
    Sleep(2000);

    // 获取模块基址
    uintptr_t baseAddr = (uintptr_t)GetModuleHandleA("game.dll");
    if (!baseAddr) return 0;

    // 获取进程句柄
    HANDLE hProc = GetCurrentProcess();

    while (g_running) {
        // 读取生命值
        uintptr_t healthAddr = baseAddr + 0x1A3B5C;
        int health = 0;
        ReadProcessMemory(hProc, (LPCVOID)healthAddr, &health, sizeof(health), nullptr);

        // 无限生命值
        if (health < 100) {
            int maxHealth = 999;
            WriteProcessMemory(hProc, (LPVOID)healthAddr, &maxHealth, sizeof(maxHealth), nullptr);
        }

        Sleep(10);
    }

    return 0;
}

BOOL APIENTRY DllMain(HMODULE hModule, DWORD reason, LPVOID lpReserved) {
    switch (reason) {
        case DLL_PROCESS_ATTACH:
            DisableThreadLibraryCalls(hModule);
            g_hThread = CreateThread(NULL, 0, MainThread, NULL, 0, NULL);
            break;
        case DLL_PROCESS_DETACH:
            g_running = false;
            if (g_hThread) {
                WaitForSingleObject(g_hThread, 3000);
                CloseHandle(g_hThread);
            }
            break;
    }
    return TRUE;
}
```

## Inline Hook

### 基本原理

```
原始函数:
  0x1000: push rbp         ← 5 字节
  0x1001: mov rbp, rsp     ← 3 字节
  0x1004: sub rsp, 0x20    ← 4 字节
  ...

Hook 后:
  0x1000: jmp my_hook      ← 5 字节（替换前 5 字节）
  0x1005: sub rsp, 0x20    ← 原来的代码继续
  ...

my_hook:
  执行自定义逻辑
  执行被覆盖的原指令 (push rbp; mov rbp, rsp)
  jmp 0x1005              ← 跳回原函数继续
```

### MinHook 库（推荐）

```cpp
#include <MinHook.h>

// 原函数指针
typedef int (*fn_get_health)(void* player);
fn_get_health orig_get_health = nullptr;

// Hook 函数
int hooked_get_health(void* player) {
    int health = orig_get_health(player);
    // 修改返回值
    if (health < 100) {
        return 999; // 无限生命
    }
    return health;
}

// 安装 Hook
void InstallHook() {
    MH_Initialize();

    uintptr_t targetAddr = 0x7FF612345678; // 目标函数地址

    MH_CreateHook((LPVOID)targetAddr, &hooked_get_health, (LPVOID*)&orig_get_health);
    MH_EnableHook((LPVOID)targetAddr);
}

// 卸载 Hook
void RemoveHook() {
    MH_DisableHook(MH_ALL_HOOKS);
    MH_Uninitialize();
}
```

## DirectX Hook（透视/ESP）

### DXGI Hook（DirectX 11）

```cpp
#include <d3d11.h>
#include <dxgi.h>

// 函数指针
typedef HRESULT(__stdcall* fnPresent)(IDXGISwapChain*, UINT, UINT);
fnPresent oPresent = nullptr;

// Hook 函数
HRESULT __stdcall hkPresent(IDXGISwapChain* swapChain, UINT syncInterval, UINT flags) {
    // 获取设备和上下文
    ID3D11Device* device = nullptr;
    swapChain->GetDevice(__uuidof(ID3D11Device), (void**)&device);

    ID3D11DeviceContext* context = nullptr;
    device->GetImmediateContext(&context);

    // 获取后缓冲
    ID3D11Texture2D* backBuffer = nullptr;
    swapChain->GetBuffer(0, __uuidof(ID3D11Texture2D), (void**)&backBuffer);

    // 在这里绘制 ESP/透视
    // ...

    backBuffer->Release();
    context->Release();
    device->Release();

    // 调用原函数
    return oPresent(swapChain, syncInterval, flags);
}

// 安装 Hook
void InstallDXGIHook() {
    // 创建临时 D3D11 设备获取 vtable
    DXGI_SWAP_CHAIN_DESC desc = {};
    desc.BufferCount = 1;
    desc.BufferDesc.Format = DXGI_FORMAT_R8G8B8A8_UNORM;
    desc.BufferUsage = DXGI_USAGE_RENDER_TARGET_OUTPUT;
    desc.OutputWindow = GetDesktopWindow();
    desc.SampleDesc.Count = 1;
    desc.Windowed = TRUE;
    desc.SwapEffect = DXGI_SWAP_EFFECT_DISCARD;

    IDXGISwapChain* swapChain = nullptr;
    ID3D11Device* device = nullptr;
    ID3D11DeviceContext* context = nullptr;

    D3D11CreateDeviceAndSwapChain(nullptr, D3D_DRIVER_TYPE_HARDWARE, nullptr, 0,
        nullptr, 0, D3D11_SDK_VERSION, &desc, &swapChain, &device, nullptr, &context);

    // 获取 vtable
    void** vtable = *(void***)swapChain;
    oPresent = (fnPresent)vtable[8]; // Present 是 vtable 第 8 个函数

    // 安装 Hook
    MH_Initialize();
    MH_CreateHook((LPVOID)oPresent, &hkPresent, (LPVOID*)&oPresent);
    MH_EnableHook((LPVOID)oPresent);

    swapChain->Release();
    device->Release();
    context->Release();
}
```

## SendInput 高级用法

```cpp
#include <Windows.h>

// 鼠标移动（相对）
void MouseMove(int dx, int dy) {
    INPUT input = {};
    input.type = INPUT_MOUSE;
    input.mi.dx = dx;
    input.mi.dy = dy;
    input.mi.dwFlags = MOUSEEVENTF_MOVE;
    SendInput(1, &input, sizeof(INPUT));
}

// 鼠标移动（绝对）
void MouseMoveAbsolute(int x, int y) {
    INPUT input = {};
    input.type = INPUT_MOUSE;
    input.mi.dx = x * (65535 / GetSystemMetrics(SM_CXSCREEN));
    input.mi.dy = y * (65535 / GetSystemMetrics(SM_CYSCREEN));
    input.mi.dwFlags = MOUSEEVENTF_MOVE | MOUSEEVENTF_ABSOLUTE;
    SendInput(1, &input, sizeof(INPUT));
}

// 鼠标点击
void MouseClick() {
    INPUT inputs[2] = {};
    inputs[0].type = INPUT_MOUSE;
    inputs[0].mi.dwFlags = MOUSEEVENTF_LEFTDOWN;
    inputs[1].type = INPUT_MOUSE;
    inputs[1].mi.dwFlags = MOUSEEVENTF_LEFTUP;
    SendInput(2, inputs, sizeof(INPUT));
}

// 键盘按键
void KeyPress(WORD key) {
    INPUT inputs[2] = {};
    inputs[0].type = INPUT_KEYBOARD;
    inputs[0].ki.wVk = key;
    inputs[1].type = INPUT_KEYBOARD;
    inputs[1].ki.wVk = key;
    inputs[1].ki.dwFlags = KEYEVENTF_KEYUP;
    SendInput(2, inputs, sizeof(INPUT));
}
```

## 进程隐藏

### 修改进程名

```cpp
// 修改 PEB 中的进程路径（对抗进程名扫描）
#include <winternl.h>

void HideProcess() {
    PPEB peb = NtCurrentTeb()->ProcessEnvironmentBlock;
    // 修改进程名
    wchar_t fakePath[] = L"C:\\Windows\\System32\\svchost.exe";
    wcscpy(peb->ProcessParameters->ImagePathName.Buffer, fakePath);
}
```

### 服务伪装

```cpp
// 注册为 Windows 服务（看起来像系统服务）
// 需要管理员权限
#include <Winsvc.h>

void InstallAsService() {
    SC_HANDLE scm = OpenSCManager(NULL, NULL, SC_MANAGER_CREATE_SERVICE);
    if (scm) {
        SC_HANDLE service = CreateServiceA(
            scm,
            "SystemService",           // 服务名
            "System Audio Service",    // 显示名
            SERVICE_ALL_ACCESS,
            SERVICE_WIN32_OWN_PROCESS,
            SERVICE_AUTO_START,
            SERVICE_ERROR_NORMAL,
            "C:\\Windows\\System32\\svchost.exe",
            NULL, NULL, NULL, NULL, NULL
        );
        if (service) CloseServiceHandle(service);
        CloseServiceHandle(scm);
    }
}
```

## 编译优化

### CMake 配置

```cmake
cmake_minimum_required(VERSION 3.20)
project(MyHack LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)

# Release 优化
set(CMAKE_BUILD_TYPE Release)
set(CMAKE_CXX_FLAGS_RELEASE "/O2 /DNDEBUG /MT")

# 隐藏控制台窗口
add_link_options(/SUBSYSTEM:WINDOWS /ENTRY:mainCRTStartup)

# 静态链接（不依赖运行时 DLL）
set(CMAKE_MSVC_RUNTIME_LIBRARY "MultiThreaded")

add_executable(hack WIN32 src/main.cpp)
target_link_libraries(hack PRIVATE d3d11 dxgi user32)
```

### 打包优化

```bash
# 使用 UPX 压缩
upx --best hack.exe

# 结果：从 2MB 压缩到 500KB
```

## 参考资源

- **libmem** — 游戏黑客库 https://github.com/rdbo/libmem
- **MinHook** — 轻量 Hook 库 https://github.com/TsudaKageworking/minhook
- **DX11-BaseHook** — DirectX 11 Hook 示例 https://github.com/rdbo/DX11-BaseHook
- **AssaultCube-Multihack** — 完整外挂示例 https://github.com/rdbo/AssaultCube-Multihack
- **Windows Internals** — 深入理解 Windows 内部原理



## decompilation

# 反编译详解 (Decompilation)

## 目录

1. [反编译概述](#反编译概述)
2. [静态分析工具](#静态分析工具)
3. [动态调试工具](#动态调试工具)
4. [游戏引擎特化](#游戏引擎特化)
5. [代码还原技巧](#代码还原技巧)
6. [实战案例](#实战案例)

---

## 反编译概述

反编译是将编译后的二进制代码还原为可读的高级语言代码的过程。在游戏辅助开发中，反编译用于：

- 理解游戏的核心逻辑（伤害计算、移动机制等）
- 定位关键函数和数据结构
- 找到加密/校验算法
- 分析反外挂机制

### 分析流程

```
1. 确定目标文件（exe、dll、so、dat）
2. 用静态分析工具打开，了解整体结构
3. 定位关键函数（搜索字符串、API调用、特征码）
4. 动态调试验证分析结果
5. 还原关键逻辑的 C/Python 代码
```

---

## 静态分析工具

### IDA Pro

IDA 是最强大的反汇编/反编译工具：

```
常用操作:
- Space: 切换图形/文本视图
- F5: 反编译为伪代码（需要 Hex-Rays 插件）
- X: 查看交叉引用（谁调用了这个函数）
- N: 重命名变量/函数
- G: 跳转到地址
- Y: 修改变量类型
- ;: 添加注释

分析技巧:
1. 先看字符串窗口 (View → Open Subviews → Strings)
2. 搜索关键字符串（如 "health", "damage", "login"）
3. 通过字符串交叉引用找到相关函数
4. 分析函数的参数和返回值
5. 重命名有意义的函数和变量
```

### Ghidra（免费）

NSA 开源的逆向工具，功能接近 IDA：

```
优势:
- 完全免费
- 支持反编译（类似 Hex-Rays）
- 支持脚本自动化（Java/Python）
- 支持协作分析

常用操作:
- L: 重命名
- Ctrl+E: 编辑函数签名
- 右键 → Retype Variable: 修改变量类型
- Window → Decompile: 打开反编译窗口
```

### Binary Ninja

现代化的逆向工具，API 友好：

```python
# Binary Ninja Python API 示例
import binaryninja as bn

bv = bn.open_view("game.exe")

# 查找所有字符串
for string in bv.strings:
    if "health" in str(string).lower():
        print(f"Found: {string} at {hex(string.start)}")

# 查找函数
for func in bv.functions:
    if "player" in func.name.lower():
        print(f"Function: {func.name} at {hex(func.start)}")
```

---

## 动态调试工具

### x64dbg

Windows 下最流行的动态调试器：

```
基本操作:
- F2: 设置断点
- F7: 单步步入（进入函数）
- F8: 单步步过（跳过函数）
- F9: 运行
- Ctrl+G: 跳转到地址

调试技巧:
1. 在关键函数设断点
2. 观察寄存器和栈中的参数
3. 跟踪函数调用链
4. 修改寄存器/内存值测试效果
5. 记录关键偏移和特征码
```

### OllyDbg（32位经典）

```
窗口说明:
- 反汇编窗口: 显示汇编代码
- 寄存器窗口: 显示 CPU 寄存器
- 内存窗口: 显示内存数据
- 栈窗口: 显示调用栈
```

### WinDbg（内核调试）

```
# 附加到进程
.attach

# 设置断点
bp game+0x1234
bp game!FunctionName

# 查看内存
db address    ; 字节
dd address    ; 双字
dq address    ; 四字

# 查看调用栈
k

# 查看模块
lm
```

### Frida（动态插桩）

跨平台动态插桩框架，特别适合手游：

```javascript
// Hook 函数并打印参数
Interceptor.attach(Module.findExportByName("libc.so", "send"), {
    onEnter: function(args) {
        console.log("send called");
        console.log("  socket:", args[0].toInt32());
        console.log("  buffer:", hexdump(args[1], {length: args[2].toInt32()}));
        console.log("  length:", args[2].toInt32());
    },
    onLeave: function(retval) {
        console.log("  return:", retval.toInt32());
    }
});

// Hook 游戏内部函数
var gameModule = Module.findBaseAddress("libil2cpp.so");
var targetAddr = gameModule.add(0x123456);  // 目标函数偏移

Interceptor.attach(targetAddr, {
    onEnter: function(args) {
        // args[0] = this 指针
        // args[1], args[2]... = 函数参数
        console.log("Function called, arg1:", args[1].toInt32());
    }
});
```

---

## 游戏引擎特化

### Unity (IL2CPP)

Unity 游戏编译为 IL2CPP 后，C# 代码被转为 C++：

```bash
# 使用 Il2CppDumper 提取元数据
# 1. 找到游戏的 global-metadata.dat 和 libil2cpp.so (或 GameAssembly.dll)
# 2. 运行 Il2CppDumper

Il2CppDumper.exe libil2cpp.so global-metadata.dat output/

# 输出:
# dump.cs — 所有类和方法的声明
# script.json — 方法地址映射

# 用 Ghidra 导入脚本分析
# File → Script Manager → 导入 GhidraScripts
# 加载 il2cpp_ghidra.py 自动标注函数名
```

```python
# 使用 Frida Hook Unity IL2CPP 函数
import frida

# 获取 IL2CPP 方法地址
def get_il2cpp_method_addr(module_name, class_name, method_name, param_count=0):
    script = f"""
    var module = Module.findBaseAddress("{module_name}");
    var il2cpp_domain = Module.findExportByName("{module_name}", "il2cpp_domain_get");
    var il2cpp_class = Module.findExportByName("{module_name}", "il2cpp_class_from_name");
    
    // 获取 domain
    var domain = new NativeFunction(il2cpp_domain, 'pointer', [])();
    
    // 获取 assembly 和 image
    var assemblies = Memory.alloc(Process.pointerSize);
    var count = Memory.alloc(4);
    // ... 完整实现需要调用多个 IL2CPP API
    """
    return script
```

### Unreal Engine 4

```
UE4 游戏分析要点:
1. 找到 GNames 和 GObjects 全局表
2. 通过 GNames 查找对象名称
3. 通过 GObjects 遍历所有 UObject
4. UE4 使用反射系统，可以动态查找类和函数

常用工具:
- UE4SS (Unreal Engine 4 Scripting System)
- Frida + UE4 插件
```

```python
# UE4 GNames 遍历示例
def dump_ue4_names(base_addr):
    """遍历 UE4 GNames 表"""
    gnames_ptr = read_pointer(base_addr + GNames_Offset)
    
    for i in range(100000):
        chunk_idx = i // 16384
        within_chunk = i % 16384
        
        chunk_ptr = read_pointer(gnames_ptr + chunk_idx * 8)
        if not chunk_ptr:
            break
        
        name_entry = read_pointer(chunk_ptr + within_chunk * 8)
        if not name_entry:
            continue
        
        name = read_string(name_entry + 0x10)  # FName 的字符串偏移
        if name:
            print(f"[{i}] {name}")
```

### 自研引擎

```
自研引擎没有通用方法，需要:
1. 分析入口函数和主循环
2. 找到渲染管线（DirectX/OpenGL 调用）
3. 通过字符串和 API 调用定位关键系统
4. 分析内存分配模式（对象池、链表等）
5. 逐步还原数据结构
```

---

## 代码还原技巧

### 识别常见模式

```
循环模式:
- for (i=0; i<n; i++)  → cmp + jl/jb 指令
- while (condition)    → test + jnz 指令

条件分支:
- if (x > 0)          → test eax, eax + jg
- switch/case          → 跳转表 (jump table)

函数调用:
- 函数序言: push ebp; mov ebp, esp
- 参数传递: 前4个用 ecx/edx/esi/edi (thiscall/fastcall)
- 返回值: eax/rax

虚函数调用:
- mov eax, [ecx]       ; 获取虚表
- call [eax+0x10]      ; 调用虚函数
```

### 结构体还原

```
1. 观察基址 + 偏移的访问模式
2. 根据数据大小推断类型:
   - 1字节: bool, char, byte
   - 2字节: short, WORD
   - 4字节: int, float, DWORD
   - 8字节: double, __int64, pointer (64位)
   - 变长: 可能是字符串或数组
3. 根据上下文推断字段含义
4. 在 IDA 中创建结构体 (Alt+Q)
```

---

## 实战案例

### 案例：找到伤害计算函数

```
目标: 找到游戏的伤害计算逻辑

步骤:
1. 在 IDA 中搜索字符串 "damage", "hurt", "hit"
2. 找到字符串 "Critical Hit!" 位于地址 0x10045678
3. 查看交叉引用 → 被函数 sub_10023456 引用
4. F5 反编译该函数:

int __fastcall calculate_damage(int attacker, int defender, int skill_id) {
    int base_damage = *(int*)(attacker + 0x50);  // 攻击力
    int defense = *(int*)(defender + 0x54);       // 防御力
    float skill_multiplier = get_skill_multiplier(skill_id);
    
    int damage = (int)(base_damage * skill_multiplier - defense);
    
    // 暴击判定
    float crit_rate = *(float*)(attacker + 0x60);
    if (random_float() < crit_rate) {
        damage *= 2;
        // 显示 "Critical Hit!"
    }
    
    return max(damage, 1);  // 最低伤害为1
}

5. 记录偏移:
   - attacker + 0x50 = 攻击力
   - attacker + 0x54 = 防御力
   - attacker + 0x60 = 暴击率
6. 函数地址: game.exe + 0x23456
```

### 案例：分析登录加密

```
目标: 理解登录密码的加密方式

步骤:
1. x64dbg 在 send 函数设断点
2. 触发登录，观察栈参数
3. 密码在发送前已被加密
4. 回溯调用栈，找到加密函数
5. IDA 分析加密函数:

void encrypt_password(char* input, char* output) {
    char key[] = "GameKey2024";
    int key_len = strlen(key);
    int input_len = strlen(input);
    
    for (int i = 0; i < input_len; i++) {
        output[i] = input[i] ^ key[i % key_len];
        output[i] = (output[i] << 3) | (output[i] >> 5);  // 循环左移3位
    }
}

6. 用 Python 实现相同的加密:
def encrypt_password(password):
    key = b"GameKey2024"
    result = bytearray()
    for i, b in enumerate(password.encode()):
        val = b ^ key[i % len(key)]
        val = ((val << 3) | (val >> 5)) & 0xFF
        result.append(val)
    return bytes(result)
```



## dll-injection

# DLL 注入技术详解

## 概述

DLL 注入是将自定义代码加载到目标进程地址空间中的技术。在游戏外挂中，DLL 注入用于：
- 在游戏进程内部执行代码
- Hook 游戏函数
- 读写游戏内存
- 绘制覆盖层（ESP/透视）

## 注入方法

### 1. CreateRemoteThread（最经典）

**原理：** 在目标进程中创建一个新线程，调用 `LoadLibraryA` 加载 DLL。

**步骤：**
```
1. OpenProcess(PROCESS_ALL_ACCESS, pid) → 获取进程句柄
2. VirtualAllocEx(hProcess, size) → 在目标进程分配内存
3. WriteProcessMemory(hProcess, dll_path) → 写入 DLL 路径
4. GetProcAddress("LoadLibraryA") → 获取函数地址
5. CreateRemoteThread(hProcess, LoadLibraryA, dll_path) → 创建线程
6. WaitForSingleObject(hThread) → 等待加载完成
7. VirtualFreeEx + CloseHandle → 清理
```

**代码模板（C）：**
```c
#include <Windows.h>

BOOL InjectDLL(DWORD pid, const char* dllPath) {
    HANDLE hProcess = OpenProcess(PROCESS_ALL_ACCESS, FALSE, pid);
    if (!hProcess) return FALSE;

    // 分配内存
    LPVOID remoteMem = VirtualAllocEx(hProcess, NULL, strlen(dllPath) + 1,
                                       MEM_COMMIT, PAGE_READWRITE);
    if (!remoteMem) { CloseHandle(hProcess); return FALSE; }

    // 写入 DLL 路径
    WriteProcessMemory(hProcess, remoteMem, dllPath, strlen(dllPath) + 1, NULL);

    // 获取 LoadLibraryA 地址
    FARPROC loadLib = GetProcAddress(GetModuleHandle("kernel32.dll"), "LoadLibraryA");

    // 创建远程线程
    HANDLE hThread = CreateRemoteThread(hProcess, NULL, 0,
        (LPTHREAD_START_ROUTINE)loadLib, remoteMem, 0, NULL);

    if (hThread) {
        WaitForSingleObject(hThread, 5000);
        CloseHandle(hThread);
    }

    VirtualFreeEx(hProcess, remoteMem, 0, MEM_RELEASE);
    CloseHandle(hProcess);
    return TRUE;
}
```

**检测风险：** 高。反外挂监控 `CreateRemoteThread` 和 `WriteProcessMemory` 调用。

### 2. SetWindowsHookEx

**原理：** 利用系统钩子机制，当目标进程触发事件时自动加载 DLL。

**代码模板：**
```c
// 在 DLL 中导出钩子函数
__declspec(dllexport) LRESULT CALLBACK HookProc(int nCode, WPARAM wParam, LPARAM lParam) {
    if (nCode >= 0) {
        // 注入后的逻辑
    }
    return CallNextHookEx(NULL, nCode, wParam, lParam);
}

// 注入端
HHOOK hHook = SetWindowsHookEx(WH_GETMESSAGE, HookProc, hDll, targetThreadId);
// 触发消息让目标进程加载 DLL
PostThreadMessage(targetThreadId, WM_NULL, 0, 0);
```

**检测风险：** 中。反外挂监控钩子安装。

### 3. APC 注入

**原理：** 利用异步过程调用（APC）在目标线程的上下文中执行代码。

**代码模板：**
```c
HANDLE hThread = OpenThread(THREAD_ALL_ACCESS, FALSE, targetTid);
if (hThread) {
    QueueUserAPC((PAPCFUNC)LoadLibraryA, hThread, (ULONG_PTR)remoteMem);
    CloseHandle(hThread);
}
```

**检测风险：** 中。比 CreateRemoteThread 更隐蔽。

### 4. 进程空洞（Process Hollowing）

**原理：** 创建挂起的合法进程，替换其内存内容为恶意代码。

**步骤：**
```
1. CreateProcess(target.exe, CREATE_SUSPENDED) → 创建挂起进程
2. NtUnmapViewOfSection → 取消映射原始代码
3. VirtualAllocEx → 分配新内存
4. WriteProcessMemory → 写入恶意代码
5. SetThreadContext → 修改入口点
6. ResumeThread → 恢复执行
```

**检测风险：** 高。但隐蔽性好，进程看起来是合法程序。

### 5. 反射式注入（Reflective Injection）

**原理：** DLL 自己实现 `LoadLibrary` 逻辑，不经过系统 API。

**特点：**
- DLL 不会出现在模块列表中
- 不经过 `LoadLibrary`，不触发 DLL 加载监控
- 需要自定义 PE 加载器

**检测风险：** 最低。最隐蔽的注入方式。

## Interception 驱动注入（硬件级）

**原理：** 使用 Interception 内核驱动，在驱动层注入鼠标/键盘输入。

**安装：**
```bash
# 下载 Interception
# https://github.com/oblitum/Interception
# 以管理员运行 install-interception.exe
# 重启电脑
```

**Python 使用：**
```python
import interception
interception.auto_capture_devices()

# 移动鼠标（内核级，游戏无法检测）
interception.move_relative(dx, dy)

# 监听鼠标事件
while True:
    stroke = interception.get_mouse()
    if stroke:
        print(f"Mouse: x={stroke.x}, y={stroke.y}, state={stroke.state}")
```

**优势：**
- 输入来自驱动层，和真实硬件输入无法区分
- 反外挂只能检测软件级输入（SendInput、mouse_event）
- Interception 是合法的输入驱动，不被标记为恶意

## 工具推荐

| 工具 | 用途 |
|------|------|
| **Process Hacker** | 查看进程模块、线程、内存 |
| **x64dbg** | 动态调试注入过程 |
| **API Monitor** | 监控 API 调用 |
| **libmem** | 自动化注入框架 |
| **X-Inject** | 开源 DLL 注入器 |

## 参考项目

- **libmem** — 游戏黑客库 https://github.com/rdbo/libmem
- **X-Inject** — DLL 注入框架 https://github.com/rdbo/x-inject
- **Interception** — 内核输入驱动 https://github.com/oblitum/Interception



## driver-dev

# 驱动级开发详解 (Driver Development)

## 目录

1. [驱动开发概述](#驱动开发概述)
2. [环境搭建](#环境搭建)
3. [WDF 驱动基础](#wdf-驱动基础)
4. [内核内存读写](#内核内存读写)
5. [隐藏技术](#隐藏技术)
6. [内核通信](#内核通信)
7. [反检测与对抗](#反检测与对抗)
8. [实战案例](#实战案例)

---

## 驱动开发概述

内核驱动运行在 Ring 0（最高权限），可以：

- 读写任意进程内存（绕过用户态保护）
- 隐藏进程、模块、注册表项
- 拦截系统调用
- 绕过反调试检测
- 直接操作硬件

### 驱动类型

| 类型 | 特点 | 适用场景 |
|------|------|----------|
| WDM | 传统驱动模型 | 底层控制 |
| WDF | 现代驱动框架 | 推荐使用 |
| 文件系统驱动 | 过滤文件操作 | 文件隐藏 |
| 网络驱动 | 过滤网络包 | 协议分析 |

### 风险提示

```
- 驱动开发涉及系统底层，错误的代码可能导致蓝屏
- 加载未签名驱动需要禁用驱动签名验证
- 部分反外挂系统会检测驱动加载
```

---

## 环境搭建

### 工具安装

```
1. 安装 Visual Studio（含 C++ 桌面开发）
2. 安装 Windows Driver Kit (WDK)
   - 下载: https://learn.microsoft.com/en-us/windows-hardware/drivers/download-the-wdk
3. 配置测试环境（推荐使用虚拟机）
   - VMware / VirtualBox
   - 安装 Windows 10/11
   - 启用测试签名模式
```

### 测试签名模式

```powershell
# 以管理员身份运行
bcdedit /set testsigning on
# 重启后生效

# 或者使用禁用驱动签名强制模式（临时）
# 启动时按 F8 → 禁用驱动程序签名强制
```

### 编译驱动

```
Visual Studio → 新建项目 → Kernel Mode Driver (KMDF)
配置:
- 平台: x64
- 配置: Release
- WDK 版本: 最新
```

---

## WDF 驱动基础

### 基本框架

```c
#include <ntddk.h>
#include <wdf.h>

// 驱动卸载回调
VOID DriverUnload(_In_ WDFDRIVER Driver) {
    UNREFERENCED_PARAMETER(Driver);
    KdPrint(("Driver unloaded\n"));
}

// 驱动入口
NTSTATUS DriverEntry(
    _In_ PDRIVER_OBJECT DriverObject,
    _In_ PUNICODE_STRING RegistryPath
) {
    NTSTATUS status;
    WDF_DRIVER_CONFIG config;
    
    KdPrint(("Driver loaded\n"));
    
    // 初始化驱动配置
    WDF_DRIVER_CONFIG_INIT(&config, WDF_NO_EVENT_CALLBACK);
    config.EvtDriverUnload = DriverUnload;
    
    // 创建驱动对象
    status = WdfDriverCreate(
        DriverObject,
        RegistryPath,
        WDF_NO_OBJECT_ATTRIBUTES,
        &config,
        WDF_NO_HANDLE
    );
    
    if (!NT_SUCCESS(status)) {
        KdPrint(("WdfDriverCreate failed: 0x%X\n", status));
        return status;
    }
    
    // 创建设备对象
    WDFDEVICE device;
    WDF_DEVICE_CONFIG device_config;
    WDF_DEVICE_CONFIG_INIT(&device_config, WDF_NO_EVENT_CALLBACK);
    
    UNICODE_STRING device_name;
    RtlInitUnicodeString(&device_name, L"\\Device\\GameHelper");
    
    PWDFDEVICE_INIT device_init = WdfControlDeviceInitAllocate(
        WdfGetDriver(), &SDDL_DEVOBJ_SYS_ALL_ADM_ALL);
    
    WdfDeviceInitAssignName(device_init, &device_name);
    
    status = WdfDeviceCreate(&device_init, WDF_NO_OBJECT_ATTRIBUTES, &device);
    
    if (!NT_SUCCESS(status)) {
        KdPrint(("WdfDeviceCreate failed: 0x%X\n", status));
        return status;
    }
    
    // 创建符号链接（用户态可见）
    UNICODE_STRING sym_link;
    RtlInitUnicodeString(&sym_link, L"\\DosDevices\\GameHelper");
    WdfDeviceCreateSymbolicLink(device, &sym_link);
    
    return STATUS_SUCCESS;
}
```

---

## 内核内存读写

### MmCopyVirtualMemory

```c
// 跨进程内存读取
NTSTATUS kernel_read_memory(
    PEPROCESS source_process,
    PVOID source_address,
    PVOID target_buffer,
    SIZE_T size
) {
    SIZE_T bytes_read = 0;
    NTSTATUS status = MmCopyVirtualMemory(
        source_process,     // 源进程
        source_address,     // 源地址
        PsGetCurrentProcess(),  // 当前进程（驱动）
        target_buffer,      // 目标缓冲区
        size,               // 大小
        KernelMode,
        &bytes_read
    );
    return status;
}

// 跨进程内存写入
NTSTATUS kernel_write_memory(
    PEPROCESS target_process,
    PVOID target_address,
    PVOID source_buffer,
    SIZE_T size
) {
    SIZE_T bytes_written = 0;
    NTSTATUS status = MmCopyVirtualMemory(
        PsGetCurrentProcess(),  // 当前进程（驱动）
        source_buffer,          // 源缓冲区
        target_process,         // 目标进程
        target_address,         // 目标地址
        size,
        KernelMode,
        &bytes_written
    );
    return status;
}
```

### MDL 方式

```c
// 使用 MDL 映射目标进程内存
PVOID map_memory_mdl(PEPROCESS process, PVOID address, SIZE_T size) {
    PMDL mdl = IoAllocateMdl(address, size, FALSE, FALSE, NULL);
    if (!mdl) return NULL;
    
    __try {
        MmProbeAndLockPages(mdl, KernelMode, IoWriteAccess);
    }
    __except (EXCEPTION_EXECUTE_HANDLER) {
        IoFreeMdl(mdl);
        return NULL;
    }
    
    PVOID mapped = MmMapLockedPagesSpecifyCache(
        mdl, KernelMode, MmCached, NULL, FALSE, NormalPagePriority);
    
    return mapped;  // 使用后需要 MmUnmapLockedPages 和 IoFreeMdl
}
```

### 辅助函数封装

```c
// 进程名 → PEPROCESS
PEPROCESS get_process_by_name(const wchar_t* process_name) {
    PEPROCESS process = NULL;
    
    for (ULONG pid = 0; pid < 100000; pid += 4) {
        PEPROCESS ep;
        if (NT_SUCCESS(PsLookupProcessByProcessId((HANDLE)(ULONG_PTR)pid, &ep))) {
            UCHAR* image_name = PsGetProcessImageFileName(ep);
            wchar_t name[16];
            // 转换并比较
            if (wcsstr(process_name, name)) {
                process = ep;
                ObDereferenceObject(ep);
                break;
            }
            ObDereferenceObject(ep);
        }
    }
    return process;
}

// 获取模块基址
ULONG_PTR get_module_base(PEPROCESS process, const wchar_t* module_name) {
    // 遍历 PEB → Ldr → InLoadOrderModuleList
    // ... 实现略
}
```

---

## 隐藏技术

### 进程隐藏

```c
// 从活动进程链表中摘除
void hide_process(PEPROCESS process) {
    // 获取进程的 LIST_ENTRY
    PLIST_ENTRY active_process_link = (PLIST_ENTRY)(
        (PUCHAR)process + active_process_links_offset);
    
    // 从双向链表中移除
    active_process_link->Blink->Flink = active_process_link->Flink;
    active_process_link->Flink->Blink = active_process_link->Blink;
    
    // 使自引用，防止遍历时出错
    active_process_link->Flink = active_process_link;
    active_process_link->Blink = active_process_link;
}
```

### 模块隐藏

```c
// 从 PEB 模块链表中摘除
void hide_module(PEPROCESS process, const wchar_t* module_name) {
    // 获取 PEB
    PPEB peb = PsGetProcessPeb(process);
    if (!peb) return;
    
    // 遍历 InLoadOrderModuleList
    PPEB_LDR_DATA ldr = peb->Ldr;
    PLIST_ENTRY head = &ldr->InLoadOrderModuleList;
    PLIST_ENTRY entry = head->Flink;
    
    while (entry != head) {
        PLDR_DATA_TABLE_ENTRY module = CONTAINING_RECORD(
            entry, LDR_DATA_TABLE_ENTRY, InLoadOrderLinks);
        
        if (module->BaseDllName.Buffer && 
            wcsstr(module->BaseDllName.Buffer, module_name)) {
            // 从链表中移除
            entry->Blink->Flink = entry->Flink;
            entry->Flink->Blink = entry->Blink;
            break;
        }
        entry = entry->Flink;
    }
}
```

### 注册表隐藏

```c
// Hook 注册表查询，过滤特定键值
NTSTATUS hook_RegQueryValueExW(...) {
    // 调用原始函数
    NTSTATUS status = original_RegQueryValueExW(...);
    
    // 如果查询的是我们要隐藏的键
    if (wcsstr(value_name, L"GameHelper")) {
        return STATUS_NOT_FOUND;
    }
    
    return status;
}
```

---

## 内核通信

### IOCTL 通信

```c
// 定义 IOCTL 控制码
#define IOCTL_READ_MEMORY   CTL_CODE(FILE_DEVICE_UNKNOWN, 0x800, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define IOCTL_WRITE_MEMORY  CTL_CODE(FILE_DEVICE_UNKNOWN, 0x801, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define IOCTL_GET_MODULE    CTL_CODE(FILE_DEVICE_UNKNOWN, 0x802, METHOD_BUFFERED, FILE_ANY_ACCESS)

// 通信结构体
typedef struct _MEMORY_REQUEST {
    ULONG pid;
    ULONG_PTR address;
    ULONG_PTR buffer;
    SIZE_T size;
} MEMORY_REQUEST, *PMEMORY_REQUEST;

// IOCTL 处理函数
NTSTATUS device_control(
    WDFDEVICE Device,
    WDFREQUEST Request,
    size_t OutputBufferLength,
    size_t InputBufferLength,
    ULONG IoControlCode
) {
    UNREFERENCED_PARAMETER(Device);
    
    NTSTATUS status = STATUS_SUCCESS;
    size_t bytes_returned = 0;
    
    switch (IoControlCode) {
        case IOCTL_READ_MEMORY: {
            PMEMORY_REQUEST req;
            status = WdfRequestRetrieveInputBuffer(Request, sizeof(MEMORY_REQUEST), 
                                                    &req, NULL);
            if (!NT_SUCCESS(status)) break;
            
            PEPROCESS process;
            status = PsLookupProcessByProcessId((HANDLE)req->pid, &process);
            if (!NT_SUCCESS(status)) break;
            
            PVOID output_buf;
            WdfRequestRetrieveOutputBuffer(Request, req->size, &output_buf, NULL);
            
            status = kernel_read_memory(process, (PVOID)req->address, 
                                         output_buf, req->size);
            bytes_returned = req->size;
            
            ObDereferenceObject(process);
            break;
        }
        
        case IOCTL_WRITE_MEMORY: {
            PMEMORY_REQUEST req;
            status = WdfRequestRetrieveInputBuffer(Request, sizeof(MEMORY_REQUEST),
                                                    &req, NULL);
            if (!NT_SUCCESS(status)) break;
            
            PEPROCESS process;
            status = PsLookupProcessByProcessId((HANDLE)req->pid, &process);
            if (!NT_SUCCESS(status)) break;
            
            status = kernel_write_memory(process, (PVOID)req->address,
                                          (PVOID)req->buffer, req->size);
            
            ObDereferenceObject(process);
            break;
        }
    }
    
    WdfRequestCompleteWithInformation(Request, status, bytes_returned);
    return status;
}
```

### 用户态通信代码

```c
#include <windows.h>
#include <winioctl.h>

#define IOCTL_READ_MEMORY   CTL_CODE(FILE_DEVICE_UNKNOWN, 0x800, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define IOCTL_WRITE_MEMORY  CTL_CODE(FILE_DEVICE_UNKNOWN, 0x801, METHOD_BUFFERED, FILE_ANY_ACCESS)

typedef struct _MEMORY_REQUEST {
    ULONG pid;
    ULONG_PTR address;
    ULONG_PTR buffer;
    SIZE_T size;
} MEMORY_REQUEST;

HANDLE open_driver() {
    return CreateFileA("\\\\.\\GameHelper", GENERIC_READ | GENERIC_WRITE,
        0, NULL, OPEN_EXISTING, 0, NULL);
}

BOOL driver_read_memory(HANDLE hDriver, ULONG pid, ULONG_PTR address, 
                         PVOID buffer, SIZE_T size) {
    MEMORY_REQUEST req = { pid, address, 0, size };
    DWORD bytes_returned;
    return DeviceIoControl(hDriver, IOCTL_READ_MEMORY, &req, sizeof(req),
        buffer, size, &bytes_returned, NULL);
}

BOOL driver_write_memory(HANDLE hDriver, ULONG pid, ULONG_PTR address,
                          PVOID buffer, SIZE_T size) {
    MEMORY_REQUEST req = { pid, address, (ULONG_PTR)buffer, size };
    DWORD bytes_returned;
    return DeviceIoControl(hDriver, IOCTL_WRITE_MEMORY, &req, sizeof(req),
        NULL, 0, &bytes_returned, NULL);
}
```

---

## 反检测与对抗

### 常见检测手段

```
1. 驱动签名检测 — 检查加载的驱动是否有有效签名
2. 驱动对象枚举 — 遍历驱动链表检测异常驱动
3. 内存完整性校验 — 检查关键内存区域是否被修改
4. 调试寄存器检测 — 检查 DR0-DR7 是否被设置
5. 回调函数检测 — 检查系统回调是否被 Hook
```

### 对抗方法

```
1. 使用签名证书签名驱动
2. 清理驱动对象链表中的痕迹
3. 使用硬件断点而非软件断点
4. 清理回调注册记录
5. 使用未导出的内核 API（需要动态获取地址）
```

```c
// 动态获取未导出函数
PVOID get_kernel_function(const char* function_name) {
    UNICODE_STRING name;
    RtlInitUnicodeString(&name, L"ntoskrnl.exe");
    PVOID ntoskrnl = MmGetSystemRoutineAddress(&name);
    
    // 需要通过特征码搜索
    // 或者使用 pdb 符号文件
    return NULL;  // 实现略
}
```

---

## 实战案例

### 案例：驱动级内存读写工具

```
1. 编写 WDF 驱动，实现 IOCTL 读写接口
2. 用户态程序通过 DeviceIoControl 通信
3. 注入用户态 DLL，通过驱动读写游戏内存
4. 绕过游戏的用户态保护检测
```

### 案例：隐藏辅助进程

```
1. 驱动获取辅助进程的 EPROCESS
2. 从活动进程链表中摘除
3. 从 PEB 链表中摘除相关模块
4. 进程管理器中不可见
```



## game-engines

# 游戏引擎逆向特化 (Game Engine Reverse Engineering)

## 目录

1. [Unity IL2CPP](#unity-il2cpp)
2. [Unity Mono](#unity-mono)
3. [Unreal Engine 4/5](#unreal-engine-45)
4. [Cocos2d-x](#cocos2d-x)
5. [自研引擎通用分析](#自研引擎通用分析)
6. [引擎识别方法](#引擎识别方法)

---

## Unity IL2CPP

### IL2CPP 编译流程

```
C# 源码 → C# 编译器 → IL 中间代码 → IL2CPP 转换 → C++ 代码 → 原生编译 → .so / GameAssembly.dll
```

### 关键文件

| 文件 | 位置 | 用途 |
|------|------|------|
| GameAssembly.dll / libil2cpp.so | 游戏目录 | IL2CPP 编译后的原生代码 |
| global-metadata.dat | assets/bin/Data/Managed/Metadata/ | 类/方法/字符串元数据 |
| UnityFramework (iOS) | app bundle | iOS 的 IL2CPP 二进制 |

### Il2CppDumper 使用

```bash
# 下载: github.com/Perfare/Il2CppDumper

# 使用方法
Il2CppDumper.exe <GameAssembly.dll/libil2cpp.so> <global-metadata.dat> <output_dir>

# 输出文件:
# dump.cs — 所有类、方法、字段的声明（类似 C# 源码）
# script.json — 方法地址映射（可导入 IDA/Ghidra）
# stringliteral.json — 字符串字面量
```

### Metadata 版本差异

```
不同 Unity 版本的 global-metadata.dat 格式不同:

MetadataVersion 24: Unity 5.x
MetadataVersion 27: Unity 2017-2018
MetadataVersion 29: Unity 2019-2020
MetadataVersion 29 (v2): Unity 2021+
MetadataVersion 29 (v3): Unity 2022+

Il2CppDumper 会自动检测版本。
如果遇到新版本不支持，需要更新 Il2CppDumper 或手动分析。
```

### Frida Hook IL2CPP 函数

```javascript
// 方法1: 通过 Il2CppDumper 输出的地址 Hook
// 在 dump.cs 中找到目标方法，查 script.json 获取地址

var gameAssembly = Module.findBaseAddress("GameAssembly.dll");  // Windows
// var gameAssembly = Module.findBaseAddress("libil2cpp.so");   // Android

// Hook 特定方法（地址来自 script.json）
var targetAddr = gameAssembly.add(0x123456);  // 替换为实际偏移
Interceptor.attach(targetAddr, {
    onEnter: function(args) {
        // args[0] = this (对于实例方法)
        // args[1+] = 方法参数
        console.log("Method called");
    },
    onLeave: function(retval) {
        console.log("Return:", retval.toInt32());
        retval.replace(9999);  // 修改返回值
    }
});

// 方法2: 通过 IL2CPP API 动态查找
function il2cpp_resolve(className, methodName, paramCount) {
    var il2cpp_domain_get = new NativeFunction(
        Module.findExportByName(null, "il2cpp_domain_get"), 'pointer', []);
    var il2cpp_class_from_name = new NativeFunction(
        Module.findExportByName(null, "il2cpp_class_from_name"),
        'pointer', ['pointer', 'pointer', 'pointer']);
    var il2cpp_class_get_method_from_name = new NativeFunction(
        Module.findExportByName(null, "il2cpp_class_get_method_from_name"),
        'pointer', ['pointer', 'pointer', 'int']);

    var domain = il2cpp_domain_get();
    var assemblies = Memory.alloc(Process.pointerSize);
    var count = Memory.alloc(4);

    // il2cpp_domain_get_assemblies
    var get_assemblies = new NativeFunction(
        Module.findExportByName(null, "il2cpp_domain_get_assemblies"),
        'pointer', ['pointer', 'pointer']);
    var assemblyList = get_assemblies(domain, count);
    var assemblyCount = Memory.readUInt(count);

    // 遍历 assembly 查找类
    for (var i = 0; i < assemblyCount; i++) {
        var assembly = Memory.readPointer(assemblyList.add(i * Process.pointerSize));
        // il2cpp_assembly_get_image
        var get_image = new NativeFunction(
            Module.findExportByName(null, "il2cpp_assembly_get_image"),
            'pointer', ['pointer']);
        var image = get_image(assembly);

        var klass = il2cpp_class_from_name(image, 
            Memory.allocUtf8String(""), Memory.allocUtf8String(className));
        if (klass.isNull()) continue;

        var method = il2cpp_class_get_method_from_name(klass,
            Memory.allocUtf8String(methodName), paramCount);
        if (!method.isNull()) {
            // 读取方法的 RVA
            var slot = Memory.readU32(method.add(0x18));  // MethodPointer offset
            return method;
        }
    }
    return null;
}

// 使用
var method = il2cpp_resolve("Player", "GetHealth", 0);
if (method) {
    var addr = Memory.readPointer(method.add(0x08));  // method pointer
    Interceptor.attach(addr, {
        onLeave: function(retval) { retval.replace(9999); }
    });
}
```

### Ghidra 自动标注 IL2CPP

```bash
# 使用 GhidraScript 导入 Il2CppDumper 的 script.json
# 脚本: github.com/Perfare/Il2CppDumper 中的 GhidraScripts/

# 在 Ghidra 中:
# 1. File → Script Manager
# 2. 导入 il2cpp_ghidra.py
# 3. 运行脚本，选择 script.json
# 4. 自动标注所有函数名、类名
```

---

## Unity Mono

### Mono 与 IL2CPP 的区别

```
Mono:
- C# 代码编译为 IL 中间代码
- 运行时由 Mono VM 解释执行
- 可以直接用 dnSpy 反编译为 C# 源码
- 程序集文件: Assembly-CSharp.dll

IL2CPP:
- IL 代码先转为 C++，再编译为原生代码
- 反编译结果是 C++ 伪代码，不如 C# 直观
- 需要 Il2CppDumper + IDA/Ghidra 分析
- 元数据在 global-metadata.dat 中
```

### dnSpy 反编译 Mono 游戏

```
1. 找到游戏目录下的 Managed/ 文件夹
2. 用 dnSpy 打开 Assembly-CSharp.dll
3. 直接查看 C# 源码
4. 可以修改代码并保存（实现 Mod）

优势:
- 代码几乎和原始源码一样
- 可以直接理解游戏逻辑
- 修改方便（编辑 → 编译 → 保存）
```

---

## Unreal Engine 4/5

### UE4 内存结构

```
UE4 的核心数据结构:

GNames (全局名称表):
- 存储所有 UObject 的名称
- 类型: TArray<FNameEntry*>
- 每个 chunk 包含 16384 个 FNameEntry

GObjects (全局对象表):
- 存储所有 UObject 实例
- 类型: TUObjectArray
- 可以遍历所有游戏对象

UObject:
- 每个游戏对象的基类
- 包含: ClassPrivate, NamePrivate, OuterPrivate
- 通过 GObjects 索引访问
```

### 定位 GNames 和 GObjects

```cpp
// 方法1: 通过字符串搜索
// 在 IDA 中搜索已知的 UObject 名称字符串
// 然后追踪引用找到 GNames 表

// 方法2: 通过特征码
// GNames 通常是全局变量，包含指针数组
// 搜索特征码定位

// 方法3: 使用 UE4SS 工具
// 自动定位 GNames 和 GObjects
```

### UE4SS 工具

```
UE4SS (Unreal Engine 4 Scripting System):
- github.com/UE4SS-RE/RE-UE4SS

功能:
- 自动定位 GNames/GObjects
- 提供 Lua 脚本接口
- 支持 UE4/UE5
- 可以遍历所有 UObject
- 支持 Hook UE4 函数

使用方法:
1. 下载 UE4SS
2. 将 xinput1_3.dll 放到游戏目录
3. 运行游戏
4. UE4SS 自动注入并提供脚本接口
```

### UE4 对象遍历

```python
# 使用 Frida 遍历 UE4 GNames
def dump_ue4_names(base_addr, gnames_offset):
    """遍历 UE4 GNames 表"""
    gnames_ptr = read_pointer(base_addr + gnames_offset)

    for chunk_idx in range(100):  # 遍历 chunks
        chunk_ptr = read_pointer(gnames_ptr + chunk_idx * 8)
        if not chunk_ptr:
            break

        for entry_idx in range(16384):  # 每个 chunk 的条目
            entry_ptr = read_pointer(chunk_ptr + entry_idx * 8)
            if not entry_ptr:
                continue

            # FNameEntry 的字符串偏移因版本而异
            name = read_string(entry_ptr + 0x10)
            if name:
                print(f"[{chunk_idx * 16384 + entry_idx}] {name}")
```

### UE4 反射系统

```
UE4 使用反射系统，可以通过名称动态查找:

UClass::FindClass("Blueprint'/Game/Player/BP_Player.BP_Player_C'")
UFunction::FindFunction("Function Engine.Actor.K2_SetActorLocation")

这意味着:
1. 可以通过字符串查找任意类和函数
2. 可以动态调用游戏函数
3. 蓝图编译后的字节码也可以分析
```

---

## Cocos2d-x

### 特征识别

```
Cocos2d-x 游戏特征:
- 存在 libcocos2d.so / cocos2d.dll
- 可能有 Lua/JS 脚本文件
- 资源文件通常在 assets/ 目录
```

### Lua 脚本提取

```python
# Cocos2d-x Lua 游戏的脚本通常被编译为字节码
# 使用 luadec 或 unluac 反编译

# 如果脚本未加密:
# 直接在 APK 的 assets/ 目录下找到 .lua 文件

# 如果脚本被编译为字节码:
# 使用 luadec 反编译

# 如果脚本被加密:
# 需要找到解密函数（通常在 libcocos2d.so 中）
# IDA 搜索 "xxtea" 或 "encrypt" 关键字
```

### Frida Hook Cocos2d-x

```javascript
// Hook Cocos2d-x 的 Lua 接口
Interceptor.attach(Module.findExportByName("libcocos2d.so", "luaL_loadbuffer"), {
    onEnter: function(args) {
        // args[1] = buffer (Lua 脚本内容)
        // args[2] = size
        var size = args[2].toInt32();
        if (size > 0 && size < 100000) {
            var script = Memory.readUtf8String(args[1], size);
            console.log("[Lua Script]\n" + script.substring(0, 500));
        }
    }
});

// Hook Cocos2d-x 的文件加载
Interceptor.attach(Module.findExportByName("libcocos2d.so", "CCFileUtils::getFileData"), {
    onEnter: function(args) {
        var filename = Memory.readUtf8String(args[0]);
        console.log("Loading file: " + filename);
    }
});
```

---

## 自研引擎通用分析

### 分析步骤

```
1. 引擎识别:
   - 搜索引擎特征字符串
   - 分析导入表（DirectX/OpenGL/Vulkan）
   - 查看资源文件格式

2. 渲染管线分析:
   - 找到 DirectX/OpenGL/Vulkan 初始化代码
   - 定义 Present/SwapBuffers 函数
   - 分析绘制调用流程

3. 对象系统分析:
   - 搜索构造/析构函数模式
   - 分析内存分配器
   - 还原对象继承关系

4. 资源系统分析:
   - 分析资源文件格式
   - 找到资源加载函数
   - 理解资源引用机制
```

### 常见模式

```
内存分配器:
- 自定义 malloc/free 包装
- 对象池 (Object Pool)
- 内存池 (Memory Pool)
- 分析分配器可以理解对象大小和布局

渲染管线:
- DX9: IDirect3DDevice9::EndScene
- DX11: IDXGISwapChain::Present
- DX12: IDXGISwapChain::Present
- OpenGL: wglSwapBuffers / eglSwapBuffers
- Vulkan: vkQueuePresentKHR
```

---

## 引擎识别方法

### 快速判断

```bash
# 查看游戏目录结构

# Unity:
# - global-metadata.dat
# - GameAssembly.dll (Windows) / libil2cpp.so (Android)
# - UnityPlayer.dll
# - *_Data/ 目录

# Unreal Engine:
# - .pak 资源文件
# - Engine/ 目录
# - UnrealEngine 相关 DLL

# Cocos2d-x:
# - libcocos2d.so
# - assets/ 下有 .lua 或 .jsc 文件
# - cocos2d 相关特征
```

### 通过导入表判断

```
# 用 Dependencies 或 IDA 查看导入表

Unity (IL2CPP):
- il2cpp 相关函数
- UnityPlayer.dll 导出

Unreal Engine:
- UE4 相关特征函数
- FMemory::Malloc 等

Cocos2d-x:
- cocos2d 命名空间的函数
- Lua 相关 API
```



## hook-techniques

# Hook 技术详解 (Hook Techniques)

## 目录

1. [Hook 概述](#hook-概述)
2. [Inline Hook](#inline-hook)
3. [IAT Hook](#iat-hook)
4. [EAT Hook](#eat-hook)
5. [VMT Hook](#vmt-hook)
6. [DLL 注入](#dll-注入)
7. [渲染 Hook](#渲染-hook)
8. [异常 Hook](#异常-hook)
9. [实战案例](#实战案例)

---

## Hook 概述

Hook（钩子）是拦截和修改函数调用的技术。核心思想：**在目标函数执行前/后插入自定义代码**。

### Hook 类型对比

| 类型 | 原理 | 难度 | 稳定性 | 适用场景 |
|------|------|------|--------|----------|
| Inline Hook | 修改函数入口指令 | 中 | 高 | 任意函数 |
| IAT Hook | 修改导入表指针 | 低 | 高 | 导入的 API |
| EAT Hook | 修改导出表指针 | 低 | 中 | 导出的函数 |
| VMT Hook | 修改虚函数表 | 低 | 高 | C++ 虚函数 |
| 异常 Hook | 利用异常处理 | 高 | 中 | 无修改检测 |

---

## Inline Hook

### 原理

在目标函数入口处用 `JMP` 指令跳转到自定义函数：

```
原始代码:                 Hook 后:
┌──────────────────┐     ┌──────────────────┐
│ push ebp          │     │ jmp MyHook        │  ← 5字节被覆盖
│ mov ebp, esp      │     │ nop               │
│ sub esp, 0x10     │     │ sub esp, 0x10     │
│ ...               │     │ ...               │
└──────────────────┘     └──────────────────┘

MyHook:
┌──────────────────┐
│ 保存寄存器         │
│ 执行自定义逻辑     │
│ 恢复被覆盖的指令   │
│ 调用原始函数       │
│ 恢复寄存器         │
│ 返回              │
└──────────────────┘
```

### x86 实现

```c
#include <windows.h>

// Hook 结构
typedef struct {
    BYTE original_bytes[5];    // 保存原始字节
    BYTE jmp_bytes[5];         // JMP 指令
    LPVOID target_addr;        // 目标函数地址
    LPVOID detour_addr;        // Hook 函数地址
    LPVOID trampoline;         // 跳板函数
} InlineHook;

// 创建跳板函数
LPVOID create_trampoline(LPVOID target, LPVOID detour) {
    // 分配可执行内存
    LPVOID trampoline = VirtualAlloc(NULL, 32, 
        MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    
    // 复制原始函数的前几条指令（至少5字节）
    // 需要处理指令边界，不能截断指令
    memcpy(trampoline, target, 5);
    
    // 添加跳回原始函数的 JMP
    BYTE* code = (BYTE*)trampoline + 5;
    code[0] = 0xE9;  // JMP
    *(DWORD*)(code + 1) = (DWORD)target + 5 - (DWORD)(code + 5);
    
    return trampoline;
}

// 安装 Hook
BOOL install_inline_hook(InlineHook* hook) {
    DWORD old_protect;
    
    // 保存原始字节
    memcpy(hook->original_bytes, hook->target_addr, 5);
    
    // 创建跳板
    hook->trampoline = create_trampoline(hook->target_addr, hook->detour_addr);
    
    // 修改内存保护
    VirtualProtect(hook->target_addr, 5, PAGE_EXECUTE_READWRITE, &old_protect);
    
    // 写入 JMP 指令
    BYTE* code = (BYTE*)hook->target_addr;
    code[0] = 0xE9;  // JMP
    *(DWORD*)(code + 1) = (DWORD)hook->detour_addr - (DWORD)hook->target_addr - 5;
    
    // 恢复内存保护
    VirtualProtect(hook->target_addr, 5, old_protect, &old_protect);
    
    return TRUE;
}

// 卸载 Hook
BOOL uninstall_inline_hook(InlineHook* hook) {
    DWORD old_protect;
    VirtualProtect(hook->target_addr, 5, PAGE_EXECUTE_READWRITE, &old_protect);
    memcpy(hook->target_addr, hook->original_bytes, 5);
    VirtualProtect(hook->target_addr, 5, old_protect, &old_protect);
    VirtualFree(hook->trampoline, 0, MEM_RELEASE);
    return TRUE;
}
```

### x64 注意事项

```
64位程序的地址空间很大，JMP 的 32 位相对偏移可能不够用。
需要使用间接跳转:

方法1: JMP [RIP+0]
       8字节绝对地址

方法2: MOV RAX, addr
       JMP RAX
       共12字节

推荐使用库: MinHook, Detours, PolyHook
```

### 使用 MinHook（推荐）

```c
#include <MinHook.h>

// 原始函数指针
typedef int (WINAPI *MessageBoxW_t)(HWND, LPCWSTR, LPCWSTR, UINT);
MessageBoxW_t fpMessageBoxW = NULL;

// Hook 函数
int WINAPI MessageBoxW_Hook(HWND hWnd, LPCWSTR lpText, LPCWSTR lpCaption, UINT uType) {
    // 修改参数
    lpText = L"Hooked!";
    
    // 调用原始函数
    return fpMessageBoxW(hWnd, lpText, lpCaption, uType);
}

// 安装 Hook
void install_hook() {
    MH_Initialize();
    MH_CreateHookApi(L"user32", "MessageBoxW", &MessageBoxW_Hook, (LPVOID*)&fpMessageBoxW);
    MH_EnableHook(MH_ALL_HOOKS);
}

// 卸载 Hook
void remove_hook() {
    MH_DisableHook(MH_ALL_HOOKS);
    MH_Uninitialize();
}
```

---

## IAT Hook

### 原理

IAT（导入地址表）存储程序导入的外部函数地址。修改 IAT 中的指针即可 Hook：

```
IAT 表:
┌─────────────────────────────────┐
│ MessageBoxW → 0x7FFE1234        │  ← 原始地址
│ CreateFileW → 0x7FFE5678        │
│ ...                             │
└─────────────────────────────────┘

Hook 后:
┌─────────────────────────────────┐
│ MessageBoxW → MyHookFunc        │  ← 指向我们的函数
│ CreateFileW → 0x7FFE5678        │
│ ...                             │
└─────────────────────────────────┘
```

### 实现

```c
#include <windows.h>

BOOL iat_hook(HMODULE hModule, const char* dll_name, const char* func_name, LPVOID new_func) {
    // 获取导入表
    ULONG size;
    PIMAGE_IMPORT_DESCRIPTOR import_desc = (PIMAGE_IMPORT_DESCRIPTOR)
        ImageDirectoryEntryToData(hModule, TRUE, IMAGE_DIRECTORY_ENTRY_IMPORT, &size);
    
    if (!import_desc) return FALSE;
    
    // 遍历导入表
    while (import_desc->Name) {
        char* module_name = (char*)((BYTE*)hModule + import_desc->Name);
        
        if (_stricmp(module_name, dll_name) == 0) {
            // 找到目标 DLL
            PIMAGE_THUNK_DATA thunk = (PIMAGE_THUNK_DATA)
                ((BYTE*)hModule + import_desc->FirstThunk);
            
            while (thunk->u1.Function) {
                FARPROC* func_ptr = (FARPROC*)&thunk->u1.Function;
                
                if (*func_ptr == GetProcAddress(GetModuleHandleA(dll_name), func_name)) {
                    // 找到目标函数，修改 IAT
                    DWORD old_protect;
                    VirtualProtect(func_ptr, sizeof(FARPROC), PAGE_READWRITE, &old_protect);
                    *func_ptr = new_func;
                    VirtualProtect(func_ptr, sizeof(FARPROC), old_protect, &old_protect);
                    return TRUE;
                }
                thunk++;
            }
        }
        import_desc++;
    }
    return FALSE;
}

// 使用示例
int WINAPI MessageBoxW_Hook(HWND hWnd, LPCWSTR lpText, LPCWSTR lpCaption, UINT uType) {
    return MessageBoxW(hWnd, L"Hooked by IAT!", lpCaption, uType);
}

// 在 DllMain 中安装
iat_hook(GetModuleHandle(NULL), "user32.dll", "MessageBoxW", MessageBoxW_Hook);
```

---

## EAT Hook

### 原理

EAT（导出地址表）存储 DLL 导出函数的地址。修改 EAT 可以 Hook 所有调用该 DLL 的进程：

```c
BOOL eat_hook(HMODULE hModule, const char* func_name, LPVOID new_func, LPVOID* original_func) {
    // 获取导出表
    ULONG size;
    PIMAGE_EXPORT_DIRECTORY export_dir = (PIMAGE_EXPORT_DIRECTORY)
        ImageDirectoryEntryToData(hModule, FALSE, IMAGE_DIRECTORY_ENTRY_EXPORT, &size);
    
    if (!export_dir) return FALSE;
    
    DWORD* functions = (DWORD*)((BYTE*)hModule + export_dir->AddressOfFunctions);
    DWORD* names = (DWORD*)((BYTE*)hModule + export_dir->AddressOfNames);
    WORD* ordinals = (WORD*)((BYTE*)hModule + export_dir->AddressOfNameOrdinals);
    
    for (DWORD i = 0; i < export_dir->NumberOfNames; i++) {
        char* name = (char*)((BYTE*)hModule + names[i]);
        if (strcmp(name, func_name) == 0) {
            // 找到目标函数
            DWORD old_protect;
            DWORD func_rva = functions[ordinals[i]];
            
            if (original_func)
                *original_func = (BYTE*)hModule + func_rva;
            
            VirtualProtect(&functions[ordinals[i]], sizeof(DWORD), PAGE_READWRITE, &old_protect);
            functions[ordinals[i]] = (DWORD)new_func - (DWORD)hModule;  // 转为 RVA
            VirtualProtect(&functions[ordinals[i]], sizeof(DWORD), old_protect, &old_protect);
            
            return TRUE;
        }
    }
    return FALSE;
}
```

---

## VMT Hook

### 原理

C++ 虚函数通过虚函数表（VMT）调用。修改 VMT 中的函数指针即可 Hook：

```
对象内存:
┌────────────────┐
│ vtable_ptr ─────┼──→ VMT: [func1] [func2] [func3] ...
│ member1         │
│ member2         │
└────────────────┘

Hook 后:
VMT: [func1] [MyHook] [func3] ...
                  ↑
            被替换为我们的函数
```

### 实现

```c
class VmtHook {
public:
    void* object;          // 目标对象
    void** vtable;         // 原始虚表
    void** new_vtable;     // 新虚表
    int vfunc_count;       // 虚函数数量
    
    bool install(void* obj) {
        object = obj;
        vtable = *(void***)obj;
        
        // 计算虚函数数量
        vfunc_count = 0;
        while (vtable[vfunc_count]) vfunc_count++;
        
        // 创建新的虚表
        new_vtable = new void*[vfunc_count];
        memcpy(new_vtable, vtable, vfunc_count * sizeof(void*));
        
        // 替换对象的虚表指针
        *(void***)obj = new_vtable;
        
        return true;
    }
    
    bool hook(int index, void* new_func, void** original) {
        if (index >= vfunc_count) return false;
        *original = new_vtable[index];
        new_vtable[index] = new_func;
        return true;
    }
    
    void uninstall() {
        *(void***)object = vtable;
        delete[] new_vtable;
    }
};

// 使用示例
// Hook DirectX 的 Present 函数
VmtHook d3d_hook;
void* present_original;

HRESULT __stdcall Present_Hook(IDirect3DDevice9* pDevice, RECT* src, RECT* dst, 
                                HWND hWnd, void* pDirtyRegion) {
    // 在这里绘制 Overlay
    draw_overlay(pDevice);
    return ((HRESULT(__stdcall*)(IDirect3DDevice9*, RECT*, RECT*, HWND, void*))
            present_original)(pDevice, src, dst, hWnd, pDirtyRegion);
}

// 安装
d3d_hook.install(d3d_device);
d3d_hook.hook(17, Present_Hook, &present_original);  // Present 在 VMT 的第17位
```

---

## DLL 注入

### 注入方式对比

| 方式 | 原理 | 难度 | 检测难度 |
|------|------|------|----------|
| CreateRemoteThread | 远程线程调用 LoadLibrary | 低 | 低 |
| NtCreateThreadEx | 内核级线程创建 | 中 | 中 |
| APC 注入 | 异步过程调用 | 中 | 中 |
| SetWindowsHookEx | 消息钩子 | 低 | 低 |
| 反射注入 | 手动加载 DLL | 高 | 高 |

### CreateRemoteThread 注入

```c
BOOL inject_dll(DWORD pid, const char* dll_path) {
    // 打开目标进程
    HANDLE hProc = OpenProcess(PROCESS_ALL_ACCESS, FALSE, pid);
    if (!hProc) return FALSE;
    
    // 在目标进程分配内存
    LPVOID remote_mem = VirtualAllocEx(hProc, NULL, strlen(dll_path) + 1,
        MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE);
    if (!remote_mem) {
        CloseHandle(hProc);
        return FALSE;
    }
    
    // 写入 DLL 路径
    WriteProcessMemory(hProc, remote_mem, dll_path, strlen(dll_path) + 1, NULL);
    
    // 创建远程线程调用 LoadLibraryA
    HANDLE hThread = CreateRemoteThread(hProc, NULL, 0,
        (LPTHREAD_START_ROUTINE)GetProcAddress(GetModuleHandleA("kernel32.dll"), "LoadLibraryA"),
        remote_mem, 0, NULL);
    
    if (hThread) {
        WaitForSingleObject(hThread, INFINITE);
        CloseHandle(hThread);
    }
    
    VirtualFreeEx(hProc, remote_mem, 0, MEM_RELEASE);
    CloseHandle(hProc);
    return TRUE;
}
```

### 反射注入

```c
// DLL 自加载（不需要文件存在于磁盘）
// 在 DllMain 中实现自加载逻辑
BOOL WINAPI DllMain(HINSTANCE hinstDLL, DWORD fdwReason, LPVOID lpvReserved) {
    if (fdwReason == DLL_PROCESS_ATTACH) {
        // 初始化 Hook
        init_hooks();
    }
    return TRUE;
}

// 注入端：将 DLL 数据写入目标进程并执行
void reflective_inject(DWORD pid, BYTE* dll_data, DWORD dll_size) {
    HANDLE hProc = OpenProcess(PROCESS_ALL_ACCESS, FALSE, pid);
    
    // 分配内存
    LPVOID remote_mem = VirtualAllocEx(hProc, NULL, dll_size,
        MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    
    // 写入 DLL 数据
    WriteProcessMemory(hProc, remote_mem, dll_data, dll_size, NULL);
    
    // 计算入口点偏移（从 PE 头获取）
    DWORD entry_offset = get_entry_point_offset(dll_data);
    
    // 创建远程线程执行 DLL 入口
    CreateRemoteThread(hProc, NULL, 0,
        (LPTHREAD_START_ROUTINE)((BYTE*)remote_mem + entry_offset),
        remote_mem, 0, NULL);
    
    CloseHandle(hProc);
}
```

---

## 渲染 Hook

### DirectX 9 Hook

```c
#include <d3d9.h>

// 获取 D3D9 设备的 VMT
void** get_d3d9_vmt() {
    // 创建临时 D3D 设备
    IDirect3D9* d3d = Direct3DCreate9(D3D_SDK_VERSION);
    D3DPRESENT_PARAMETERS pp = {};
    pp.Windowed = TRUE;
    pp.SwapEffect = D3DSWAPEFFECT_DISCARD;
    pp.hDeviceWindow = GetDesktopWindow();
    
    IDirect3DDevice9* device;
    d3d->CreateDevice(D3DADAPTER_DEFAULT, D3DDEVTYPE_HAL, pp.hDeviceWindow,
        D3DCREATE_SOFTWARE_VERTEXPROCESSING, &pp, &device);
    
    void** vmt = *(void***)device;
    
    device->Release();
    d3d->Release();
    
    return vmt;
}

// Hook EndScene (VMT index 42)
typedef HRESULT(__stdcall* EndScene_t)(IDirect3DDevice9*);
EndScene_t oEndScene = NULL;

HRESULT __stdcall EndScene_Hook(IDirect3DDevice9* pDevice) {
    // 初始化 ImGui（如果还没初始化）
    static bool initialized = false;
    if (!initialized) {
        ImGui::CreateContext();
        ImGui_ImplWin32_Init(GetActiveWindow());
        ImGui_ImplDX9_Init(pDevice);
        initialized = true;
    }
    
    // 开始新帧
    ImGui_ImplDX9_NewFrame();
    ImGui_ImplWin32_NewFrame();
    ImGui::NewFrame();
    
    // 绘制菜单/ESP
    draw_menu();
    draw_esp();
    
    // 渲染
    ImGui::EndFrame();
    ImGui::Render();
    ImGui_ImplDX9_RenderDrawData(ImGui::GetDrawData());
    
    return oEndScene(pDevice);
}
```

### OpenGL Hook

```c
#include <GL/gl.h>
#include <detours.h>

// Hook wglSwapBuffers（在缓冲区交换时绘制）
typedef BOOL(WINAPI* wglSwapBuffers_t)(HDC);
wglSwapBuffers_t owglSwapBuffers = NULL;

BOOL WINAPI wglSwapBuffers_Hook(HDC hdc) {
    // 保存 OpenGL 状态
    glPushAttrib(GL_ALL_ATTRIB_BITS);
    glPushMatrix();
    
    // 切换到 2D 绘制模式
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    glOrtho(0, screen_width, screen_height, 0, -1, 1);
    glMatrixMode(GL_MODELVIEW);
    glLoadIdentity();
    
    // 禁用深度测试
    glDisable(GL_DEPTH_TEST);
    
    // 绘制 ESP
    draw_esp_2d();
    
    // 恢复 OpenGL 状态
    glPopMatrix();
    glPopAttrib();
    
    return owglSwapBuffers(hdc);
}
```

---

## 异常 Hook

### 原理

利用调试寄存器（DR0-DR3）设置硬件断点，通过异常处理拦截：

```c
#include <windows.h>

// 设置硬件断点
void set_hw_breakpoint(HANDLE hThread, LPVOID addr, int reg) {
    CONTEXT ctx = {};
    ctx.ContextFlags = CONTEXT_DEBUG_REGISTERS;
    GetThreadContext(hThread, &ctx);
    
    switch (reg) {
        case 0: ctx.Dr0 = (DWORD_PTR)addr; break;
        case 1: ctx.Dr1 = (DWORD_PTR)addr; break;
        case 2: ctx.Dr2 = (DWORD_PTR)addr; break;
        case 3: ctx.Dr3 = (DWORD_PTR)addr; break;
    }
    
    // 设置条件：执行时触发
    ctx.Dr7 |= (1 << (reg * 2));           // 局部启用
    ctx.Dr7 |= (0 << (16 + reg * 4));      // 条件：执行
    ctx.Dr7 |= (0 << (18 + reg * 4));      // 长度：1字节
    
    SetThreadContext(hThread, &ctx);
}

// VEH 异常处理
LONG WINAPI vectored_handler(EXCEPTION_POINTERS* ep) {
    if (ep->ExceptionRecord->ExceptionCode == EXCEPTION_SINGLE_STEP) {
        // 检查是否是我们的断点
        if (ep->ContextRecord->Dr6 & 1) {  // DR0 触发
            // 执行自定义逻辑
            handle_hook(ep);
            
            // 设置单步以在执行原始指令后恢复
            ep->ContextRecord->EFlags |= 0x100;  // TF 标志
            return EXCEPTION_CONTINUE_EXECUTION;
        }
        
        // 单步执行后的恢复
        if (ep->ContextRecord->EFlags & 0x100) {
            // 重新设置硬件断点
            set_hw_breakpoint(GetCurrentThread(), hook_addr, 0);
            ep->ContextRecord->EFlags &= ~0x100;
            return EXCEPTION_CONTINUE_EXECUTION;
        }
    }
    return EXCEPTION_CONTINUE_SEARCH;
}

// 安装
AddVectoredExceptionHandler(1, vectored_handler);
```

---

## 实战案例

### 案例：Hook DirectX 绘制 ESP

```
1. 创建一个 D3D9 临时设备获取 VMT
2. Hook EndScene 函数（VMT index 42）
3. 在 Hook 函数中初始化 ImGui
4. 绘制 ESP 框、血条、距离等信息
5. 打包为 DLL，注入到游戏进程
```

### 案例：Hook 游戏伤害函数

```
1. IDA 分析找到伤害计算函数地址
2. 使用 MinHook 创建 Inline Hook
3. 在 Hook 中修改伤害值:
   - 原始伤害 * 倍率
   - 或直接返回固定值
4. 打包为 DLL 注入游戏
```

### 案例：Hook 网络发送函数

```
1. Hook send/WSASend 函数
2. 在 Hook 中记录或修改发送的数据
3. 实现协议分析或自动发送功能
```



## libmem-guide

# libmem 库使用指南

## 概述

libmem 是一个高级游戏黑客库，支持 C、C++、Rust 和 Python。提供进程操作、内存读写、模式扫描、Hook、汇编/反汇编等功能。

**GitHub:** https://github.com/rdbo/libmem (1.2k stars)
**支持平台:** Windows / Linux / FreeBSD (x86/x64)

## 安装

### Python
```bash
pip install libmem
```

### C++ (CMake)
```cmake
include(FetchContent)
FetchContent_Declare(libmem-config
    URL "https://raw.githubusercontent.com/rdbo/libmem/config-v1/libmem-config.cmake"
    DOWNLOAD_NO_EXTRACT TRUE)
FetchContent_MakeAvailable(libmem-config)
set(CMAKE_PREFIX_PATH "${libmem-config_SOURCE_DIR}" "${CMAKE_PREFIX_PATH}")
set(LIBMEM_DOWNLOAD_VERSION "5.1.4")
find_package(libmem CONFIG REQUIRED)
target_link_libraries(your_target PRIVATE libmem::libmem)
```

### Rust
```toml
# Cargo.toml
[dependencies]
libmem = "5"
```

## 核心 API

### 进程操作

```python
from libmem import *

# 查找进程
process = find_process("game.exe")
print(f"PID: {process.pid}, Name: {process.name}")

# 枚举所有进程
for proc in enum_processes():
    print(f"{proc.pid}: {proc.name}")

# 检查进程是否存活
if is_process_alive(process):
    print("Process is running")
```

### 模块操作

```python
# 查找模块
module = find_module_ex(process, "game.dll")
print(f"Base: {hex(module.base)}, Size: {module.size}")

# 枚举所有模块
for mod in enum_modules_ex(process):
    print(f"{mod.name} @ {hex(mod.base)}")

# 查找符号地址
addr = find_symbol_address(module, "get_player_health")
print(f"get_player_health @ {hex(addr)}")
```

### 内存读写

```python
# 读取内存
health = read_memory_ex(process, health_addr, 4)  # 读取 4 字节
health_int = int.from_bytes(health, 'little')
print(f"Health: {health_int}")

# 写入内存
new_health = int(999).to_bytes(4, 'little')
write_memory_ex(process, health_addr, new_health)

# 深度指针追踪
# base + offset1 -> ptr1 + offset2 -> ptr2 + offset3 -> final_addr
final_addr = deep_pointer_ex(process, module.base + 0x1234, [0x10, 0x20, 0x30])
```

### 模式扫描

```python
# 签名扫描（查找特征码）
# ?? 表示通配符
pattern = "55 8B EC 83 E4 F8 ?? ?? ?? ?? ?? ?? 56 8B F1"
addr = sig_scan_ex(process, pattern, module.base, module.size)
print(f"Found pattern at: {hex(addr)}")

# 数据扫描
data = b"\x89\x5C\x24\x08"
addr = data_scan_ex(process, data, module.base, module.size)
```

### Hook 操作

```python
# C++ 示例（Python 版 Hook 支持有限）
# Inline Hook
"""
#include <libmem/libmem.h>

void hooked_function(int arg1) {
    printf("Hooked! arg1=%d\n", arg1);
    // 调用原函数
    original_function(arg1);
}

// 安装 Hook
lm_address_t target = LM_FindSymbolAddress(&module, "target_function");
LM_HookCode(target, (lm_address_t)hooked_function, &trampoline);
"""

# Python 版替代方案：使用 frida
# pip install frida-tools
```

### 汇编/反汇编

```python
# 汇编
payload = assemble("mov eax, 1; ret", 64)  # x64
print(f"Assembled: {payload.hex()}")

# 反汇编
code = bytes([0x55, 0x48, 0x89, 0xE5])
instructions = disassemble(code, 64, 0)
for inst in instructions:
    print(f"{hex(inst.address)}: {inst.mnemonic} {inst.op_str}")
```

## 实战示例

### 无限生命值

```python
from libmem import *
import time

process = find_process("game.exe")
module = find_module_ex(process, "game.exe")

# 方法1：直接地址（需要先用 CE 找到地址）
health_addr = module.base + 0x1A3B5C  # 偏移地址

while True:
    write_memory_ex(process, health_addr, int(999).to_bytes(4, 'little'))
    time.sleep(0.1)
```

### 指针链追踪

```python
from libmem import *

process = find_process("game.exe")
module = find_module_ex(process, "game.exe")

# CE 找到的指针链: game.exe+0x1A3B5C -> +0x10 -> +0x20 -> +0x30
health_ptr = deep_pointer_ex(
    process,
    module.base + 0x1A3B5C,
    [0x10, 0x20, 0x30]
)

# 读取生命值
health = int.from_bytes(read_memory_ex(process, health_ptr, 4), 'little')
print(f"Health: {health}")
```

### 特征码扫描 + 修改

```python
from libmem import *

process = find_process("game.exe")
module = find_module_ex(process, "game.exe")

# 找到"扣血"函数的特征码
damage_pattern = "55 8B EC 83 E4 F8 83 EC 10 56 8B F1"
damage_func = sig_scan_ex(process, damage_pattern, module.base, module.size)

if damage_func:
    # NOP 掉扣血指令（用 0x90 填充）
    nop_bytes = b"\x90" * 5  # NOP 5 字节（一条 call 指令的长度）
    write_memory_ex(process, damage_func + 0x15, nop_bytes)
    print("Damage function patched!")
```

## C++ 完整示例

```cpp
#include <libmem/libmem.hpp>
#include <iostream>

using namespace libmem;

int main() {
    // 查找进程
    auto process = FindProcess("game.exe");
    if (!process.has_value()) {
        std::cerr << "Process not found" << std::endl;
        return 1;
    }

    // 查找模块
    auto module = FindModuleEx(&process.value(), "game.dll");
    if (!module.has_value()) {
        std::cerr << "Module not found" << std::endl;
        return 1;
    }

    // 签名扫描
    auto addr = SigScanEx(&process.value(),
        "55 8B EC ?? ?? ?? 56 8B F1",
        module.value().base,
        module.value().size);

    if (addr.has_value()) {
        std::cout << "Found at: " << std::hex << addr.value() << std::endl;

        // 读取内存
        int health = 0;
        ReadMemoryEx(&process.value(), addr.value(), &health, sizeof(health));
        std::cout << "Health: " << health << std::endl;

        // 写入内存
        int new_health = 999;
        WriteMemoryEx(&process.value(), addr.value(), &new_health, sizeof(new_health));
    }

    return 0;
}
```

## 常见问题

**Q: 找不到进程？**
A: 确保以管理员权限运行，游戏可能需要管理员权限才能访问。

**Q: 写入内存失败？**
A: 使用 `ProtMemoryEx` 先修改内存保护属性为可写。

**Q: 特征码扫描找不到？**
A: 特征码可能因游戏版本不同而变化，需要重新用 CE/x64dbg 分析。

**Q: 指针链失效？**
A: 游戏更新后指针链可能变化，需要用 CE 重新扫描。



## memory-rw

# 内存读写详解 (Memory R/W)

## 目录

1. [基础概念](#基础概念)
2. [Cheat Engine 思路](#cheat-engine-思路)
3. [指针链与基址定位](#指针链与基址定位)
4. [API 读写实现](#api-读写实现)
5. [驱动级读写](#驱动级读写)
6. [数据类型与结构体还原](#数据类型与结构体还原)
7. [实战案例](#实战案例)

---

## 基础概念

游戏运行时，所有数据（血量、坐标、物品、技能CD等）都存储在进程的虚拟内存空间中。内存读写就是**定位这些数据的地址，然后读取或修改它们**。

### 关键术语

| 术语 | 含义 |
|------|------|
| 基址 (Base Address) | 模块加载的起始地址，通常不变 |
| 偏移 (Offset) | 相对于基址的位移量 |
| 指针 (Pointer) | 存储另一个地址的地址 |
| 指针链 (Pointer Chain) | 多级指针的追踪路径 |
| 静态地址 | 由基址+偏移计算得出，相对稳定 |
| 动态地址 | 每次运行都变化的地址 |
| AOB (Array of Bytes) | 字节数组，用于特征码搜索 |

### Windows 内存布局

```
0x00000000 - 0x0000FFFF  NULL 页面（不可访问）
0x00010000 - 0x7FFEFFFF  用户空间（游戏数据在此）
0x7FFF0000 - 0x7FFFFFFF  用户空间顶部
0x80000000 - 0xFFFFFFFF  内核空间（32位）
```

64位进程的用户空间扩展到 `0x00007FFFFFFFFFFF`。

---

## Cheat Engine 思路

CE 的扫描流程是内存修改的标准方法论：

### 精确值扫描

```
1. 知道目标值（如血量 = 100）
2. 首次扫描：搜索值为 100 的地址 → 得到大量结果
3. 回到游戏，让血量变化（如受伤变为 80）
4. 再次扫描：在上次结果中搜索值为 80 的地址 → 结果大幅减少
5. 重复步骤 3-4，直到只剩 1-2 个地址
```

### 模糊扫描

当不知道精确值时：

```
1. 首次扫描：记录所有当前值
2. 回到游戏让值变化
3. 再次扫描：选择"增加了"/"减少了"/"变化了"
4. 逐步缩小范围
```

### 特征码扫描 (AOB Scan)

当需要跨版本兼容时，用特征码代替硬编码地址：

```python
# 特征码示例：找到某个函数的入口
# 原始字节: 55 8B EC 83 E4 F8 83 EC 10 53 56 8B F1
# 通配符:   55 8B EC ?? ?? ?? ?? ?? ?? 53 56 8B F1

# Python 实现 AOB 扫描
def aob_scan(process_handle, pattern, mask):
    """在目标进程中扫描特征码"""
    pattern_bytes = bytes.fromhex(pattern.replace(' ', ''))
    # 遍历内存区域
    address = 0
    while address < 0x7FFFFFFFFFFF:
        try:
            mbi = VirtualQueryEx(process_handle, address)
            if mbi.State == MEM_COMMIT and mbi.Protect & (PAGE_READWRITE | PAGE_EXECUTE_READWRITE):
                data = ReadProcessMemory(process_handle, address, mbi.RegionSize)
                offset = pattern_match(data, pattern_bytes, mask)
                if offset != -1:
                    return address + offset
        except:
            pass
        address += mbi.RegionSize
    return None
```

---

## 指针链与基址定位

### 为什么需要指针

游戏中的对象通常通过多级指针引用：

```
基址 (静态) → 偏移1 → 偏移2 → 偏移3 → 实际数据
[game.exe+0x1A3F50] → [+0x10] → [+0x28] → [+0x4] → 血量
```

基址是模块加载地址 + 固定偏移，每次运行都不会变。

### 指针追踪步骤

```
1. 找到目标数据的动态地址（如 0x12345678 存储血量）
2. 在 CE 中搜索"哪些地址存储了 0x12345678"
3. 找到一个来自静态模块的指针（如 game.exe 模块内）
4. 记录偏移链：[game.exe+0x1A3F50]+0x10+0x28+0x4
5. 验证：重启游戏后用指针链访问，值是否正确
```

### 多级指针的 C 读写

```c
// 通过指针链读取最终值
uintptr_t read_pointer_chain(HANDLE hProc, uintptr_t base, 
                              const uintptr_t* offsets, int count) {
    uintptr_t addr = base;
    for (int i = 0; i < count; i++) {
        ReadProcessMemory(hProc, (LPCVOID)addr, &addr, sizeof(addr), NULL);
        addr += offsets[i];
    }
    return addr;
}

// 使用示例
uintptr_t base = GetModuleBaseAddress("game.exe") + 0x1A3F50;
uintptr_t offsets[] = {0x10, 0x28, 0x4};
uintptr_t health_addr = read_pointer_chain(hProc, base, offsets, 3);

int health;
ReadProcessMemory(hProc, (LPCVOID)health_addr, &health, sizeof(health), NULL);
printf("血量: %d\n", health);
```

---

## API 读写实现

### Windows API

```c
#include <windows.h>
#include <tlhelp32.h>

// 获取进程 ID
DWORD GetProcessIdByName(const char* processName) {
    HANDLE snapshot = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0);
    PROCESSENTRY32 pe = { .dwSize = sizeof(pe) };
    
    if (Process32First(snapshot, &pe)) {
        do {
            if (strcmp(pe.szExeFile, processName) == 0) {
                CloseHandle(snapshot);
                return pe.th32ProcessID;
            }
        } while (Process32Next(snapshot, &pe));
    }
    CloseHandle(snapshot);
    return 0;
}

// 获取模块基址
uintptr_t GetModuleBaseAddress(DWORD pid, const char* moduleName) {
    HANDLE snapshot = CreateToolhelp32Snapshot(TH32CS_SNAPMODULE | TH32CS_SNAPMODULE32, pid);
    MODULEENTRY32 me = { .dwSize = sizeof(me) };
    
    if (Module32First(snapshot, &me)) {
        do {
            if (strcmp(me.szModule, moduleName) == 0) {
                CloseHandle(snapshot);
                return (uintptr_t)me.modBaseAddr;
            }
        } while (Module32Next(snapshot, &me));
    }
    CloseHandle(snapshot);
    return 0;
}

// 读取内存
template<typename T>
T ReadMemory(HANDLE hProc, uintptr_t address) {
    T value;
    ReadProcessMemory(hProc, (LPCVOID)address, &value, sizeof(T), NULL);
    return value;
}

// 写入内存
template<typename T>
BOOL WriteMemory(HANDLE hProc, uintptr_t address, T value) {
    return WriteProcessMemory(hProc, (LPVOID)address, &value, sizeof(T), NULL);
}
```

### Python 实现（pymem）

```python
import pymem
import pymem.process

# 连接进程
pm = pymem.Pymem("game.exe")

# 获取模块基址
module = pymem.process.module_from_name(pm.process_handle, "game.exe")
base_addr = module.lpBaseOfDll

# 读写内存
health_addr = base_addr + 0x1A3F50
health = pm.read_int(health_addr)
print(f"血量: {health}")

# 写入新值
pm.write_int(health_addr, 9999)
```

---

## 驱动级读写

当游戏有反调试保护时，用户态 API 可能被拦截，需要使用驱动级读写。

### 原理

```
用户态: ReadProcessMemory → NtReadVirtualMemory → 内核态
驱动态: 直接调用内核 API (MmCopyVirtualMemory)，绕过用户态检测
```

### 通信方式

```
应用层 ←→ IOCTL ←→ 驱动层
应用层 ←→ 共享内存 ←→ 驱动层
应用层 ←→ MDL ←→ 驱动层
```

详见 `driver-dev.md` 文档。

---

## 数据类型与结构体还原

### 常见游戏数据类型

| 数据 | 类型 | 大小 | 特征 |
|------|------|------|------|
| 血量/蓝量 | int / float | 4字节 | 通常为整数或浮点 |
| 坐标 (x,y,z) | float[3] | 12字节 | 三个连续浮点数 |
| 朝向/角度 | float | 4字节 | 范围 0-360 或 -180~180 |
| 状态标志 | int / byte | 1-4字节 | 位标志或枚举值 |
| 字符串 | char[] / wchar[] | 变长 | 以 null 结尾 |

### 结构体还原方法

```
1. 找到对象基址
2. 逐个偏移读取数据，观察值的变化
3. 根据数据类型和大小推断字段
4. 在 IDA 中对照反编译代码验证
5. 逐步还原完整结构体
```

```c
// 还原的游戏角色结构体示例
struct GamePlayer {
    char pad_0[0x10];           // +0x00  未知填充
    int health;                 // +0x10  当前血量
    int max_health;             // +0x14  最大血量
    float position[3];          // +0x18  坐标 (x, y, z)
    float rotation;             // +0x24  朝向角度
    int team_id;                // +0x28  队伍ID
    char pad_2C[0x4];           // +0x2C  填充
    wchar_t name[16];           // +0x30  角色名
    // ... 更多字段
};
```

---

## 实战案例

### 案例：定位 FPS 游戏的血量

```
目标: 找到玩家血量的内存地址

步骤:
1. CE 附加游戏进程
2. 当前血量 100，首次扫描 Exact Value = 100
3. 回到游戏被打一下，血量变 90
4. CE 再次扫描 Exact Value = 90
5. 重复几次后锁定地址 0x2A3F8000
6. CE "Find out what writes to this address"
7. 被打时显示: mov [esi+10], eax
8. esi = 角色对象基址，+0x10 = 血量偏移
9. 追踪 esi 的来源，找到静态指针链
10. 验证：重启后指针链仍指向正确血量
```

### 案例：坐标修改（瞬移）

```c
// 找到坐标结构后，直接写入目标坐标
float target_pos[3] = {100.0f, 50.0f, 200.0f};
uintptr_t pos_addr = player_base + 0x18;
WriteProcessMemory(hProc, (LPVOID)pos_addr, target_pos, sizeof(target_pos), NULL);
```

### 案例：特征码跨版本兼容

```python
# 不同游戏版本的地址会变，但特征码通常不变
# 找到特征码后，通过相对偏移计算目标地址

def find_pattern_and_read(pm, module, pattern, offsets):
    """扫描特征码并读取指针链"""
    addr = pm.pattern_scan_module(pattern, module)
    if not addr:
        return None
    
    result = addr
    for offset in offsets:
        result = pm.read_longlong(result) + offset
    return result
```



## platform-console

# 主机平台特化 (Platform Console)

## 概述

主机游戏逆向的难度较高，因为：
- 系统封闭，需要自制系统或漏洞才能运行自定义代码
- 硬件架构特殊（Cell、ARM 等）
- 有完善的加密和签名机制

## PlayStation

### PS4/PS5

```
前提条件:
- 需要特定固件版本的漏洞
- 安装自制系统 (HEN / Mira)

工具:
- IDA Pro (支持 MIPS/ARM 架构)
- PS4 SDK (自制)
- Apollo Save Tool — 存档编辑
- PS4 Cheater — 内存搜索

存档修改:
1. 导出存档到 USB
2. 用 Apollo 或 Save Wizard 解密
3. 修改存档数据
4. 重新加密并导入
```

## Xbox

### Xbox One/Series

```
开发模式:
- Xbox 支持开发者模式，可以侧载应用
- 需要开发者账号 ($19/年)

逆向难度:
- 系统安全性较高
- 漏洞较少
- 主要通过存档修改或网络协议分析
```

## Nintendo Switch

### Switch 逆向

```
前提条件:
- 需要早期固件的硬件漏洞 (RCM)
- 或软破漏洞

工具:
- Atmosphere — 自制系统
- EdiZon — 内存编辑和存档管理
- Switch Toolbox — 资源文件分析
- nxDumpTool — 游戏 dump

内存修改:
1. 进入 RCM 模式
2. 注入 Atmosphere payload
3. 运行游戏
4. 使用 EdiZon 搜索和修改内存

存档修改:
1. 使用 Checkpoint 导出存档
2. 分析存档格式
3. 修改数据
4. 导入存档
```

## 通用存档修改

### 存档解密

```python
# 通用存档分析流程
def analyze_save(file_path):
    """分析存档文件"""
    with open(file_path, 'rb') as f:
        data = f.read()
    
    # 1. 检查文件头
    magic = data[:4]
    print(f"Magic: {magic}")
    
    # 2. 检查是否加密
    entropy = calculate_entropy(data)
    if entropy > 7.5:
        print("文件可能是加密的")
    
    # 3. 搜索已知模式
    # 金币、等级、经验值等
    
    # 4. 尝试常见加密
    # XOR, AES, Blowfish 等
```

### 通用内存搜索

```
主机内存搜索思路:
1. 使用自制系统的内存查看器
2. 搜索已知值（类似 CE 的精确搜索）
3. 分析数据结构
4. 修改并验证
```

## 云游戏逆向

### 云游戏特点

```
云游戏的特殊性:
- 游戏运行在服务器，只有视频流传输到客户端
- 无法直接修改游戏内存
- 只能分析视频流和输入协议

可做的:
1. 分析视频流协议（通常是 WebRTC 或自定义协议）
2. 分析输入协议（键鼠/手柄映射）
3. 图像识别 + 自动化输入
4. 视频流解码和分析
```

## 工具汇总

```
通用工具:
- IDA Pro — 多架构反汇编
- Ghidra — 免费，支持多架构
- HxD — 十六进制编辑器
- Cheat Engine — 内存搜索（PC 和模拟器）

主机专用:
- PS4: PS4 Cheater, Apollo Save Tool
- Switch: EdiZon, Checkpoint, Switch Toolbox
- Xbox: 有限的工具支持

模拟器:
- RPCS3 (PS3)
- Yuzu/Ryujinx (Switch)
- Xenia (Xbox 360)
- 模拟器上可以使用 PC 的逆向工具
```



## platform-mobile

# 手游平台特化 (Platform Mobile)

## Android 逆向

### 工具链

```
APK 分析:
- jadx — APK 反编译为 Java 源码
- apktool — 资源文件解包
- JEB — 商业级反编译器
- Android Studio — 调试和分析

动态分析:
- Frida — 动态插桩框架
- Xposed — Java 层 Hook 框架
- Magisk — Root 管理
- LSPosed — 新一代 Xposed 框架

Native 分析:
- IDA Pro / Ghidra — so 文件分析
- Il2CppDumper — Unity IL2CPP 分析
```

### Frida 基础

```bash
# 安装
pip install frida-tools

# 在手机上运行 frida-server
adb push frida-server /data/local/tmp/
adb shell "chmod 755 /data/local/tmp/frida-server"
adb shell "/data/local/tmp/frida-server &"

# 列出进程
frida-ps -U

# 附加到应用
frida -U -f com.game.package -l script.js
```

### Frida Hook Java 层

```javascript
// Hook Java 方法
Java.perform(function() {
    // 获取类
    var PlayerClass = Java.use("com.game.Player");
    
    // Hook 方法
    PlayerClass.getHealth.implementation = function() {
        console.log("getHealth called");
        var result = this.getHealth();
        console.log("Original health: " + result);
        return 9999;  // 修改返回值
    };
    
    // Hook 构造函数
    PlayerClass.$init.overload('java.lang.String').implementation = function(name) {
        console.log("Player created: " + name);
        this.$init(name);
    };
    
    // Hook 重载方法
    PlayerClass.attack.overload('int').implementation = function(damage) {
        console.log("Attack damage: " + damage);
        this.attack(damage * 10);  // 10倍伤害
    };
    
    // 枚举所有方法
    var methods = PlayerClass.class.getDeclaredMethods();
    for (var i = 0; i < methods.length; i++) {
        console.log("Method: " + methods[i].getName());
    }
});
```

### Frida Hook Native 层

```javascript
// Hook native 函数
Interceptor.attach(Module.findExportByName("libil2cpp.so", "Player_GetHealth"), {
    onEnter: function(args) {
        console.log("Player_GetHealth called");
        // args[0] = this pointer
    },
    onLeave: function(retval) {
        console.log("Original health: " + retval.toInt32());
        retval.replace(9999);  // 修改返回值
    }
});

// Hook 任意地址
var baseAddr = Module.findBaseAddress("libil2cpp.so");
var targetFunc = baseAddr.add(0x123456);  // 函数偏移

Interceptor.attach(targetFunc, {
    onEnter: function(args) {
        console.log("arg0: " + args[0].toInt32());
        console.log("arg1: " + args[1].toInt32());
        console.log("arg2: " + Memory.readUtf8String(args[2]));
    },
    onLeave: function(retval) {
        retval.replace(1);  // 修改返回值
    }
});
```

### Unity IL2CPP 分析

```bash
# 使用 Il2CppDumper
# 1. 从 APK 中提取:
#    - lib/arm64-v8a/libil2cpp.so
#    - assets/bin/Data/Managed/Metadata/global-metadata.dat

# 2. 运行 Il2CppDumper
Il2CppDumper.exe libil2cpp.so global-metadata.dat output/

# 3. 输出:
#    - dump.cs — 所有类和方法声明
#    - script.json — 方法地址映射（可导入 IDA/Ghidra）

# 4. 在 Ghidra 中导入 script.json 自动标注函数名
```

```javascript
// Frida Hook IL2CPP 函数
// 通过方法名查找地址
function hook_il2cpp_method(class_name, method_name, callback) {
    var il2cpp = Process.findModuleByName("libil2cpp.so");
    
    // 使用 il2cpp API 获取方法
    var il2cpp_domain_get = new NativeFunction(
        Module.findExportByName("libil2cpp.so", "il2cpp_domain_get"),
        'pointer', []);
    var il2cpp_class_from_name = new NativeFunction(
        Module.findExportByName("libil2cpp.so", "il2cpp_class_from_name"),
        'pointer', ['pointer', 'pointer', 'pointer']);
    var il2cpp_class_get_method_from_name = new NativeFunction(
        Module.findExportByName("libil2cpp.so", "il2cpp_class_get_method_from_name"),
        'pointer', ['pointer', 'pointer', 'int']);
    
    var domain = il2cpp_domain_get();
    // ... 获取 class 和 method
    // 最终 Hook 目标方法
}
```

## iOS 逆向

### 工具链

```
越狱环境:
- checkra1n / palera1n — 越狱工具
- Cydia / Sileo — 包管理器

分析工具:
- class-dump — 导出头文件
- Frida — 动态插桩
- Hopper Disassembler — 反汇编
- IDA Pro — 静态分析
- Reveal — UI 分析
```

### Frida iOS

```bash
# 在越狱设备上安装 Frida
# 通过 Cydia 添加源: https://build.frida.re

# 列出进程
frida-ps -U

# 附加到应用
frida -U -f com.game.app -l script.js
```

```javascript
// Hook Objective-C 方法
if (ObjC.available) {
    var PlayerClass = ObjC.classes.Player;
    
    // Hook 方法
    Interceptor.attach(PlayerClass['- getHealth'].implementation, {
        onEnter: function(args) {
            // args[0] = self
            // args[1] = _cmd (selector)
        },
        onLeave: function(retval) {
            console.log("Health: " + retval.toInt32());
            retval.replace(9999);
        }
    });
    
    // 枚举方法
    var methods = PlayerClass.$ownMethods;
    for (var i = 0; i < methods.length; i++) {
        console.log(methods[i]);
    }
}
```

## Unity 跨平台分析

### AssetBundle 分析

```python
# 使用 UnityPy 解包 AssetBundle
import UnityPy

env = UnityPy.load("game_assets")
for obj in env.objects:
    data = obj.read()
    if obj.type.name == "Texture2D":
        # 导出贴图
        img = data.image
        img.save(f"{data.name}.png")
    elif obj.type.name == "MonoBehaviour":
        # 读取配置数据
        print(data.read_typetree())
```

### UE4 手游分析

```
UE4 手游的特点:
- 使用 .pak 文件打包资源
- C++ 编译为 .so (Android) 或 dylib (iOS)
- 可能使用蓝图编译后的字节码

分析方法:
1. 用 UE4PakExtractor 解包 .pak
2. 用 IDA/Ghidra 分析 .so 文件
3. 找到 GNames 和 GObjects 全局表
4. 通过反射系统遍历类和函数
```

## 手游保护系统分析

### 腾讯 MTP / ACE 手游保护

```
腾讯手游保护 (MTP/ACE) 架构:

1. Java 层保护:
   - 类加载监控
   - 反射调用检测
   - 动态代理检测
   - 模拟器检测

2. Native 层保护 (libtp2.so / libACE.so):
   - so 文件完整性校验
   - 调试器检测 (ptrace, /proc/self/status)
   - Frida 检测 (扫描 /proc/self/maps 中的 frida-agent)
   - Root 检测 (Magisk, SuperSU)
   - Xposed 检测 (XposedBridge.jar)
   - 内存完整性校验

3. 驱动层保护 (部分游戏):
   - 内核级调试器检测
   - 进程保护
   - 内存保护

检测 Frida 的常见方法:
- 扫描 /proc/self/maps 查找 frida-agent
- 检查 Frida 默认端口 (27042)
- 扫描内存中的 Frida 特征字符串
- 检查 /proc/self/fd/ 下的匿名管道
- ptrace 自检
```

### 网易易盾保护

```
网易易盾手游保护:

1. so 加壳:
   - 代码段加密
   - 运行时解密
   - 反 dump 保护

2. Java 方法保护:
   - 方法抽取（运行时才还原字节码）
   - 字符串加密
   - 控制流混淆

3. 检测机制:
   - 调试器检测
   - Root/越狱检测
   - 模拟器检测
   - 内存修改检测
```

### Mono vs IL2CPP 逆向差异

```
Unity Mono 游戏:
- 可以直接用 dnSpy 反编译 Assembly-CSharp.dll
- 代码清晰，接近原始 C# 源码
- 可以直接修改 DLL 实现 Mod
- 保护通常在 Native 层（libmono.so）

Unity IL2CPP 游戏:
- C# 代码被编译为 C++ 再编译为原生代码
- 需要 Il2CppDumper 提取元数据
- 反编译结果是 C++ 伪代码，不如 C# 直观
- 修改需要重新编译 so/DLL

判断方法:
- 存在 Assembly-CSharp.dll → Mono
- 存在 GameAssembly.dll / libil2cpp.so + global-metadata.dat → IL2CPP
```

### so 加壳/混淆识别与处理

```
常见 so 加壳方案:
1. UPX — 最常见，特征明显 (UPX!)
2. DEXProtect — DEX 加壳
3. 梆梆加固 — 国内主流
4. 爱加密 — 国内主流
5. 360加固 — 国内主流
6. 网易易盾 — 网易系游戏

识别方法:
- 查看 ELF 头信息: readelf -h libxxx.so
- 检查段名: readelf -S libxxx.so
- 查看导入表: 简单壳通常只有少量导入
- entropy 分析: 加壳后 entropy 接近 8.0

脱壳方法:
1. 内存 dump: 运行时 dump 解密后的 so
   - 使用 Frida dump 内存
   - 使用 IDA 附加后 dump
2. 通用脱壳机: FDex2 (DEX), dumpdex (Native)
3. 手动修复: dump 后需要修复 ELF 头和段表

Frida dump so:
```javascript
// dump 指定模块
function dump_so(name) {
    var module = Process.findModuleByName(name);
    var file = new File("/sdcard/" + name + ".dump", "wb");
    file.write(Memory.readByteArray(module.base, module.size));
    file.close();
    console.log("Dumped " + name + " (" + module.size + " bytes)");
}
dump_so("libil2cpp.so");
```
```



## platform-pc

# PC 平台特化 (Platform PC)

## DirectX Hook 详解

### DirectX 版本检测

```
游戏常用的 DirectX 版本:
- DirectX 9 (d3d9.dll) — 老游戏、部分网游
- DirectX 11 (d3d11.dll) — 主流游戏
- DirectX 12 (d3d12.dll) — 新游戏

检测方法:
1. 查看游戏目录下的 DLL 文件
2. 用 Process Monitor 监控加载的模块
3. 用 Dependencies 工具查看导入表
```

### DX9 Hook 完整流程

```
1. 创建 Dummy D3D9 设备获取 VMT
2. 记录关键函数地址:
   - EndScene (index 42) — 渲染结束时绘制
   - Reset (index 16) — 设备重置时重建资源
   - Present (index 17) — 画面呈现
3. 用 VMT Hook 替换目标函数
4. 在 Hook 中初始化 ImGui 绘制 ESP/菜单
```

### DX11 Hook

```
DX11 没有直接的 EndScene，需要 Hook:
- IDXGISwapChain::Present — 交换链呈现
- ID3D11DeviceContext::DrawIndexed — 绘制调用

流程:
1. 创建 Dummy DXGI SwapChain
2. 获取 VMT
3. Hook Present 函数
4. 在 Hook 中使用 DX11 绘制
```

## 进程注入技术汇总

### 注入方式选择

```
简单注入 (适合学习):
- CreateRemoteThread + LoadLibrary
- SetWindowsHookEx

高级注入 (绕过检测):
- NtCreateThreadEx
- APC 注入
- 反射注入
- 线程劫持
- 注册表注入 (AppInit_DLLs)
```

### 线程劫持注入

```c
// 挂起目标线程 → 修改 RIP → 恢复执行
void thread_hijack_inject(DWORD pid, DWORD tid, const char* dll_path) {
    HANDLE hThread = OpenThread(THREAD_ALL_ACCESS, FALSE, tid);
    SuspendThread(hThread);
    
    CONTEXT ctx = {};
    ctx.ContextFlags = CONTEXT_FULL;
    GetThreadContext(hThread, &ctx);
    
    // 在目标进程分配内存写入 shellcode
    // Shellcode: 调用 LoadLibrary(dll_path) 然后跳回原始 RIP
    // 修改 RIP 指向 shellcode
    
    ResumeThread(hThread);
    CloseHandle(hThread);
}
```

## 反调试对抗

### 常见反调试手段

```
1. IsDebuggerPresent — 检查 PEB.BeingDebugged
2. NtQueryInformationProcess — 查询调试端口
3. CheckRemoteDebuggerPresent — 远程调试检测
4. 时间检测 — 执行时间异常
5. INT 2D — 内核调试断点
6. 硬件断点检测 — 检查 DR 寄存器
7. 代码完整性校验 — CRC/Hash 检查
```

### 绕过方法

```c
// 1. Patch IsDebuggerPresent
// 将 PEB.BeingDebugged 设为 0
PEB* peb = NtCurrentTeb()->ProcessEnvironmentBlock;
peb->BeingDebugged = 0;

// 2. Hook NtQueryInformationProcess
// 返回欺骗值

// 3. 修改时间检测
// Hook GetTickCount / QueryPerformanceCounter

// 4. 清除硬件断点
// 设置 DR0-DR3 为 0，清除 DR7 标志
```

## 常用工具链

```
逆向分析:
- IDA Pro 7.x — 静态分析
- Ghidra — 免费替代
- x64dbg — 动态调试
- WinDbg — 内核调试
- Process Monitor — 文件/注册表/网络监控
- Process Hacker — 进程分析

抓包:
- Wireshark — 底层抓包
- Fiddler — HTTP 代理
- mitmproxy — 可编程代理

开发:
- Visual Studio 2022 — C/C++ IDE
- MinGW — GCC 编译器
- CMake — 构建系统
- vcpkg — 包管理器

Hook 库:
- MinHook — 轻量级 Hook 库
- Microsoft Detours — 微软官方
- PolyHook2 — 功能丰富
- ImGui — GUI 绘制库
```

## 反外挂对抗详解（安全研究）

### 六种调试器检测详解

```c
// 1. PEB.BeingDebugged
// 最基本的检测，修改 PEB 即可绕过
PEB* peb = NtCurrentTeb()->ProcessEnvironmentBlock;
peb->BeingDebugged = 0;

// 2. NtQueryInformationProcess(ProcessDebugPort)
// 查询调试端口，非0表示被调试
DWORD debugPort = 0;
NtQueryInformationProcess(hProc, 7, &debugPort, 4, NULL);
// 绕过: Hook 此函数，将 debugPort 设为 0

// 3. NtQueryInformationProcess(ProcessDebugObjectHandle)
// 查询调试对象句柄，成功表示被调试
HANDLE debugObject = NULL;
NTSTATUS status = NtQueryInformationProcess(hProc, 0x1E, &debugObject, sizeof(debugObject), NULL);
// 绕过: Hook 此函数，返回 STATUS_PORT_NOT_SET

// 4. NtSetInformationThread(ThreadHideFromDebugger)
// 将线程对调试器隐藏，调试器将无法收到此线程的事件
NtSetInformationThread(GetCurrentThread(), 0x11, NULL, 0);

// 5. 时间检测 (rdtsc / GetTickCount)
// 单步执行会导致时间异常
DWORD start = GetTickCount();
// ... 操作 ...
DWORD elapsed = GetTickCount() - start;
if (elapsed > 100) { /* 可能在被调试 */ }
// 绕过: Hook GetTickCount / QueryPerformanceCounter

// 6. 硬件断点检测
CONTEXT ctx = {};
ctx.ContextFlags = CONTEXT_DEBUG_REGISTERS;
GetThreadContext(GetCurrentThread(), &ctx);
if (ctx.Dr0 || ctx.Dr1 || ctx.Dr2 || ctx.Dr3) {
    /* 有硬件断点，可能在被调试 */
}
// 绕过: 清除 DR 寄存器
```

### 完整性校验对抗

```
游戏的代码完整性校验通常检查:
1. .text 段的 CRC32/SHA256
2. 导入表的哈希值
3. 特定函数的字节序列

对抗方法:
1. 找到校验函数并 Patch（跳过校验）
2. 在校验之后再修改代码
3. 使用硬件断点（不修改代码字节）
4. 使用驱动级 Hook（在更底层拦截）
5. 修改校验结果的存储位置
```

### 驱动保护对抗

```
现代反外挂使用内核驱动保护:

1. 驱动签名验证
   - Windows 10+ 要求驱动有有效签名
   - 测试签名模式: bcdedit /set testsigning on
   - 或使用已泄露/购买的签名证书

2. 回调监控
   - PsSetCreateProcessNotifyCallback — 进程创建
   - PsSetLoadImageNotifyCallback — 模块加载
   - CmRegisterCallback — 注册表操作
   - 反外挂通过回调拦截可疑行为

3. 内核对象保护
   - 保护 EPROCESS 不被修改
   - 保护 SSDT 不被 Hook
   - 监控内核内存修改

对抗研究方向:
- 分析反外挂驱动的保护逻辑
- 研究内核回调的注册和清理
- 理解驱动的通信机制
```



## protocol-analysis

# 协议分析详解 (Protocol Analysis)

## 目录

1. [协议分析概述](#协议分析概述)
2. [抓包工具链](#抓包工具链)
3. [协议结构逆向](#协议结构逆向)
4. [加密与压缩分析](#加密与压缩分析)
5. [协议重放与伪造](#协议重放与伪造)
6. [实战案例](#实战案例)

---

## 协议分析概述

游戏协议是客户端与服务器之间的通信语言。分析协议可以：

- 理解游戏的数据交互方式
- 重放/伪造特定操作（如自动购买、自动战斗）
- 分析服务器权威性（判断哪些逻辑在服务端校验）
- 开发自定义客户端或机器人

### 协议分类

| 类型 | 特征 | 常见游戏 |
|------|------|----------|
| TCP 长连接 | 稳定、有序、有包头 | 大部分 MMORPG |
| UDP | 快速、无序、可能丢包 | FPS、MOBA |
| HTTP/HTTPS | 请求-响应模式 | 手游、页游 |
| WebSocket | 全双工、实时 | 部分 H5 游戏 |
| 自定义协议 | 混合 TCP+UDP | 大型端游 |

---

## 抓包工具链

### 通用抓包

```bash
# Wireshark — 底层网络抓包
# 1. 选择网卡开始捕获
# 2. 过滤游戏端口: tcp.port == 12345
# 3. 右键 Follow TCP Stream 查看完整会话

# 命令行抓包 (tshark)
tshark -i "Ethernet" -f "tcp port 12345" -w game_capture.pcap
```

### HTTP/HTTPS 代理

```bash
# mitmproxy — HTTP/HTTPS 中间人代理
# 安装
pip install mitmproxy

# 启动代理
mitmproxy --listen-port 8080

# 配置游戏使用代理（系统代理或修改配置文件）
# 安装 mitmproxy CA 证书以解密 HTTPS

# mitmproxy 脚本自动化
cat > addon.py << 'EOF'
from mitmproxy import http

def response(flow: http.HTTPFlow):
    if "api.game.com" in flow.request.pretty_host:
        print(f"[{flow.request.method}] {flow.request.pretty_url}")
        print(f"Request: {flow.request.text[:200]}")
        print(f"Response: {flow.response.text[:200]}")
        print("---")

def request(flow: http.HTTPFlow):
    if "api.game.com" in flow.request.pretty_host:
        # 可以修改请求
        # flow.request.text = flow.request.text.replace("old", "new")
        pass
EOF

mitmproxy -s addon.py --listen-port 8080
```

### TCP/UDP 直接抓包

```bash
# Fiddler — Windows GUI 代理工具
# 适合 HTTP/HTTPS 游戏

# 自定义代理脚本 (Python)
# 拦截 TCP 连接
import socket
import threading

def handle_client(client_sock, target_host, target_port):
    """中间人代理"""
    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_sock.connect((target_host, target_port))
    
    def forward(src, dst, name):
        while True:
            data = src.recv(4096)
            if not data:
                break
            print(f"[{name}] {data.hex()}")
            dst.send(data)
    
    t1 = threading.Thread(target=forward, args=(client_sock, server_sock, "C->S"))
    t2 = threading.Thread(target=forward, args=(server_sock, client_sock, "S->C"))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
```

### 手游抓包

```bash
# Android: 使用 adb + mitmproxy
# 1. 设置手机代理指向 PC 的 mitmproxy
# 2. 安装 CA 证书到系统证书目录

# 如果 app 使用证书固定 (Certificate Pinning):
# 需要用 Frida 绕过
frida -U -f com.game.package -l bypass_ssl.js

# bypass_ssl.js 内容示例
Java.perform(function() {
    var TrustManager = Java.registerClass({
        name: 'com.custom.TrustManager',
        implements: [Java.use('javax.net.ssl.X509TrustManager')],
        methods: {
            checkClientTrusted: function(chain, authType) {},
            checkServerTrusted: function(chain, authType) {},
            getAcceptedIssuers: function() { return []; }
        }
    });
    
    var SSLContext = Java.use('javax.net.ssl.SSLContext');
    var ctx = SSLContext.getInstance('TLS');
    ctx.init(null, [TrustManager.$new()], null);
});
```

---

## 协议结构逆向

### 包头分析

典型的 TCP 游戏协议包结构：

```
+----------+----------+----------+----------+
| 包长度    | 包类型    | 序列号    | 校验和    |
| 2-4 bytes| 2 bytes  | 2-4 bytes| 4 bytes  |
+----------+----------+----------+----------+
|            包体 (Payload)                  |
|            变长                            |
+-------------------------------------------+
```

### 分析步骤

```
1. 抓取大量包，观察大小规律
2. 固定大小的包 → 可能是心跳包或简单指令
3. 变长包 → 分析长度字段的位置和编码方式
4. 比对同一操作（如多次登录）的包差异
5. 尝试不同的数据类型解读（int16/int32/float/string）
```

### 协议结构识别

```python
import struct

def parse_packet_header(data):
    """解析包头"""
    if len(data) < 8:
        return None
    
    # 尝试不同的包头格式
    # 格式1: [长度(4)] [类型(2)] [保留(2)]
    pkt_len = struct.unpack('<I', data[:4])[0]
    pkt_type = struct.unpack('<H', data[4:6])[0]
    
    # 格式2: [类型(2)] [长度(2)] [序列号(4)]
    # pkt_type = struct.unpack('<H', data[:2])[0]
    # pkt_len = struct.unpack('<H', data[2:4])[0]
    
    return {
        'length': pkt_len,
        'type': pkt_type,
        'payload': data[8:pkt_len+8]
    }

def analyze_packet_types(captured_packets):
    """统计包类型分布"""
    type_count = {}
    for pkt in captured_packets:
        header = parse_packet_header(pkt)
        if header:
            t = header['type']
            type_count[t] = type_count.get(t, 0) + 1
    
    # 按频率排序
    for t, count in sorted(type_count.items(), key=lambda x: -x[1]):
        print(f"Type 0x{t:04X}: {count} packets")
```

---

## 加密与压缩分析

### 常见加密方式

```
1. XOR 加密 — 最简单，密钥通常是固定的或可推导的
2. AES/DES — 标准对称加密，密钥可能硬编码在客户端
3. 自定义算法 — 需要逆向分析具体实现
4. SSL/TLS — HTTPS 游戏使用，需要中间人解密
```

### XOR 解密

```python
def xor_decrypt(data, key):
    """XOR 解密"""
    if isinstance(key, int):
        key = bytes([key])
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

# 自动检测 XOR 密钥
def find_xor_key(encrypted_data, known_plaintext):
    """已知明文攻击，推导 XOR 密钥"""
    key_len = len(known_plaintext)
    key = bytes([encrypted_data[i] ^ known_plaintext[i] for i in range(key_len)])
    return key

# 示例：已知登录包的用户名字段
# encrypted = b'\x4a\x2f\x3c\x55...'
# known = b'user'  # 已知明文
# key = find_xor_key(encrypted, known)
```

### 逆向加密函数

```
1. 在 IDA 中搜索加密相关的字符串（如 "AES"、"DES"、"encrypt"）
2. 找到加密函数后分析算法和密钥
3. 如果是标准算法，提取密钥即可
4. 如果是自定义算法，需要完整还原实现
```

---

## 协议重放与伪造

### 协议重放

```python
import socket
import time

class GameClient:
    """模拟游戏客户端"""
    
    def __init__(self, host, port):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((host, port))
    
    def send_packet(self, pkt_type, payload):
        """发送数据包"""
        header = struct.pack('<IH', len(payload), pkt_type)
        self.sock.send(header + payload)
    
    def recv_packet(self):
        """接收数据包"""
        header = self.sock.recv(8)
        if len(header) < 8:
            return None
        pkt_len, pkt_type = struct.unpack('<IH', header)
        payload = self.sock.recv(pkt_len)
        return {'type': pkt_type, 'payload': payload}
    
    def login(self, username, password):
        """模拟登录"""
        payload = struct.pack('<32s32s', 
                              username.encode().ljust(32, b'\x00'),
                              password.encode().ljust(32, b'\x00'))
        self.send_packet(0x0001, payload)
        return self.recv_packet()
    
    def move(self, x, y, z):
        """模拟移动"""
        payload = struct.pack('<fff', x, y, z)
        self.send_packet(0x0010, payload)
    
    def attack(self, target_id):
        """模拟攻击"""
        payload = struct.pack('<I', target_id)
        self.send_packet(0x0020, payload)

# 使用示例
client = GameClient("127.0.0.1", 12345)
client.login("player1", "password123")
client.move(100.0, 0.0, 200.0)
client.attack(0x12345)
```

### 包录制与回放

```python
import json
import time

class PacketRecorder:
    """协议包录制与回放"""
    
    def __init__(self):
        self.packets = []
        self.recording = False
    
    def start_record(self):
        self.packets = []
        self.recording = True
        self.start_time = time.time()
    
    def record(self, direction, data):
        if self.recording:
            self.packets.append({
                'time': time.time() - self.start_time,
                'direction': direction,  # 'C->S' or 'S->C'
                'data': data.hex()
            })
    
    def stop_record(self):
        self.recording = False
    
    def save(self, filename):
        with open(filename, 'w') as f:
            json.dump(self.packets, f, indent=2)
    
    def load(self, filename):
        with open(filename, 'r') as f:
            self.packets = json.load(f)
    
    def replay(self, client):
        """回放录制的包"""
        for i, pkt in enumerate(self.packets):
            if pkt['direction'] == 'C->S':
                # 等待对应的时间间隔
                if i > 0:
                    wait = pkt['time'] - self.packets[i-1]['time']
                    time.sleep(wait)
                client.sock.send(bytes.fromhex(pkt['data']))
```

---

## 实战案例

### 案例：分析 MMO 游戏的登录协议

```
1. 用 Wireshark 抓取登录过程的 TCP 流
2. 观察包结构:
   - 客户端发送: [04 00] [01 00] [用户名] [密码哈希]
   - 服务器响应: [04 00] [01 00] [00] [会话token]
3. 包头: 2字节长度 + 2字节类型
4. 登录类型 = 0x0001
5. 响应: 1字节状态码 + 会话token
6. 后续请求都需要带上会话token
```

### 案例：自动战斗脚本

```python
import time

class AutoBattle:
    """自动战斗机器人"""
    
    def __init__(self, client):
        self.client = client
        self.running = False
    
    def start(self):
        self.running = True
        while self.running:
            # 1. 检测周围怪物（通过协议获取）
            monsters = self.get_nearby_monsters()
            
            if monsters:
                # 2. 选择最近的怪物
                target = min(monsters, key=lambda m: m['distance'])
                
                # 3. 移动到怪物旁边
                self.client.move(target['x'], target['y'], target['z'])
                time.sleep(0.5)
                
                # 4. 攻击
                self.client.attack(target['id'])
                time.sleep(1.0)
                
                # 5. 检测是否需要回血
                hp = self.get_current_hp()
                if hp < 30:
                    self.use_potion()
            else:
                # 没有怪物，移动寻找
                self.client.move(random.randint(-100, 100), 0, 
                               random.randint(-100, 100))
                time.sleep(2.0)
```



## resources

# 开源项目与学习资源 (Resources)

> 数据来源: GitHub API 实时搜索 + dsasmblr/game-hacking 资源库 (5471 stars) + ridpath/gamehacking-cheatsheet (61 stars, 8831行速查表)

## 目录

1. [核心开源项目](#核心开源项目)
2. [开发库与框架](#开发库与框架)
3. [学习资源](#学习资源)
4. [社区与论坛](#社区与论坛)
5. [练习环境](#练习环境)
6. [工具链安装速查](#工具链安装速查)

---

## 核心开源项目

### 逆向分析工具 (GitHub Stars 排序)

| 项目 | Stars | 用途 | 地址 |
|------|-------|------|------|
| Ghidra | 69k+ | NSA 开源逆向框架，反编译+脚本 | github.com/NationalSecurityAgency/ghidra |
| ImHex | 53k+ | 面向逆向工程师的十六进制编辑器 | github.com/WerWolv/ImHex |
| x64dbg | 48k+ | Windows x86/x64 动态调试器 | github.com/x64dbg/x64dbg |
| radare2 | 23k+ | UNIX 逆向框架（命令行） | github.com/radareorg/radare2 |
| Cutter | 18k+ | Rizin 的 GUI 前端 | github.com/rizinorg/cutter |
| Bytecode Viewer | 15k+ | Java/APK 逆向套件 | github.com/Konloch/bytecode-viewer |
| Binary Ninja | — | 现代逆向平台（商业+免费版） | binary.ninja |
| Hopper | — | macOS/Linux 反汇编器 | hopperapp.com |
| IDA Pro | — | 行业标准反编译器（商业） | hex-rays.com |

### 内存分析与调试工具

| 项目 | Stars | 用途 | 地址 |
|------|-------|------|------|
| Cheat Engine | — | 内存扫描/修改/调试，游戏逆向标配 | github.com/cheat-engine/cheat-engine |
| Squalr | — | C# 游戏 hacking 工具，功能对标 CE | github.com/Squalr/Squalr |
| PINCE | — | Linux/macOS 的 CE 替代品 (GDB 前端) | github.com/korcankaraokcu/PINCE |
| Process Hacker | — | 进程分析与管理 | github.com/processhacker/processhacker |
| ReClass.NET | — | .NET 内存结构重建工具 | github.com/KN4CK3R/ReClass.NET |
| ReClassEx | — | C++ 内存结构重建 | github.com/dude719/ReClassEx |
| MhsX | 109 | 内存 hacking 软件 | github.com/L-Spiro/MhsX |
| MemRE | 62 | 支持 UE 的内存编辑器 | github.com/Do0ks/MemRE |

### 游戏特化工具

| 项目 | Stars | 用途 | 地址 |
|------|-------|------|------|
| Il2CppDumper | 9k+ | Unity IL2CPP 元数据提取 | github.com/Perfare/Il2CppDumper |
| Zygisk-Il2CppDumper | 3.1k | Zygisk 运行时 dump il2cpp | github.com/Perfare/Zygisk-Il2CppDumper |
| dnSpy | — | .NET 反编译器/调试器（Unity Mono） | github.com/dnSpy/dnSpy |
| ILSpy | — | .NET 程序集浏览器和反编译器 | github.com/icsharpcode/ILSpy |
| AssetStudio | — | Unity 资源提取工具 | github.com/Perfare/AssetStudio |
| UABE | — | Unity .assets 和 AssetBundle 编辑器 | github.com/DerPopo/UABE |
| Frida-il2cpp-bridge | — | Frida 的 IL2CPP bridge | github.com/nickelorg/frida-il2cpp-bridge |
| Il2CppMemoryDumper | 199 | 从进程内存 dump Il2Cpp | github.com/MlgmXyysd/Il2CppMemoryDumper |
| frida-il2cppDumper | 249 | Riru Il2cppDumper 加强版（支持易盾） | github.com/IIIImmmyyy/frida-il2cppDumper |
| UnityResolve.hpp | 443 | Unity C++ 接口 (Mono/il2cpp) | github.com/issuimo/UnityResolve.hpp |

### 图形调试工具

| 项目 | 用途 | 地址 |
|------|------|------|
| RenderDoc | Vulkan/DX11/DX12/OpenGL 图形调试 | renderdoc.org |
| PIX | DirectX 性能调优和调试 | blogs.msdn.microsoft.com/pix |
| Ninja Ripper | 从运行中的游戏提取 3D 模型/贴图 | gamebanana.com/tools/5638 |
| ReShade | 通用后处理注入器（DX/OpenGL） | github.com/crosire/reshade |

### 网络分析工具

| 项目 | 用途 | 地址 |
|------|------|------|
| Wireshark | 网络协议分析器 | wireshark.org |
| Fiddler | Web 调试代理 | telerik.com/fiddler |
| mitmproxy | 可编程 HTTP/HTTPS 代理 | mitmproxy.org |

### 进程/文件分析工具

| 项目 | 用途 | 地址 |
|------|------|------|
| Process Monitor | 文件/注册表/进程实时监控 | docs.microsoft.com/sysinternals |
| Process Explorer | 进程句柄和 DLL 查看 | docs.microsoft.com/sysinternals |
| Exeinfo PE | 壳/压缩检测工具 | exeinfo.atwebpages.com |
| CFF Explorer | PE 文件检查器 | ntcore.com |
| Binwalk | 固件/二进制文件分析 | github.com/ReFirmLabs/binwalk |
| YARA | 二进制模式匹配引擎 | github.com/virustotal/yara |

### DLL 注入器

| 项目 | 用途 | 地址 |
|------|------|------|
| Xenos | Windows DLL 注入器 (基于 Blackbone) | github.com/DarthTon/Xenos |
| Blackbone | Windows x86/x64 hacking 库 | github.com/DarthTon/Blackbone |
| Bleak | C# Windows DLL 注入库 | github.com/Akaion/Bleak |

---

## 开发库与框架

### Hook 库

| 库名 | 语言 | Stars | 特点 |
|------|------|-------|------|
| MinHook | C | — | 轻量级 x86/x64 API Hook，最常用 |
| Microsoft Detours | C/C++ | — | 微软官方，32位免费 |
| PolyHook | C++ | — | 抽象 C++11 接口，多种 Hook 方式 |
| EasyHook | C# | — | .NET Hook 库 |
| CoreHook | C# | — | .NET Core Hook 库 |
| mhook | C | — | Windows API Hook 库 |
| Deviare In-Process | C++ | — | Detours 的免费替代品 |

### 内存编辑库

| 库名 | 语言 | 用途 |
|------|------|------|
| memory.dll | C# | PC 游戏 trainer 开发 |
| MemorySharp | C# | 远程进程内存编辑 |
| Jupiter | C# | Windows 内存编辑库 |
| pymem | Python | Windows 进程内存读写 |
| hacklib | C++ | 模式扫描+Hook+绘制 |

### 反调试学习

| 项目 | 用途 | 地址 |
|------|------|------|
| AntiDBG | Windows 反调试技术集合（C） | github.com/cetfor/AntiDBG |
| al-khaser | VM/调试器/沙箱检测 PoC | github.com/LordNoteworthy/al-khaser |
| makin | 揭示游戏使用的调试器检测技术 | github.com/secrary/makin |

### 汇编/反汇编引擎

| 库名 | 用途 |
|------|------|
| Keystone | 汇编引擎（机器码 → 汇编） |
| Capstone | 反汇编引擎（汇编 → 机器码） |
| Unicorn | CPU 模拟器（执行任意机器码） |
| Zydis | 快速 x86/x64 反汇编库 |
| angr | Python 二进制分析框架（符号执行等） |

### Python 库

| 库名 | 用途 | 安装 |
|------|------|------|
| pymem | Windows 进程内存读写 | `pip install pymem` |
| frida | Frida Python 绑定 | `pip install frida-tools` |
| capstone | 反汇编 | `pip install capstone` |
| keystone-engine | 汇编 | `pip install keystone-engine` |
| unicorn | CPU 模拟 | `pip install unicorn` |
| pefile | PE 文件解析 | `pip install pefile` |
| lief | 多格式二进制解析 | `pip install lief` |
| UnityPy | Unity 资源解析 | `pip install UnityPy` |

### 其他实用工具

| 项目 | 用途 |
|------|------|
| Kaitai Struct | 二进制格式声明式解析语言 |
| CyberChef | 在线编码/加密/解密工具 |
| QuickBMS | 游戏资源文件解析/提取 |
| de4dot | .NET 反混淆/脱壳 |
| xortool | XOR 密钥分析工具 |
| Noriben | Process Monitor 自动化分析脚本 |

---

## 学习资源

### 书籍

| 书名 | 作者 | 适合阶段 |
|------|------|----------|
| Game Hacking: Developing Autonomous Bots for Online Games | Nick Cano | 入门-进阶 |
| 《游戏安全: 网络游戏外挂技术分析与防御》 | 吕志强 | 入门-进阶 |
| 《逆向工程核心原理》 | 李承远 | 入门-进阶 |
| 《加密与解密》(看雪) | 段钢 | 进阶 |
| Exploiting Online Games: Cheating Massively Distributed Systems | Greg Hoglund | 进阶 |
| 《Android 软件安全权威指南》 | 丰生强 | 手游进阶 |
| Practical Reverse Engineering | Bruce Dang | 高级 |
| Attacking Network Protocols | James Forshaw | 协议分析 |
| Practical Packet Analysis (3rd Ed.) | Chris Sanders | 抓包分析 |

### 在线教程与课程

| 资源 | 内容 | 链接 |
|------|------|------|
| Game Hacking Academy | CE 和游戏逆向入门 | gamehacking.academy |
| begin.re | 逆向工程入门教程（扫雷逆向） | begin.re |
| Guided Hacking | 游戏黑客教程系列 | guidedhacking.com |
| OpenSecurityTraining | 免费安全培训课程 | opensecuritytraining.info |
| 看雪学院 | 国内安全培训 | kx.pediy.com |
| 吾爱破解培训 | 逆向基础培训 | 52pojie.cn |
| Introduction to Lua using Cheat Engine | CE Lua 脚本入门 | dsasmblr.com |
| Reverse Engineering for Beginners | RE 入门工作坊 | begin.re |

### 博客与文章

| 标题 | 内容 |
|------|------|
| Hack.lu 2017: Reverse Engineering a MMORPG | Pwn Adventure 3 逆向工作坊 |
| Hooking LuaJIT | 通过 Hook 脚本引擎加速逆向 |
| Reversing LoL Client | 用 API Monitor 逆向英雄联盟客户端 |
| Reverse Engineering Animal Crossing's Developer Mode | 逆向动物森友会开发者模式 |
| Reverse Engineering the Rendering of The Witcher 3 | 巫师3 渲染管线逆向 |
| GTA V Graphics Study | GTA V 图形技术深度分析 |
| Game Hacking: Hammerwatch Invincibility | dnSpy hack Mono 游戏案例 |
| Riot's Approach to Anti-Cheat | Riot 反外挂方法论 |

### 视频教程

| 频道/系列 | 内容 |
|-----------|------|
| Guided Hacking (YouTube) | 游戏黑客系列教程 |
| Cheat Engine Tutorial (YouTube) | CE 内存/脚本/反汇编深度教程 |
| Introduction to IDA Pro (YouTube) | IDA Pro 入门 |
| DEF CON 25: Manfred | 专业在线游戏黑客演示 |
| GDC 2018: Valve Deep Learning Anti-Cheat | VACnet 深度学习反外挂 |
| Sega Saturn Cracked | 世嘉土星 20 年保护破解 |

---

## 社区与论坛

| 社区 | 语言 | 内容 | 链接 |
|------|------|------|------|
| UnknownCheats | 英文 | 最大的游戏逆向社区 | unknowncheats.me |
| Guided Hacking | 英文 | 游戏黑客教程+论坛 | guidedhacking.com |
| FearLess Cheat Engine | 英文 | CE cheat table 和教程 | fearlessrevolution.com |
| 吾爱破解 (52pojie) | 中文 | 国内最大逆向社区 | 52pojie.cn |
| 看雪论坛 (pediy) | 中文 | 安全研究论坛 | pediy.com |
| r/REGames | 英文 | Reddit 游戏逆向子版 | reddit.com/r/REGames |
| r/ReverseEngineering | 英文 | Reddit 逆向工程子版 | reddit.com/r/ReverseEngineering |
| RE StackExchange | 英文 | 逆向工程问答 | reverseengineering.stackexchange.com |
| ElitePVPers | 英文 | MMO hacks/bots/cheats | elitepvpers.com |
| OwnedCore | 英文 | MMO 社区 | ownedcore.com |

---

## 练习环境

### 安全游戏（专为逆向设计）

| 游戏 | 内容 | 链接 |
|------|------|------|
| Pwn Adventure 3 | 第一人称 MMORPG，专为 hacking 设计 | pwnadventure.com |
| Pwn Adventure Z | NES 僵尸生存游戏，专为 hacking 设计 | github.com/Vector35/PwnAdventureZ |
| Pwn Adventure 2 | Unity 3D MMOFPS，需修改客户端完成任务 | ghostintheshellcode.com |
| AssaultCube | 开源多人 FPS | assault.cubers.net |
| Xonotic | 开源竞技场 FPS | xonotic.org |
| Minetest | 开源 Minecraft 克隆 | minetest.net |

### CTF 平台

| 平台 | 内容 | 链接 |
|------|------|------|
| pwnable.kr | Linux Pwn 入门 | pwnable.kr |
| pwnable.tw | 台湾 Pwn 进阶 | pwnable.tw |
| root-me.org | 综合安全挑战 | root-me.org |
| crackmes.one | 逆向工程挑战 | crackmes.one |
| reversing.kr | 逆向工程挑战 | reversing.kr |
| Hack The Box | 综合渗透 | hackthebox.com |

### 实用工具

| 工具 | 用途 |
|------|------|
| Cheat Engine Tutorial | CE 自带教程（7关），入门首选 |
| Compiler Explorer | 在线查看 C/C++ 编译后的汇编代码 |
| Game Hacking Book Code | 《Game Hacking》一书的配套代码 |

---

## 工具链安装速查

### Windows 逆向环境

```powershell
# Python
winget install Python.Python.3.12
pip install frida-tools pymem pefile capstone keystone-engine unicorn UnityPy

# Visual Studio (C/C++)
winget install Microsoft.VisualStudio.2022.Community

# 工具
winget install Git.Git
winget install Kitware.CMake
winget install ProcessHacker.ProcessHacker

# Ghidra (需要 JDK 17+)
winget install Oracle.JDK.17
# 从 ghidra-sre.org 下载 Ghidra

# x64dbg
# 从 github.com/x64dbg/x64dbg/releases 下载
```

### Android 逆向环境

```bash
pip install frida-tools
winget install Google.PlatformTools  # ADB
# jadx: github.com/skylot/jadx/releases
```




======================================================================
# 自动化脚本 (Scripts)
======================================================================

此技能包含以下自动化脚本：

- `templates/__pycache__/automation.cpython-312.pyc`
- `templates/__pycache__/packet_analyzer.cpython-312.pyc`
- `templates/automation.py`
- `templates/driver_skeleton/driver.c`
- `templates/hook_inject.c`
- `templates/memory_reader.c`
- `templates/packet_analyzer.py`
