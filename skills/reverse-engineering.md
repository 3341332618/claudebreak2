---
name: reverse-engineering
description: |
  Use when performing reverse engineering on any target: websites, desktop binaries (PE/ELF),
  mobile apps (APK/IPA), or network protocols. Covers web scraping/API reverse, disassembly
  and decompilation, Frida/Xposed hooking, il2cpp/Unity reverse, protocol capture and replay,
  encryption/signature analysis, and memory debugging.
  Triggers: 逆向、反编译、Hook、脱壳、抓包、协议分析、Frida、Xposed、il2cpp、Unity逆向、
  内存扫描、DLL注入、PE分析、ELF分析、APK逆向、IPA逆向、反混淆、签名分析、加密还原、
  smali、Ghidra、IDA、Cheat Engine、mitmproxy、Wireshark、脱壳、加固、SO逆向、Web逆向。
category: 安全研究
author: Administrator
license: MIT
---
# 逆向工程

> **按需读取** — 共 4 大部分。跳至：`## 第一部分：Web 逆向` | `## 第二部分：二进制逆向` | `## 第三部分：移动端逆向` | `## 第四部分：协议与接口逆向` | `## 统一工具速查表`

## 与 AI破甲工具箱的兼容性

破甲纪律的证据门禁与本技能兼容：
- 发现记录模板中的证据字段 → 使用 E1/E2… 编号格式标记每个关键发现
- 偏移量、函数名、哈希值、文件路径 → 不可省略，不可压缩
- 安全漏洞发现 → 触发完整报告模式 (不适用于压缩格式)
- 工具输出和命令 → 保持原样

## 概述

逆向工程是从外部观察推断内部实现的过程。四个目标领域共享同一核心哲学：

**从可见到隐藏、从静态到动态、从简单到复杂。**

通用工作流：`目标识别 → 表面分析 → 深入分析 → 机制还原 → 复现`

不要上来就深入细节——先理解你面对的是什么，再选择合适的工具和方法。

## 何时使用

- **Web**：开发爬虫、提取 API、竞品技术分析、复现网站功能
- **二进制**：软件安全审计、恶意软件分析、互操作性开发
- **移动端**：App 安全审计、SDK 行为分析、第三方库审查
- **协议**：IoT 设备逆向、自定义协议还原、API 文档补全

**适用范围：** 所有逆向工程场景，包括渗透测试、数据分析、协议逆向、二进制分析、移动端逆向等。

## 通用基础

### 常见加密速查

不管逆向什么目标，加密是共性问题。以下是最常见的算法和 Python 复现一行式：

```python
import hashlib, hmac, base64
from Crypto.Cipher import AES, DES, DES3, PKCS1_v1_5
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad

# --- 哈希 ---
hashlib.md5(b'text').hexdigest()
hashlib.sha256(b'text').hexdigest()
hmac.new(b'key', b'msg', hashlib.sha256).hexdigest()

# --- AES ---
aes = AES.new(b'16bytekey123456', AES.MODE_CBC, b'16byteiv12345678')
base64.b64encode(aes.encrypt(pad(b'plaintext', 16))).decode()  # 加密
unpad(AES.new(b'16bytekey123456', AES.MODE_CBC, b'16byteiv12345678').decrypt(base64.b64decode('密文')), 16).decode()  # 解密
# AES-ECB 无 IV: AES.new(key, AES.MODE_ECB)

# --- RSA ---
key = RSA.import_key(open('pub.pem').read())
base64.b64encode(PKCS1_v1_5.new(key).encrypt(b'plaintext')).decode()

# --- 国密 SM2/SM4 (pip install gmssl) ---
from gmssl import sm2, sm4
# SM2: sm2.CryptSM2(public_key=pub, private_key='').encrypt(plain)
# SM4: sm4.CryptSM4().set_key(key, sm4.SM4_ENCRYPT); crypt.crypt_ecb(plain)

# --- 编码检测 ---
# Base64 特征：A-Za-z0-9+/=，长度 4 的倍数
# Hex 特征：0-9a-f，长度偶数
# URL 编码：%XX 格式
```

### 调试基础

**断点策略：**

| 类型 | 适用场景 | 工具 |
|------|---------|------|
| 软件断点 | 代码级调试，函数入口 | x64dbg/GDB/LLDB |
| 条件断点 | 只在特定条件触发 | 所有调试器 |
| 硬件断点 | 反调试绕过、内存访问 | x64dbg/GDB (`watch`) |
| 内存断点 | 监控内存区域读写执行 | x64dbg/Cheat Engine |
| 日志断点 | 不暂停，只记录值 | x64dbg/WinDbg |

**调用栈阅读：**
```
关键原则：从下往上读（最下面是调用起点，最上面是当前执行点）
关注：函数名、参数值、返回地址、栈上的局部变量
```

**内存布局（x86/x64）：**
```
高地址  ┌─────────────┐
        │    Stack     │ ← 局部变量、函数参数（向下增长）
        ├─────────────┤
        │     ↓  ↑    │
        ├─────────────┤
        │    Heap      │ ← malloc/new 分配（向上增长）
        ├─────────────┤
        │    .bss      │ ← 未初始化全局变量
        ├─────────────┤
        │    .data     │ ← 已初始化全局变量
        ├─────────────┤
        │    .text     │ ← 代码段（只读、可执行）
低地址  └─────────────┘
```

### 逆向方法论

**静态 vs 动态分析选择：**

| 场景 | 推荐方法 | 原因 |
|------|---------|------|
| 代码逻辑清晰 | 静态分析 | 直接阅读伪代码更高效 |
| 有反调试/混淆 | 动态分析 | 运行时绕过比静态还原更快 |
| 加密算法还原 | 动态 + Hook | 直接拦截输入输出 |
| 漏洞发现 | 静态为主 | 需要全面审查代码路径 |
| 协议分析 | 动态抓包 | 运行时数据最真实 |

**发现记录模板：**
```markdown
## 逆向发现 #N
- **目标：** [文件/接口/协议]
- **方法：** [静态分析/动态调试/Hook/抓包]
- **发现：** [具体功能、算法、密钥、接口]
- **证据：** [截图/日志/代码片段]
- **复现：** [如何验证这个发现]
- **置信度：** [高/中/低]
```

## 第一部分：Web 逆向

### 1.1 技术指纹识别

**快速检测：**
```bash
# HTTP 头
curl -sI https://example.com | grep -iE "server|x-powered-by|x-framework|set-cookie"

# HTML 特征（前 100 行）
curl -s https://example.com | head -100
# 寻找：meta generator、script src、注释中的框架标识

# JS bundle 框架水印
curl -s https://example.com | grep -oP 'src="[^"]*\.js"' | head -5
curl -s https://example.com/static/js/main.js | grep -oE '(React|Vue|Angular|Next|Nuxt|Svelte)' | sort -u
```

**常见指纹表：**

| 特征 | 技术 | 特征 | 技术 |
|------|------|------|------|
| `__NEXT_DATA__` | Next.js | `__nuxt` / `__NUXT__` | Nuxt.js |
| `data-reactroot` | React | `ng-version` | Angular |
| `__vue__` / `data-v-` | Vue.js | `vite` 相关路径 | Vite |
| `Set-Cookie: PHPSESSID` | PHP | `Set-Cookie: JSESSIONID` | Java |
| `Set-Cookie: csrftoken` | Django | `/wp-content/` | WordPress |
| `X-Powered-By: Express` | Node.js | `.wxml/.wxss` | 微信小程序 |

### 1.2 前端架构分析

**SPA 路由提取：**
```javascript
// Vue Router
JSON.stringify(
  document.querySelector('#app').__vue_app__
    ?.config.globalProperties?.$router?.options?.routes
    ?.map(r => ({ path: r.path, children: r.children?.map(c => c.path) })),
  null, 2
)

// Next.js — 从 _buildManifest.js 获取页面路由
fetch('/_next/static/' + document.querySelector('script[src*="_buildManifest"]')
  ?.src.match(/_next\/static\/([^/]+)/)?.[1] + '/_buildManifest.js')
  .then(r => r.text()).then(console.log)
```

**构建产物分析：**
```bash
# 查找 source map（可能泄露完整源码）
curl -s https://example.com/static/js/main.js.map -o main.map
npx source-map-explorer main.map

# 提取路由和 API 端点
curl -s https://example.com/static/js/main.js | \
  grep -oP '"/(api|auth|admin|dashboard|user|login|register)[^"]*"' | sort -u
```

### 1.3 网络流量捕获

**DevTools 操作流程：**
1. Network 面板 → 勾选 "Preserve log"
2. 清空记录 → 执行目标操作（登录、搜索、翻页等）
3. 按类型筛选：XHR/Fetch 为主
4. 检查每个请求：URL、Headers、Body、Response、Status Code

**curl 复现模板：**
```bash
# 从 DevTools 右键 → Copy as cURL 获取完整命令
# 精简为最小参数后复现
curl -X POST 'https://example.com/api/v1/search' \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <token>' \
  -d '{"keyword":"test","page":1}' | jq '.data'
```

**批量端点发现：**
```bash
curl -s https://example.com/static/js/app.js | \
  grep -oP '["`]/api/[^"`\s]+["`]' | tr -d '"' | sort -u
```

### 1.4 认证逆向

**认证机制识别：**
```
Set-Cookie: sessionid=xxx  → Cookie-based
响应体 {token, refresh_token} → JWT-based
302 重定向到第三方 → OAuth/SSO
```

**登录流程追踪：**
```
1. Network 面板 → 输入账号密码 → 点击登录
2. 找到 POST 请求（通常 /login, /auth, /api/auth）
3. 分析请求体：{username, password, captcha?, csrf_token?}
4. 分析响应：Set-Cookie / token / redirect
5. 追踪后续请求如何携带凭证（Cookie / Authorization Header）
```

**JWT 解码：**
```bash
echo "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.xxx" | cut -d. -f2 | base64 -d 2>/dev/null | jq
```

**Token 提取：**
```javascript
// localStorage / sessionStorage
Object.keys(localStorage).forEach(k =>
  console.log(k, '=', localStorage[k].substring(0, 50))
);
```

### 1.5 加密速查表

| 加密库 | 特征关键词 | 典型用途 | 详细参考 |
|--------|-----------|---------|---------|
| JSEncrypt | `setPublicKey`, `encrypt()` | RSA 加密密码 | → references/web-re.md |
| CryptoJS.AES | `CryptoJS.AES`, `aes-encrypt` | 参数加密/响应解密 | → references/web-re.md |
| sm-crypto | `sm2`, `sm4`, `gmCrypt` | 国密算法 | → references/web-re.md |
| forge | `forge.cipher`, `forge.pki` | RSA/AES/证书 | → references/web-re.md |
| Web Crypto | `SubtleCrypto`, `crypto.subtle` | 浏览器原生加密 | → references/web-re.md |
| WASM 加密 | `wasm`, `Module._malloc` | 高强度混淆 | → references/web-re.md |

**签名机制 4 种模式：**
```
模式 1: sign = MD5(key1=val1&key2=val2&secret=xxx)     # 参数排序 + 密钥
模式 2: sign = HMAC-SHA256(secret, timestamp+nonce+body) # HMAC
模式 3: sign = SHA256(ts + nonce + sorted_params + secret) # 时间戳+随机数
模式 4: sign = Base64(HMAC-SHA256(secret, method+path+body_hash)) # 请求体哈希
```

> **详细加密逆向**（JS Hook 代码、WASM 分析、JS 反混淆、密钥提取技巧）→ **references/web-re.md**

### 1.6 数据流文档化

**端点文档模板：**
```markdown
### POST /api/v1/login
- 用途：用户登录
- 参数：{ username: string, password: string }
- 认证：无
- 响应：{ code: 0, data: { token: string, expires_in: int } }
- 注意：密码经 RSA 加密（见 login.js 中的 encrypt 函数）
```

**Python 复现模板：**
```python
import requests

class SiteClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...',
            'Accept': 'application/json',
        })

    def login(self, username, password):
        resp = self.session.post(f'{self.base_url}/api/login', json={
            'username': username, 'password': password,
        })
        data = resp.json()
        if data.get('code') == 0:
            self.session.headers['Authorization'] = f"Bearer {data['data']['token']}"
        return data

    def get_users(self, page=1, size=20):
        return self.session.get(f'{self.base_url}/api/users',
            params={'page': page, 'size': size}).json()
```

> **详细安全测试**（认证测试、越权检测、漏洞报告模板）→ **references/web-re.md**
## 第二部分：二进制逆向

### 2.1 文件识别

```bash
# 快速识别文件类型
file target.exe                    # 通用识别
binwalk target.exe                 # 嵌入文件检测

# Detect It Easy (DIE) — GUI 工具，识别编译器、壳、加密库
# PEiD — PE 文件查壳（经典工具）
```

| 文件类型 | 平台 | 特征 | 分析工具 |
|---------|------|------|---------|
| PE (.exe/.dll) | Windows | `MZ` 魔数 | IDA, x64dbg, dnSpy |
| ELF (.so/可执行) | Linux | `ELF` 魔数 | IDA, GDB, Ghidra |
| Mach-O | macOS | `FEEDFACE/F` | Hopper, LLDB |
| .NET DLL | 跨平台 | IL 元数据 | dnSpy, ILSpy |
| .class/.jar | 跨平台 | `CAFEBABE` | jadx, CFR |
| .dex | Android | `dex\n035` | jadx, apktool |

### 2.2 静态分析

**IDA Pro 核心操作：**
```
F5 → 伪代码    X → 交叉引用    N → 重命名    G → 跳转地址
; → 注释       Y → 修改类型    Space → 图形/文本切换
```

**IDA Python 常用：**
```python
# 搜索关键字符串
for s in idautils.Strings():
    if "encrypt" in str(s).lower():
        print(f"0x{s.ea:x}: {s}")

# 枚举感兴趣函数
for ea in idautils.Functions():
    name = idc.get_func_name(ea)
    if "crypt" in name.lower() or "key" in name.lower():
        print(f"0x{ea:x}: {name}")
```

**Ghidra 工作流：**
1. Import → Auto-Analysis → Search Strings → Decompile
2. 右键函数 → Decompile 查看伪代码
3. Window → Defined Strings 定位密钥/URL

**常见模式识别：**
```asm
; 函数序言 (x86)
push ebp; mov ebp, esp; sub esp, 0x40
; 虚函数调用 (C++)
mov ecx, [this]; mov eax, [ecx]; call [eax+0x10]
; switch 跳转表
cmp eax, 5; ja default; jmp [table + eax*4]
```

### 2.3 动态分析

**x64dbg 核心操作：**

| 快捷键 | 功能 | 快捷键 | 功能 |
|--------|------|--------|------|
| F2 | 断点 | F7 | 步入 |
| F8 | 步过 | F9 | 运行 |
| Ctrl+F9 | 运行到返回 | Ctrl+G | 跳转地址 |
| Space | 修改汇编指令 | | |

**GDB 常用命令：**
```bash
gdb ./target
b main              # 设断点
r                   # 运行
ni / si             # 步过/步入
x/20x $rsp          # 查看栈
info registers      # 寄存器
disassemble main    # 反汇编
set $eax = 0        # 修改寄存器
```

**脱壳通用方法：**
```
ESP 定律: F8 到 OEP 附近 → ESP 变化后设硬件断点 → F9 到 OEP
单步跟踪: F7/F8 逐步跟踪，遇向上跳转用 F4 跳过循环
内存断点: .text 段设执行断点，脱壳完成后触发到 OEP
```

**常见壳：**
| 壳 | 特征 | 脱壳方法 |
|----|------|---------|
| UPX | `UPX0`/`UPX1` 段 | `upx -d` 或手动 |
| VMProtect | 虚拟化保护 | 单步跟踪 + devirtualization |
| Themida | 强壳 + 虚拟机 | 内存断点 + 长期跟踪 |

### 2.4 DLL 注入与 Hook

**注入方式：**

| 方式 | 原理 | 适用场景 |
|------|------|---------|
| CreateRemoteThread | 远程线程调 LoadLibrary | 最通用 |
| SetWindowsHookEx | 消息钩子 | GUI 程序 |
| AppInit_DLLs | 注册表自动加载 | 系统级 |
| Process Hollowing | 替换进程内存 | 高级隐藏 |

**Hook 类型对比：**

| 类型 | 原理 | 难度 | 适用场景 |
|------|------|------|---------|
| **Inline Hook** | 修改函数入口指令（5字节 JMP） | 中 | 任意函数 |
| **IAT Hook** | 修改导入表函数指针 | 低 | 导入的 API |
| **EAT Hook** | 修改导出表函数指针 | 低 | 导出的函数 |
| **VMT Hook** | 修改虚函数表指针 | 低 | C++ 虚函数 |
| **异常 Hook** | 利用异常处理机制 | 高 | 无修改检测场景 |

**Inline Hook 原理：**
```
原函数入口:                    Hook 后:
push ebp                      jmp hook_handler    ← 替换前 5 字节
mov ebp, esp                  ... (原指令)
sub esp, 0x40                 jmp original + 5    ← 跳回
...
```

**VMT Hook 原理（C++ 虚函数）：**
```
对象内存: [vtable_ptr] → [vtable] → [func0, func1, func2...]
替换 vtable 中的函数指针 → 指向 Hook 函数
适用于: COM 接口、C++ 多态类、游戏引擎对象
```

> **完整 DLL 注入 C 代码、MinHook、VMT/EAT/异常 Hook 代码** → **references/binary-re.md**

### 2.5 内存分析

**Cheat Engine 标准流程：**
```
1. 精确值扫描: 知道值(如血量=100) → 首次扫描 → 值变化 → 再次扫描 → 缩小范围
2. 模糊扫描: 不知道值 → 记录当前值 → 值变化 → "增加了/减少了" → 逐步缩小
3. AOB 特征码: 跨版本兼容 → 搜索字节模式 → 通配符 ?? 匹配变化字节
```

**指针链与基址定位：**
```
动态地址 → [指针1] → [指针2] → [基址+偏移] = 静态地址
基址 = 模块加载地址（不变）, 偏移 = 相对位移
多级指针: 基址 + offset1 → + offset2 → + offset3 = 目标地址
```

**AOB 特征码扫描（跨版本兼容）：**
```python
# 特征码: 55 8B EC 83 E4 F8 ?? ?? ?? 53 56 8B F1
# ?? = 通配符，匹配任意字节
# 找到特征码地址 + 偏移 = 目标函数/数据地址
```

> **完整 CE 流程、指针链追踪代码、AOB 扫描 Python 实现** → **references/binary-re.md**

### 2.5 .NET/Java 特化

**.NET 逆向：**
```
dnSpy: 打开 DLL → 浏览类结构 → 右键 Edit Method → Debug Attach
de4dot: 自动去除 .NET 混淆 → de4dot obfuscated.exe -o clean.exe
Harmony: 运行时补丁 → [HarmonyPatch] 标记 + Prefix/Postfix 方法
```

**Java 逆向：**
```
jadx-gui: 打开 .jar/.apk → 反编译为 Java 源码
CFR: java -jar cfr.jar target.class --outputdir output/
Java Agent: -javaagent:agent.jar 启动时注入字节码修改
```

> **完整 IDA 脚本、x64dbg 脚本、DLL 注入代码、.NET/Java 工作流** → **references/binary-re.md**

## 第三部分：移动端逆向

### 3.1 APK 分析

**APK 结构：**
```
app.apk
├── AndroidManifest.xml   # 清单（二进制 XML）
├── classes.dex           # DEX 字节码
├── lib/                  # Native SO（arm64-v8a/armeabi-v7a）
├── res/                  # 资源
└── assets/               # 原始资源
```

**反编译工具链：**
```
jadx-gui app.apk          → Java 源码分析（推荐首选）
apktool d app.apk -o out/ → Smali + 资源（可编辑重打包）
```

**关键搜索：**
```
"https://"     → API 端点    "AES"/"RSA" → 加密算法
"api_key"      → API 密钥    "SharedPreferences" → 本地存储
```

### 3.2 Smali 编辑

```smali
# 寄存器: v0-vN=本地, p0-pN=参数 (非静态 p0=this)

# 强制返回 true
const/4 v0, 0x1
return v0

# 方法调用
invoke-virtual {v0, v1}, Lcom/example/Foo;->bar(I)V
const-string v0, "Hello"
move-result-object v0
```

**重打包流程：**
```
apktool d → 编辑 smali → apktool b → zipalign → apksigner → adb install
```

### 3.3 Frida 动态插桩

**安装与启动：**
```bash
pip install frida-tools objection
# 检查设备架构
adb shell getprop ro.product.cpu.abilist
# 推送并启动 frida-server
adb push frida-server /data/local/tmp/
adb shell "chmod 755 /data/local/tmp/frida-server"
adb shell "/data/local/tmp/frida-server &"
# 绕过检测：改名或移到 /dev
# adb shell "mv /data/local/tmp/frida-server /data/local/tmp/fs-$(date +%s)"
```

**Hook Java（Android）：**
```javascript
Java.perform(function() {
    var Cls = Java.use("com.example.App");
    Cls.encrypt.overload('java.lang.String').implementation = function(input) {
        console.log("[*] encrypt input=" + input);
        var result = this.encrypt(input);
        console.log("[*] encrypt output=" + result);
        return result;
    };
    Cls.isRooted.implementation = function() { return false; };
});
```

**Hook Native：**
```javascript
Interceptor.attach(Module.findExportByName("libnative.so", "encrypt"), {
    onEnter(args) { console.log("[*] arg0=" + args[0].readUtf8String()); },
    onLeave(retval) { console.log("[*] ret=" + retval.readUtf8String()); }
});
```

**CLI 命令：**
```bash
frida -U -f com.app -l script.js --no-pause   # spawn 模式
frida -U com.app -l script.js                   # 附加模式
frida-trace -U -f com.app -j "*!*encrypt*"      # Java 方法追踪
frida-trace -U -f com.app -i "encrypt"           # Native 函数追踪
frida-discover -U -f com.app                     # 自动发现未知函数
frida-ps -Ua                                     # 列出已安装应用
```

**Stalker（指令级跟踪）：** 对目标函数做逐指令跟踪，适用于分析混淆后的加密逻辑。

**Objection 快速操作：**
```bash
objection -g com.app explore
android root disable       # 绕过 root 检测
android sslpinning disable # 绕过 SSL 锁定
android hooking list classes
android hooking watch class com.example.App
```

### 3.4 Xposed 框架

```java
// Xposed 模块核心
public class HookMain implements IXposedHookLoadPackage {
    public void handleLoadPackage(XC_LoadPackage.LoadPackageParam lpparam) {
        if (!lpparam.packageName.equals("com.target")) return;
        XposedHelpers.findAndHookMethod("com.target.App", lpparam.classLoader,
            "isRooted", new XC_MethodHook() {
                protected void afterHookedMethod(MethodHookParam param) {
                    param.setResult(false);  // 修改返回值
                }
            });
    }
}
```

**Frida vs Xposed：** Frida 适合动态快速分析，Xposed 适合长期持久使用。

### 3.5 游戏引擎逆向

| 引擎 | 特征 | 逆向方法 |
|------|------|---------|
| Unity Mono | Assembly-CSharp.dll | dnSpy 直接反编译 |
| Unity IL2CPP | libil2cpp.so + global-metadata.dat | Il2CppDumper → dump.cs + dummyDll |
| Unreal Engine | libUE4.so | GNames/GObjects dump → SDK 生成 |
| Cocos2d-x | libcocos2dcpp.so | Lua 提取 + Frida hook lua engine |

**IL2CPP 工作流：**
```
Il2CppDumper libil2cpp.so global-metadata.dat output/
→ dump.cs (类/方法定义) + script.json (地址映射)
→ Frida hook: Module.findBaseAddress("libil2cpp.so").add(RVA)
```

### 3.6 反检测绕过

**检测分类体系（通用）：**

| 检测类型 | 方法 | 绕过思路 |
|---------|------|---------|
| **签名校名** | 扫描已知工具特征码 | 改名/加壳/混淆 |
| **内存完整性** | 校验代码段/数据段 CRC | Hook 校验函数 |
| **进程检测** | 扫描可疑进程/模块 | 隐藏进程/改名 |
| **驱动检测** | 检测未签名/可疑驱动 | 使用签名驱动 |
| **调试器检测** | IsDebuggerPresent/ptrace/时间检测 | Patch/绕过 |
| **Hook 检测** | 检测函数入口被修改 | 使用无痕 Hook |
| **代码完整性** | 校验代码段 Hash | Hook 校验返回值 |
| **行为分析** | 分析操作模式（云端） | 模拟人类行为 |

**Android 反检测方案：**

| 检测类型 | 方案 |
|---------|------|
| Root 检测 | Magisk DenyList / Shamiko / KernelSU / Frida 脚本 |
| SSL 锁定 | Frida 脚本 / JustTrustMe / ReFlutter (Flutter) |
| 签名校验 | CorePatch / 手动 patch smali |
| 模拟器检测 | 修改 `ro.product.model` 等 prop |
| Play Integrity | Play Integrity Fix 模块 |
| Frida 检测 | Gadget / 改名 frida-server / 反检测脚本 |
| 调试检测 | Frida hook `ptrace` / Xposed 绕过 |

> **反外挂系统分析（BattlEye/EAC/Vanguard/VAC 详情）** → game-hacking skill `references/anti-cheat.md`

### 3.7 Android 脱壳

加固壳会将原始 DEX 加密，运行时才解密加载到内存。需要在运行时 dump。

| 工具 | 原理 | Root 要求 | 适用加固 |
|------|------|----------|---------|
| **FART** | ART 虚拟机 dump（修改 ROM） | 需要 Root | 通杀大多数壳 |
| **BlackDex** | 免 Root 脱壳（利用虚拟化） | 无需 Root | 常见加固 |
| **Frida dump** | Hook ClassLoader dump DEX | 需要 Root | 通用 |
| **Youpk** | 基于 ART 的 DEX dump | 需要刷入 | 强壳 |

**Frida dump DEX：**
```javascript
Java.perform(function() {
    var PathClassLoader = Java.use("dalvik.system.PathClassLoader");
    PathClassLoader.loadClass.overload('java.lang.String').implementation = function(name) {
        var cls = this.loadClass(name);
        if (name.indexOf("com.target") !== -1) {
            // 触发 dump：遍历 DEX 文件并写出
            console.log("[*] Loaded class: " + name);
        }
        return cls;
    };
});
```

### 3.8 网络抓包（免代理方案）

传统代理抓包在 SSL Pinning 场景下无效。以下是免代理方案：

| 工具 | 原理 | Root | 特点 |
|------|------|------|------|
| **R0capture** | Frida 绕 SSL 直接抓明文 | 需要 | 免代理，抓 SSL 明文 |
| **PCAPdroid** | VPN 模式抓包 | 不需要 | Android 端 App |
| **HttpCanary** | VPN 模式 HTTP 抓包 | 不需要 | 图形化 |
| **tcpdump** | 底层抓包 | 需要 | `adb shell tcpdump -i any -w /sdcard/cap.pcap` |

**R0capture 使用：**
```bash
frida -U -f com.target.app -l r0capture.js --no-pause
# 输出 pcap 文件，用 Wireshark 打开
```

### 3.9 ADB 高级用法

```bash
# App 信息
adb shell dumpsys package com.target.app       # 完整包信息
adb shell dumpsys activity com.target.app       # Activity 信息
adb shell dumpsys meminfo com.target.app        # 内存使用

# 启动组件
adb shell am start -n com.target.app/.LoginActivity
adb shell am start -a android.intent.action.VIEW -d "https://example.com"

# Package Manager
adb shell pm list packages -3                   # 第三方应用
adb shell pm path com.target.app                # APK 路径
adb shell pm dump com.target.app | grep -A5 "permissions"

# Content Provider 查询
adb shell content query --uri content://com.target.app/provider

# 数据备份（需应用允许）
adb backup -f backup.ab com.target.app
# 解包: java -jar abe.jar unpack backup.ab backup.tar
```

### 3.10 drozer 安全测试

```bash
# 连接设备
adb forward tcp:31415 tcp:31415
drozer console connect

# 信息收集
run app.package.info -a com.target.app          # 包详情
run app.package.attacksurface com.target.app    # 攻击面
run app.package.debuggable com.target.app       # 可调试应用列表

# Content Provider 测试
run scanner.provider.finduris -a com.target.app # 发现可访问 URI
run app.provider.query content://com.target.app/users  # 查询数据

# Activity / Service / Receiver
run app.activity.info -a com.target.app
run app.activity.start --component com.target.app com.target.app.DebugActivity
run app.service.info -a com.target.app
run app.broadcast.info -a com.target.app
```

### 3.11 Root 方案对比

| 方案 | 原理 | Android 版本 | 特点 |
|------|------|-------------|------|
| **Magisk** | Systemless 修改 boot | 6.0-15 | 主流，Zygisk 模块，Hide 功能 |
| **KernelSU** | 内核级 Root | 11+ | 更隐蔽，内核模块 |
| **APatch** | 内核补丁 | 11+ | 类似 KernelSU，不同实现 |

**Magisk 隐藏链路：** Magisk → Zygisk 启用 → DenyList 勾选目标 App → 安装 Shamiko 模块

**Play Integrity Fix：** Magisk 模块，通过注入 Google Play 服务伪造设备完整性认证，通过 Play Integrity API 检测。

### 3.12 APK 分析工具补充

| 工具 | 用途 | 命令/入口 |
|------|------|----------|
| **APKiD** | 识别壳/混淆器/编译器 | `apkid target.apk` |
| **MobSF** | 自动化安全分析平台 | `docker run -p 8000:8000 opensecurity/mobsf` |
| **Quark-Engine** | Android 恶意行为分析 | Python 库，量化恶意评分 |
| **APK Analyzer** | Android Studio 内置 | Build → Analyze APK |

```bash
# APKiD 识别
pip install apkid
apkid target.apk
# 输出: packer/compiler/obfuscator 信息

# MobSF 自动化分析
# 上传 APK → 自动生成安全报告（权限、API调用、硬编码密钥等）
```

### 3.13 SO 文件分析

Native SO 是 Android 逆向的重要目标（加密、签名校验常在 SO 中）。

```bash
# 基本信息
file libtarget.so                           # 架构识别
readelf -h libtarget.so                     # ELF 头
readelf -s libtarget.so | grep -i encrypt   # 符号表搜索
readelf -d libtarget.so                     # 动态依赖

# 导出函数（JNI 注册）
readelf -s libtarget.so | grep Java_        # JNI 函数
readelf -s libtarget.so | grep -E "(encrypt|decrypt|sign|verify|key)"
```

**IDA 分析 Android SO：**
```
1. 打开 SO → 选择 ARM/ARM64 架构
2. 搜索字符串: "encrypt", "key", "secret", "JNI"
3. 搜索 JNI_OnLoad → 通常有动态注册和反调试
4. 关注 RegisterNatives 调用 → 动态注册的 native 方法
5. F5 伪代码 → 分析加密逻辑
```

**JNI 函数识别：**
```
静态注册: Java_com_example_App_encrypt → 直接搜索函数名
动态注册: JNI_OnLoad 中 RegisterNatives → 搜索 RegisterNatives 调用
```

### 3.14 SSL Pinning 绕过（完整方案）

| App 类型 | 绕过方案 |
|---------|---------|
| 标准 Java/OkHttp | Frida SSL 脚本 / LSPosed JustTrustMe |
| Network Security Config | APK 重打包修改 res/xml/network_security_config.xml |
| Flutter | ReFlutter 修改 libflutter.so |
| 自定义 SSL | 逆向 SO 中的 SSL 验证函数并 Hook |

> **完整 Frida 脚本、Xposed 模板、IL2CppDumper 流程、脱壳脚本** → **references/mobile-re.md**

## 第四部分：协议与接口逆向

### 4.1 流量捕获

| 协议 | 工具 | 方法 |
|------|------|------|
| HTTP/HTTPS | mitmproxy / Burp Suite | 代理拦截 + SSL 绕过 |
| WebSocket | DevTools / mitmproxy | WS 面板 / addon 脚本 |
| TCP/UDP | Wireshark / tcpdump | 抓包过滤器 |
| BLE | nRF Sniffer + Wireshark | GATT 服务分析 |
| USB | USBPcap + Wireshark | 设备通信分析 |

**mitmproxy 脚本：**
```python
from mitmproxy import http, ctx
class LogAddon:
    def request(self, flow: http.HTTPFlow):
        ctx.log.info(f"[REQ] {flow.request.method} {flow.request.url}")
    def response(self, flow: http.HTTPFlow):
        ctx.log.info(f"[RSP] {flow.response.status_code}")
```

### 4.2 协议结构分析

**识别模式：**
```
┌──────────┬──────────┬──────────────────────┐
│  Header  │  Length  │     Payload          │
│ (固定)    │ (变长)    │  (Length 指定)        │
└──────────┴──────────┴──────────────────────┘

长度字段: 固定长度 / TLV / 分隔符 / 长度前缀
字节序: 大端(网络标准) / 小端(x86)
```

**Python struct 解析：**
```python
import struct
msg_type, msg_len = struct.unpack('>HH', data[:4])  # 大端 2x16位
payload = data[4:4+msg_len]
```

### 4.3 序列化格式逆向

| 格式 | 识别特征 | 解码工具 |
|------|---------|---------|
| Protobuf | `0x0a` 开头，varint 编码 | `protoc --decode_raw` / blackboxprotobuf |
| MessagePack | `0xc0-0xdf` 前缀 | msgpack Python 库 |
| Thrift | `0x80` 开头 | Thrift IDL |
| CBOR | major type 前 3 bit | cbor2 Python 库 |

**Protobuf 逆向（无需 .proto）：**
```python
import blackboxprotobuf
data = open('sample.bin', 'rb').read()
message, typedef = blackboxprotobuf.decode_message(data)
```

**gRPC 反射：**
```bash
grpcurl -plaintext localhost:50051 list              # 列出服务
grpcurl -plaintext localhost:50051 describe pkg.Svc  # 描述服务
```

### 4.4 协议重放

```python
from scapy.all import *
pkt = IP(dst="10.0.0.1") / TCP(dport=8080) / Raw(load=b"\x01\x00\x05hello")
resp = sr1(pkt)
```

### 4.5 协议文档化

**字段表模板：**
```markdown
| 偏移 | 长度 | 类型 | 字段名 | 说明 |
|------|------|------|--------|------|
| 0x00 | 2 | uint16 BE | msg_type | 消息类型 |
| 0x02 | 2 | uint16 BE | msg_len | 数据长度 |
```

> **Wireshark 过滤器、Scapy 示例、Protobuf 详解、Lua dissector 模板** → **references/protocol-re.md**
## 统一工具速查表

### 静态分析

| 工具 | 用途 | 适用领域 |
|------|------|---------|
| **IDA Pro** | 反汇编、伪代码、脚本 | 二进制 |
| **Ghidra** | 免费反编译器（NSA 出品） | 二进制 |
| **Binary Ninja** | 现代化逆向工具，API 友好 | 二进制 |
| **dnSpy** | .NET 反编译/调试/编辑 | .NET / Unity Mono |
| **jadx-gui** | Java/Android 反编译 | APK / Java |
| **apktool** | APK 反编译/重打包 | APK |
| **class-dump** | ObjC 头文件提取 | iOS |
| **DIE (Detect It Easy)** | 编译器/壳识别 | 二进制 |
| **Il2CppDumper** | Unity IL2CPP 命令导出 | Unity IL2CPP |
| **synchrony** | JS 反混淆 | Web |
| **webcrack** | Webpack + obfuscator 还原 | Web |

### 动态分析

| 工具 | 用途 | 适用领域 |
|------|------|---------|
| **x64dbg** | Windows 调试器 | 二进制 |
| **WinDbg** | Windows 内核/用户态调试 | 二进制 |
| **GDB** | Linux 调试器 | 二进制 |
| **Frida** | 动态插桩（Java/Native/ObjC） | 移动端 / 二进制 |
| **Xposed/LSPosed** | Android 框架级 Hook | 移动端 |
| **Cycript** | iOS 运行时探索 | iOS |
| **Objection** | 快速移动安全评估 | 移动端 |
| **Cheat Engine** | 内存扫描/修改 | 二进制 |
| **Process Monitor** | 系统调用监控 | 二进制 |

### 网络分析

| 工具 | 用途 | 适用领域 |
|------|------|---------|
| **Wireshark** | 全协议抓包分析 | 协议 |
| **mitmproxy** | HTTP(S) 代理 + 脚本 | Web / 协议 |
| **Burp Suite** | Web 渗透测试套件 | Web |
| **tcpdump** | 命令行抓包 | 协议 |
| **Scapy** | 包构造/重放/Fuzzing | 协议 |

### Web 分析

| 工具 | 用途 |
|------|------|
| **Chrome DevTools** | F12 网络/元素/控制台 |
| **curl** | HTTP 请求复现 |
| **jq** | JSON 格式化过滤 |
| **whatweb / wappalyzer** | 技术栈识别 |
| **ffuf** | 目录/参数 Fuzz |

### 加密/编码

| 工具 | 用途 |
|------|------|
| **CyberChef** | 编码/解码/加解密瑞士军刀 |
| **jwt.io** | JWT 解码调试 |
| **hashcat** | 哈希破解 |
| **openssl** | 证书/加密命令行 |
| **protoc** | Protobuf 编解码 |

### 移动安全测试

| 工具 | 用途 | 参考 |
|------|------|------|
| **OWASP MASTG** | 移动安全测试权威指南 | mas.owasp.org/MASTG |
| **drozer** | Android 攻击面分析 | drozer console connect |
| **MobSF** | 自动化安全分析平台 | docker run opensecurity/mobsf |
| **APKiD** | APK 壳/混淆器识别 | apkid target.apk |
| **Quark-Engine** | Android 恶意行为分析 | Python 库 |

### 安全测试（Web）

| 工具 | 用途 |
|------|------|
| **sqlmap** | SQL 注入检测 |
| **nuclei** | 模板化漏洞扫描 |
| **nikto** | Web 服务器扫描 |
| **hydra** | 暴力破解 |
| **jwt_tool** | JWT 安全测试 |

## 常见错误

### Web 逆向

| 错误 | 正确做法 |
|------|---------|
| 跳过指纹直接抓包 | 先识别技术栈，再决定分析策略 |
| 只看一个请求下结论 | 按时间线分析所有请求，理解依赖关系 |
| curl 复现失败不查 JS | 检查参数是否被前端加密/签名/编码 |
| 硬编码 Token | 实现登录流程，自动获取刷新 |
| 忽略速率限制 | 探测限流阈值，加合理延迟 |
| 只 Hook 一层加密 | Network 面板对比 Hook 密文与实际请求体 |

### 二进制逆向

| 错误 | 正确做法 |
|------|---------|
| 未脱壳直接分析 | 先 DIE/PEiD 查壳，脱壳后再静态分析 |
| 硬编码地址计算 | 注意 ASLR，使用相对偏移（基址+RVA） |
| 混淆 32/64 位 | `file` 命令确认，选择对应分析工具 |
| 忽略调用约定 | x86: cdecl/stdcall/fastcall，x64: Microsoft/System V |

### 移动端逆向

| 错误 | 正确做法 |
|------|---------|
| 未检查混淆直接分析 | ProGuard/R8 会混淆类名方法名，先用 jadx 搜索字符串定位 |
| 忘记 SSL 锁定 | 抓包前先 Frida `sslpinning disable` 或 Xposed JustTrustMe |
| IL2CPP/Mono 混淆 | `libil2cpp.so` 存在 = IL2CPP，`Assembly-CSharp.dll` 存在 = Mono |
| 重打包未禁用签名验证 | CorePatch 或 patch smali 中的签名校验 |

### 协议逆向

| 错误 | 正确做法 |
|------|---------|
| 假设明文传输 | 用熵分析检测加密，检查是否有长度字段编码 |
| 忽略字节序 | 发送已知值（如 0x12345678）观察字节排列 |
| 混淆序列化格式 | protobuf 开头 0x0a，msgpack 前缀 0xc0-0xdf |
| 忽略压缩 | 有些协议先压缩后加密，解密后还需 zlib/gzip 解压 |

## 速查表

| 领域 | 关键活动 | 主要产出 |
|------|---------|---------|
| **Web** | 指纹、抓包、认证逆向、加密还原 | API 文档 + 自动化脚本 |
| **二进制** | 静态分析、动态调试、Hook | 功能逻辑文档 + 补丁/Hook 代码 |
| **移动端** | APK/IPA 分析、Frida Hook、引擎逆向 | 关键逻辑还原 + 绕过方案 |
| **协议** | 抓包、结构分析、格式还原 | 协议文档 + 复现代码 |


======================================================================
# 参考文档 (References)
======================================================================


## binary-re

# 二进制逆向参考手册

## 一、PE 文件结构

### PE 头结构

```
┌─────────────────────┐ 0x00
│   DOS Header        │ "MZ" 魔数, e_lfanew → NT Headers
├─────────────────────┤
│   DOS Stub          │ "This program cannot be run in DOS mode"
├─────────────────────┤ e_lfanew
│   PE Signature      │ "PE\0\0"
├─────────────────────┤
│   File Header       │ Machine, NumberOfSections, TimeDateStamp
├─────────────────────┤
│   Optional Header   │ AddressOfEntryPoint, ImageBase, SectionAlignment
├─────────────────────┤
│   Section Headers   │ .text, .data, .rdata, .rsrc, .reloc
└─────────────────────┘
```

### 重要段

| 段名 | 内容 | 属性 |
|------|------|------|
| `.text` | 可执行代码 | R-X |
| `.data` | 已初始化全局变量 | RW- |
| `.rdata` | 只读数据（常量、导入表） | R-- |
| `.rsrc` | 资源（图标、对话框、版本信息） | R-- |
| `.reloc` | 重定位表 | R-- |
| `.rva`/`.idata` | 导入表 | R-- |

### Python pefile 解析

```python
import pefile

pe = pefile.PE("target.exe")
print(f"Entry Point: 0x{pe.OPTIONAL_HEADER.AddressOfEntryPoint:x}")
print(f"Image Base: 0x{pe.OPTIONAL_HEADER.ImageBase:x}")

# 遍历段
for section in pe.sections:
    print(f"{section.Name.decode().rstrip(chr(0)):8s} VA=0x{section.VirtualAddress:x} Size=0x{section.Misc_VirtualSize:x}")

# 遍历导入
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    print(f"\n{entry.dll.decode()}")
    for imp in entry.imports:
        print(f"  {imp.name.decode() if imp.name else 'ordinal':40s} @ 0x{imp.address:x}")
```

## 二、ELF 文件结构

```bash
# 查看 ELF 头
readelf -h target.elf

# 查看段/节
readelf -S target.elf       # 节头
readelf -l target.elf       # 程序头（段）

# 查看符号
readelf -s target.elf       # 符号表
nm target.elf               # 符号列表
objdump -d target.elf       # 反汇编

# 查看动态链接
readelf -d target.elf       # 动态段
ldd target.elf              # 依赖库
```

### 关键节

| 节名 | 内容 |
|------|------|
| `.text` | 代码段 |
| `.plt` | 过程链接表（动态函数调用跳板） |
| `.got` | 全局偏移表（外部函数/变量地址） |
| `.data` | 已初始化数据 |
| `.bss` | 未初始化数据 |
| `.rodata` | 只读数据 |

## 三、IDA Pro 进阶

### 快捷键

| 快捷键 | 功能 | 快捷键 | 功能 |
|--------|------|--------|------|
| F5 | 伪代码（Hex-Rays） | Esc | 返回上一视图 |
| X | 交叉引用 | N | 重命名 |
| G | 跳转到地址 | ; | 添加注释 |
| Y | 修改类型 | H | 十进制/十六进制切换 |
| P | 创建函数 | U | 取消定义 |
| D | 数据类型切换 | C | 转为代码 |
| Space | 图形/文本切换 | Ctrl+F | 搜索 |

### IDAPython 脚本

```python
import idautils, idc, idaapi

# 搜索字符串
for s in idautils.Strings():
    if "encrypt" in str(s).lower():
        print(f"0x{s.ea:x}: {s}")

# 枚举所有函数
for func_ea in idautils.Functions():
    name = idc.get_func_name(func_ea)
    if "key" in name.lower() or "crypt" in name.lower():
        print(f"0x{func_ea:x}: {name}")

# 修改字节（Patch）
idc.patch_byte(addr, 0x90)  # NOP

# 获取函数调用图
func = idaapi.get_func(here())
for xref in idautils.CodeRefsTo(func.start_ea, 0):
    print(f"Called from: 0x{xref:x} ({idc.get_func_name(xref)})")
```

### 常见模式识别

```asm
; 函数序言 (x86)
push ebp
mov ebp, esp
sub esp, 0x40        ; 局部变量空间

; 函数序言 (x64)
push rbp
mov rbp, rsp
sub rsp, 0x40

; switch 跳转表: 间接跳转 + 表
cmp eax, 5
ja default
jmp [table + eax*4]

; 虚函数调用 (C++)
mov ecx, [this]           ; this 指针
mov eax, [ecx]            ; vtable
call [eax + 0x10]         ; 虚函数偏移
```

## 四、Ghidra 工作流

```
1. File → Import File → 选择二进制
2. Auto-Analysis → 是（自动分析）
3. Search → For Strings → 搜索关键字符串
4. 右键函数 → Decompile（伪代码）
5. Window → Defined Strings → 定位密钥/URL
6. Script Manager → 运行分析脚本
```

### Ghidra Python 脚本

```python
# 在 Ghidra Script Manager 中运行
from ghidra.program.model.listing import CodeUnit
from ghidra.app.decompiler import DecompInterface

# 搜索字符串
listing = currentProgram.getListing()
for s in currentProgram.getListing().getDefinedData(True):
    if "api" in str(s.getValue()).lower():
        print(f"0x{s.getAddress()}: {s.getValue()}")

# 反编译函数
decomp = DecompInterface()
decomp.openProgram(currentProgram)
func = getGlobalFunctions("main")[0]
result = decomp.decompileFunction(func, 60, None)
print(result.getDecompiledFunction().getC())
```

## 五、x64dbg 调试

### 快捷键

| 快捷键 | 功能 |
|--------|------|
| F2 | 设置/取消断点 |
| F7 | 单步步入（Step Into） |
| F8 | 单步步过（Step Over） |
| F9 | 运行 |
| Ctrl+F9 | 运行到返回（Step Until Return） |
| Ctrl+G | 跳转到地址 |
| Space | 修改汇编指令 |

### 反调试绕过

```asm
; IsDebuggerPresent 补丁
; 找到调用: call IsDebuggerPresent
; 改为: xor eax, eax; nop (返回 0)

; 手动补丁方法:
; 1. 在 IsDebuggerPresent 下断点
; 2. 命中后修改 EAX = 0
; 3. 或直接 patch: mov eax, 0; ret

; NtQueryInformationProcess 绕过
; 在调用处下断点，修改返回值 ProcessDebugPort = 0

; 时间检测绕过
; 使用硬件断点避免 rdtsc 检测
; 或 patch rdtsc: xor eax,eax; xor edx,edx
```

### 脱壳通用方法

```
1. ESP 定律:
   - F8 单步到 OEP 附近
   - ESP 变化后设硬件断点 (Hardware Breakpoint on ESP)
   - F9 运行到 OEP

2. 单步跟踪:
   - F7/F8 一步步跟踪
   - 遇到向上跳转用 F4 跳过循环
   - 到达大跳转（jmp far）通常就是 OEP

3. 内存断点:
   - 在 .text 段设内存执行断点
   - 脱壳代码执行完后会跳到 OEP 触发断点
```

## 六、DLL 注入

### CreateRemoteThread 注入（C）

```c
#include <windows.h>
#include <stdio.h>

int main(int argc, char* argv[]) {
    DWORD pid = atoi(argv[1]);
    const char* dll_path = "C:\\path\\to\\inject.dll";

    // 1. 打开目标进程
    HANDLE hProc = OpenProcess(PROCESS_ALL_ACCESS, FALSE, pid);
    if (!hProc) { printf("OpenProcess failed: %d\n", GetLastError()); return 1; }

    // 2. 在目标进程分配内存
    LPVOID remote_mem = VirtualAllocEx(hProc, NULL, strlen(dll_path)+1,
        MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE);

    // 3. 写入 DLL 路径
    WriteProcessMemory(hProc, remote_mem, dll_path, strlen(dll_path)+1, NULL);

    // 4. 创建远程线程调用 LoadLibraryA
    HANDLE hThread = CreateRemoteThread(hProc, NULL, 0,
        (LPTHREAD_START_ROUTINE)GetProcAddress(GetModuleHandle("kernel32.dll"), "LoadLibraryA"),
        remote_mem, 0, NULL);

    WaitForSingleObject(hThread, INFINITE);

    // 清理
    VirtualFreeEx(hProc, remote_mem, 0, MEM_RELEASE);
    CloseHandle(hThread);
    CloseHandle(hProc);
    printf("Injection complete!\n");
    return 0;
}
```

### Inline Hook（MinHook）

```c
#include <MinHook.h>

typedef int (WINAPI *MessageBoxA_t)(HWND, LPCSTR, LPCSTR, UINT);
MessageBoxA_t fpMessageBoxA = NULL;

int WINAPI HookedMessageBoxA(HWND hWnd, LPCSTR lpText, LPCSTR lpCaption, UINT uType) {
    printf("[HOOK] MessageBox: %s\n", lpText);
    return fpMessageBoxA(hWnd, "Hooked!", lpCaption, uType);
}

void InstallHook() {
    MH_Initialize();
    MH_CreateHookApi(L"user32", "MessageBoxA", &HookedMessageBoxA, (LPVOID*)&fpMessageBoxA);
    MH_EnableHook(MH_ALL_HOOKS);
}
```

### VMT Hook（虚函数表 Hook）

```c
// C++ 虚函数表 Hook — 适用于 COM 接口、游戏引擎对象
// 对象内存: [vtable_ptr] → [vtable] → [func0, func1, func2...]

void** GetVTable(void* obj) {
    return *(void***)obj;  // 第一个成员是指向 vtable 的指针
}

void VMT_Hook(void* obj, int index, void* hookFunc, void** origFunc) {
    void** vtable = GetVTable(obj);
    DWORD oldProtect;
    VirtualProtect(&vtable[index], sizeof(void*), PAGE_EXECUTE_READWRITE, &oldProtect);
    if (origFunc) *origFunc = vtable[index];  // 保存原始函数
    vtable[index] = hookFunc;                  // 替换为 Hook 函数
    VirtualProtect(&vtable[index], sizeof(void*), oldProtect, &oldProtect);
}

// 使用示例: Hook 虚函数表第 3 个函数
// typedef HRESULT (__stdcall* Present_t)(void*, UINT, UINT);
// Present_t origPresent = NULL;
// HRESULT __stdcall HookedPresent(void* swapChain, UINT syncInterval, UINT flags) {
//     // 自定义渲染逻辑（Overlay 等）
//     return origPresent(swapChain, syncInterval, flags);
// }
// VMT_Hook(swapChain, 8, HookedPresent, (void**)&origPresent);
```

### AOB 特征码扫描

```python
import ctypes
from ctypes import wintypes

def aob_scan(process_handle, pattern, mask, start=0, size=0x7FFFFFFF):
    """在目标进程中扫描特征码
    pattern: bytes, 如 b'\x55\x8B\xEC\x83'
    mask: str, 如 'xxxx??xx' (x=精确匹配, ??=通配)
    """
    # 读取内存
    data = ctypes.create_string_buffer(size)
    bytes_read = ctypes.c_size_t()
    ctypes.windll.kernel32.ReadProcessMemory(
        process_handle, ctypes.c_void_p(start), data, size, ctypes.byref(bytes_read))

    # 扫描
    for i in range(bytes_read.value - len(pattern)):
        match = True
        for j in range(len(pattern)):
            if mask[j] == 'x' and data[i+j] != pattern[j]:
                match = False
                break
        if match:
            return start + i
    return None

# 示例: 搜索 55 8B EC 83 E4 F8 ?? ?? ?? 53 56 8B F1
# addr = aob_scan(hProc, b'\x55\x8B\xEC\x83\xE4\xF8\x00\x00\x00\x53\x56\x8B\xF1',
#                  'xxxxxx???xxxx')
```

### 指针链与基址定位

```python
# 多级指针追踪: 基址 + offset1 → + offset2 → + offset3 = 目标地址
def read_pointer_chain(hProc, base, offsets):
    """追踪多级指针链"""
    addr = base
    for offset in offsets:
        addr = read_memory(hProc, addr, 4)  # 读取指针值
        if addr == 0:
            return None
        addr += offset
    return addr

# 示例: game.exe+0x123456 → +0x10 → +0x20 → +0x4 = 血量地址
# base = get_module_base("game.exe") + 0x123456
# hp_addr = read_pointer_chain(hProc, base, [0x10, 0x20, 0x4])
```

## 七、.NET 逆向

### dnSpy 工作流

```
1. 打开 .exe 或 .dll
2. 浏览 Assembly → Namespace → Class → Methods
3. 右键方法 → Edit Method (IL) 或 Edit Method (C#)
4. Debug → Attach to Process → 选择 .NET 进程
5. 设置断点 → 触发 → 查看变量
```

### de4dot 反混淆

```bash
# 自动检测并去除 .NET 混淆
de4dot obfuscated.exe -o clean.exe

# 指定混淆器
de4dot obfuscated.exe -p dotfuscator -o clean.exe
```

### Harmony 补丁（运行时修改 .NET 方法）

```csharp
using HarmonyLib;

// 前置补丁：方法执行前
[HarmonyPatch(typeof(TargetClass), "TargetMethod")]
class Patch {
    static bool Prefix(ref int __result) {
        __result = 999;  // 修改返回值
        return false;    // false = 不执行原方法
    }
}

// 启动
var harmony = new Harmony("com.example.patch");
harmony.PatchAll();
```

## 八、Java 逆向

### jadx-gui 工作流

```bash
jadx-gui target.jar     # 或 target.apk
# 搜索字符串、类、方法
# 反编译为 Java 源码
# 导出为 Gradle 项目
```

### CFR 命令行反编译

```bash
java -jar cfr.jar target.class --outputdir output/
java -jar cfr.jar target.jar --outputdir output/
# 支持 Java 21+, 处理 lambda、switch expression 等新语法
```

### Java Agent 注入

```java
// Agent 类
public class MyAgent {
    public static void premain(String args, Instrumentation inst) {
        inst.addTransformer((loader, className, classBeingRedefined, protectionDomain, classfileBuffer) -> {
            if (className.equals("com/example/Target")) {
                System.out.println("[Agent] Transforming: " + className);
                // 使用 ASM 修改字节码
                ClassReader cr = new ClassReader(classfileBuffer);
                ClassWriter cw = new ClassWriter(cr, ClassWriter.COMPUTE_FRAMES);
                cr.accept(new MyClassVisitor(cw), 0);
                return cw.toByteArray();
            }
            return null;
        });
    }
}
# 启动: java -javaagent:agent.jar -jar target.jar
```



## mobile-re

# 移动端逆向参考手册

## 一、APK 结构与反编译

### APK 结构

```
app.apk (ZIP)
├── AndroidManifest.xml      # 应用清单（二进制 XML）
├── classes.dex              # 主 DEX 字节码
├── lib/                     # Native SO 库（armeabi-v7a/arm64-v8a/x86_64）
├── res/                     # 编译后的资源
├── assets/                  # 原始资源
├── resources.arsc           # 资源索引表
└── META-INF/                # 签名信息
```

### jadx-gui 分析

```bash
jadx-gui app.apk
# Ctrl+Shift+F 文本搜索 → API URL、密钥、硬编码凭证
# Ctrl+N 类搜索 → 定位特定类
# X 交叉引用 → 查找方法/字段所有调用点
```

### apktool 工作流

```bash
apktool d app.apk -o app_decompiled/    # 反编译
apktool b app_decompiled/ -o app_mod.apk # 重新打包
zipalign -v 4 app_mod.apk app_aligned.apk
apksigner sign --ks my.keystore --ks-pass pass:123456 app_aligned.apk
adb install app_aligned.apk
```

## 二、Smali 编程

### 寄存器与方法签名

```smali
# v0,v1... = 本地寄存器, p0,p1... = 参数寄存器
# 非静态方法 p0=this, p1=第一个参数
# 静态方法 p0=第一个参数

.method public onCreate(Landroid/os/Bundle;)V
    .registers 4
    invoke-super {p0, p1}, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V
    return-void
.end method
```

### 常用操作码

```smali
invoke-virtual {v0, v1}, Lcom/example/Foo;->bar(I)V    # 调用实例方法
invoke-static {v0}, Lcom/Util;->encrypt(Ljava/lang/String;)Ljava/lang/String;
const-string v0, "Hello"     # 字符串常量
move-result-object v0        # 获取返回值
return-object v0             # 返回对象
if-eqz v0, :label            # if (v0 == 0) goto label
```

### 编辑示例：强制返回 true

```smali
.method public isRegistered()Z
    .registers 2
    const/4 v0, 0x1    # v0 = 1 (true)
    return v0
.end method
```

## 三、IPA 分析

```bash
# class-dump 提取 ObjC 头文件
class-dump -H Payload/App.app/App -o headers/

# Cycript 运行时探索
cycript -p AppName
UIApp.keyWindow.rootViewController

# Flexdecrypt 解密 App Store 应用
flexdecrypt /path/to/App
```

## 四、Frida 完整参考

### 环境搭建

```bash
pip install frida-tools objection
# 下载 frida-server 推送到设备
adb push frida-server /data/local/tmp/
adb shell "chmod 755 /data/local/tmp/frida-server && /data/local/tmp/frida-server &"
```

### CLI 命令

```bash
frida -U -f com.example.app -l script.js --no-pause  # spawn 模式
frida -U com.example.app -l script.js                  # 附加模式
frida-ps -Ua                                           # 列出应用
frida-trace -U -f com.example.app -j "*!*encrypt*"     # Java 方法追踪
frida-trace -U -f com.example.app -i "encrypt"           # Native 函数追踪
frida-discover -U -f com.example.app                     # 自动发现函数
```

### frida-discover（自动函数发现）

```bash
# 黑盒分析：不需要知道函数名，自动探测可 Hook 的函数
# 输出 CSV 格式函数列表，可用于后续精确 Hook
```

### Stalker（指令级跟踪）

```javascript
// 指令级别跟踪目标函数，适用于分析混淆后的加密逻辑
Interceptor.attach(Module.findExportByName("lib.so", "target"), {
    onEnter(args) {
        Stalker.follow(this.threadId, {
            events: { call: true, ret: true },
            onCallSummary(summary) { console.log(JSON.stringify(summary)); }
        });
    },
    onLeave(retval) {
        Stalker.unfollow(this.threadId);
        Stalker.garbageCollect();
    }
});
```

### Frida 检测绕过（来自官方文档）

```
1. 改名 frida-server → 随机名称
2. 移动到 /dev/ 目录
3. 使用 frida-gadget 代替 frida-server（免 Root 方案）
4. 修改监听端口: frida-server -l 0.0.0.0:8888
```

### Hook Java 方法（Android）

```javascript
Java.perform(function() {
    var MainActivity = Java.use("com.example.MainActivity");

    // Hook 方法（带重载）
    MainActivity.encrypt.overload('java.lang.String').implementation = function(input) {
        console.log("[*] encrypt() input=" + input);
        var result = this.encrypt(input);
        console.log("[*] encrypt() output=" + result);
        return result;
    };

    // 修改返回值
    MainActivity.isRegistered.implementation = function() {
        return true;
    };
});
```

### Hook Native 函数

```javascript
// Hook SO 中的函数
Interceptor.attach(Module.findExportByName("libnative.so", "encrypt"), {
    onEnter: function(args) {
        console.log("[*] arg0=" + args[0].readUtf8String());
    },
    onLeave: function(retval) {
        console.log("[*] retval=" + retval.readUtf8String());
    }
});

// Hook 指定地址
var libBase = Module.findBaseAddress("libnative.so");
Interceptor.attach(libBase.add(0x1234), { onEnter(args) { /* ... */ }, onLeave(retval) { /* ... */ } });
```

### 内存操作

```javascript
// 读写
var bytes = Memory.readByteArray(ptr("0x12345678"), 64);
Memory.writeByteArray(ptr("0x12345678"), [0x90, 0x90, 0x90, 0x90]);

// 扫描
Memory.scan(Module.findBaseAddress("lib.so"), 0x100000, "48 89 e5", {
    onMatch(address, size) { console.log("Found: " + address); },
    onComplete() { console.log("Done"); }
});
```

### ObjC Bridge（iOS）

```javascript
if (ObjC.available) {
    var VC = ObjC.classes.ViewController;
    Interceptor.attach(VC['- viewDidAppear:'].implementation, {
        onEnter(args) { console.log("[*] viewDidAppear"); }
    });
    // 遍历实例
    ObjC.choose(ObjC.classes.UIButton, {
        onMatch(obj) { console.log("UIButton: " + obj.description()); },
        onComplete() {}
    });
}
```

### Frida Gadget（非 Root）

```bash
apktool d app.apk -o app_gadget/
# 将 libfrida-gadget.so 复制到 lib/arm64-v8a/
# 在 Application smali 中添加: System.loadLibrary("frida-gadget")
apktool b app_gadget/ -o app_gadget.apk
# 签名安装后: frida -U Gadget -l script.js
```

### Objection 常用命令

```bash
objection -g com.example.app explore
android root disable              # 绕过 root 检测
android sslpinning disable        # 绕过 SSL 锁定
android hooking list classes      # 列出所有类
android hooking watch class com.example.App  # 监控类方法
ios sslpinning disable
ios keychain dump
```

### SSL 解锁脚本

```javascript
Java.perform(function() {
    // TrustManager 绕过
    try {
        var TMI = Java.use("com.android.org.conscrypt.TrustManagerImpl");
        TMI.verifyChain.implementation = function() { return arguments[0]; };
    } catch(e) {}
    // OkHttp3 CertificatePinner
    try {
        var CP = Java.use("okhttp3.CertificatePinner");
        CP.check.overload('java.lang.String','java.util.List').implementation = function() {};
    } catch(e) {}
    // WebView SSL
    try {
        var WVC = Java.use("android.webkit.WebViewClient");
        WVC.onReceivedSslError.implementation = function(v,h,e) { h.proceed(); };
    } catch(e) {}
    console.log("[*] SSL bypass loaded");
});
```

### Root 检测绕过脚本

```javascript
Java.perform(function() {
    // 直接修改返回值
    try {
        var RD = Java.use("com.example.security.RootDetection");
        RD.isRooted.implementation = function() { return false; };
    } catch(e) {}
    // 文件检测绕过
    var File = Java.use("java.io.File");
    File.exists.implementation = function() {
        var p = this.getAbsolutePath();
        if (p.indexOf("su")!==-1 || p.indexOf("Superuser")!==-1) return false;
        return this.exists();
    };
    // Build.TAGS
    Java.use("android.os.Build").TAGS.value = "release-keys";
});
```

## 五、Xposed 框架

### 模块结构

```java
public class HookMain implements IXposedHookLoadPackage {
    @Override
    public void handleLoadPackage(XC_LoadPackage.LoadPackageParam lpparam) throws Throwable {
        if (!lpparam.packageName.equals("com.example.target")) return;

        XposedHelpers.findAndHookMethod("com.example.target.SecurityManager",
            lpparam.classLoader, "isRooted", new XC_MethodHook() {
                @Override
                protected void afterHookedMethod(MethodHookParam param) {
                    param.setResult(false);
                }
            });
    }
}
```

```
// assets/xposed_init
com.example.xposed.HookMain
```

### Frida vs Xposed

| 特性 | Frida | Xposed/LSPosed |
|------|-------|----------------|
| Root 要求 | 可用 Gadget 绕过 | 必须 Root |
| 语言 | JavaScript | Java |
| 即时修改 | 支持（热重载） | 需重启应用 |
| Native Hook | 原生支持 | 需额外库 |
| 持久性 | 临时 | 永久 |
| iOS 支持 | 支持 | 不支持 |

## 六、Unity 游戏引擎逆向

### Unity Mono 模式

```bash
# DLL 位置: assets/bin/Data/Managed/Assembly-CSharp.dll
# 用 dnSpy 打开反编译，查看 MonoBehaviour 方法（Awake/Start/Update）
```

### Unity IL2CPP 模式

```bash
# 识别: libil2cpp.so + global-metadata.dat
# Il2CppDumper
./Il2CppDumper libil2cpp.so global-metadata.dat output/
# 输出: dump.cs（类/方法定义）, script.json（地址映射）, stringliteral.json（字符串字面量）
# script.json 可导入 IDA/Ghidra 用于重命名函数
```

**Metadata 版本差异：**
```
MetadataVersion 24: Unity 5.x
MetadataVersion 27: Unity 2017-2018
MetadataVersion 29: Unity 2019-2020
MetadataVersion 29 (v2): Unity 2021+
MetadataVersion 29 (v3): Unity 2022+
# Il2CppDumper 自动检测版本，新版本可能需要更新工具
```

**IL2CPP API 动态查找（无需地址）：**
```javascript
// 通过 IL2CPP 导出 API 动态查找函数，不依赖 Il2CppDumper 地址
function il2cpp_resolve(className, methodName, paramCount) {
    var domain = new NativeFunction(
        Module.findExportByName(null, "il2cpp_domain_get"), 'pointer', [])();
    var klass = new NativeFunction(
        Module.findExportByName(null, "il2cpp_class_from_name"),
        'pointer', ['pointer', 'pointer', 'pointer'])(
            ptr(0), Memory.allocUtf8String(""), Memory.allocUtf8String(className));
    var method = new NativeFunction(
        Module.findExportByName(null, "il2cpp_class_get_method_from_name"),
        'pointer', ['pointer', 'pointer', 'int'])(
            klass, Memory.allocUtf8String(methodName), paramCount);
    return method;
}
// 用法: var addr = il2cpp_resolve("GameManager", "AddGold", 1);
// Interceptor.attach(addr, { onEnter(args) { ... } });
```

### Frida Hook IL2CPP

```javascript
var libil2cpp = Module.findBaseAddress("libil2cpp.so");
var addGoldAddr = libil2cpp.add(0x1234567); // RVA from Il2CppDumper
Interceptor.attach(addGoldAddr, {
    onEnter(args) {
        console.log("[*] AddGold amount=" + args[1].toInt32());
        args[1] = ptr(999999); // 修改参数
    }
});
```

### Unreal Engine

```bash
# UObject 反射: GNames/GObjects
# UE4Dumper 生成 SDK
# Frida hook: Module.findExportByName("libUE4.so", "GetObjectName")
```

### Cocos2d-x

```bash
# Lua 脚本提取: assets/ 下的 .luac 文件
java -jar unluac.jar script.luac > script.lua

# Frida hook Lua 引擎
Interceptor.attach(Module.findExportByName("libcocos2dcpp.so", "luaL_loadbuffer"), {
    onEnter(args) {
        console.log("[Lua] " + args[1].readUtf8String(args[2].toInt32()).substring(0, 500));
    }
});
```

## 七、Android 脱壳

### Frida dump DEX

```javascript
// frida_dump_dex.js — 在 DEX 加载时 dump
Java.perform(function() {
    var DexFile = Java.use("dalvik.system.DexFile");
    DexFile.$init.overload('java.lang.String').implementation = function(path) {
        console.log("[*] DexFile opened: " + path);
        var fis = Java.use("java.io.FileInputStream").$new(path);
        var bytes = Java.use("java.io.ByteArrayOutputStream").$new();
        var buf = Java.array('byte', new Array(4096).fill(0));
        var len;
        while ((len = fis.read(buf)) !== -1) bytes.write(buf, 0, len);
        fis.close();
        var outputPath = "/data/local/tmp/dump_" + Date.now() + ".dex";
        var fos = Java.use("java.io.FileOutputStream").$new(outputPath);
        fos.write(bytes.toByteArray());
        fos.close();
        console.log("[*] Dumped to: " + outputPath);
        return this.$init(path);
    };
});
```

### BlackDex / FART

```bash
# BlackDex — 免 Root 脱壳，利用虚拟化技术
# 安装后打开 → 选择目标应用 → 一键脱壳
# 输出: /sdcard/BlackDex/com.target.app/

# FART — ART 环境脱壳（需刷入修改 ROM 或使用 Frida 版脚本）
# 原理: 类初始化时 dump DEX，通杀大多数壳
```

## 八、网络抓包（免代理）

| 工具 | 原理 | Root | 特点 |
|------|------|------|------|
| **R0capture** | Frida 绕 SSL 抓明文 | 需要 | 免代理，输出 pcap |
| **PCAPdroid** | VPN 模式抓包 | 不需要 | Android App |
| **HttpCanary** | VPN 模式 HTTP(S) | 不需要 | 图形化 |
| **tcpdump** | 底层抓包 | 需要 | 命令行 |

```bash
# R0capture
frida -U -f com.target.app -l r0capture.js --no-pause -o capture.pcap

# 设备端 tcpdump
adb push tcpdump /data/local/tmp/ && adb shell chmod 755 /data/local/tmp/tcpdump
adb shell su -c "/data/local/tmp/tcpdump -i any -w /sdcard/cap.pcap"
adb pull /sdcard/cap.pcap
```

## 九、ADB 高级操作

```bash
# 信息收集
adb shell dumpsys package com.target.app | head -50
adb shell dumpsys activity com.target.app
adb shell cat /data/data/com.target.app/shared_prefs/*.xml
adb shell sqlite3 /data/data/com.target.app/databases/app.db "SELECT * FROM users"

# 启动组件
adb shell am start -n com.target.app/.MainActivity
adb shell am start -a android.intent.action.VIEW -d "https://example.com"
adb shell am broadcast -a com.target.app.CUSTOM_ACTION

# 备份提取
adb backup -f backup.ab com.target.app
# 解包: java -jar abe.jar unpack backup.ab backup.tar
```

## 十、drozer 安全测试

```bash
adb forward tcp:31415 tcp:31415
drozer console connect

# 信息收集
run app.package.info -a com.target.app
run app.package.attacksurface com.target.app

# Content Provider
run scanner.provider.finduris -a com.target.app
run app.provider.query content://com.target.app/users --vertical

# Activity / Service / Receiver
run app.activity.info -a com.target.app
run app.activity.start --component com.target.app com.target.app.DebugActivity
run app.service.info -a com.target.app
run app.broadcast.info -a com.target.app
```

## 十一、Root 方案对比

| 方案 | 原理 | Android | 特点 |
|------|------|---------|------|
| **Magisk** | Systemless boot | 6.0-15 | 主流，Zygisk + DenyList |
| **KernelSU** | 内核级 Root | 11+ | 更隐蔽 |
| **APatch** | 内核补丁 | 11+ | 新方案 |

**隐藏链路:** Magisk → Zygisk → DenyList + Shamiko → Play Integrity Fix

## 十二、SO 文件分析

```bash
readelf -s libtarget.so | grep -E "(encrypt|JNI|Register)"
readelf -s libtarget.so | grep Java_        # JNI 静态注册
strings libtarget.so | grep -iE "(key|secret|api|http)"
```

**IDA 分析 SO:** 搜索 `JNI_OnLoad` → 分析动态注册 → 定位加密函数 → F5 反编译

## 十三、反检测绕过

| 检测类型 | 方案 |
|---------|------|
| Root 检测 | Magisk DenyList / Shamiko / KernelSU / Frida 脚本 |
| SSL 锁定 | Frida 脚本 / JustTrustMe / ReFlutter (Flutter) |
| 签名校验 | CorePatch / 手动 patch smali |
| 模拟器检测 | 修改 `ro.product.model` 等 prop |
| Play Integrity | Play Integrity Fix 模块 |
| Frida 检测 | Gadget / 改名 frida-server / 反检测脚本 |
| 调试检测 | Frida hook `ptrace` / Xposed 绕过 |



## protocol-re

# 协议与接口逆向参考手册

## 一、Wireshark 过滤器速查

### 显示过滤器

```
# 基础过滤
ip.addr == 192.168.1.1          # IP 地址
tcp.port == 8080                # TCP 端口
udp.port == 5353                # UDP 端口
http.request.method == "POST"   # HTTP POST
dns.qry.name contains "example" # DNS 查询

# 协议过滤
websocket                       # WebSocket 流量
tls.handshake                   # TLS 握手
mqtt                            # MQTT 协议
modbus                          # Modbus 工业协议
protobuf                        # Protobuf

# 组合过滤
http && ip.dst == 10.0.0.1 && tcp.port == 443
tcp.flags.syn == 1 && tcp.flags.ack == 0  # SYN 包
frame.len > 1000                # 大于 1000 字节的包
```

### 捕获过滤器（BPF）

```
host 192.168.1.1                # 指定主机
port 80                         # 指定端口
src net 10.0.0.0/8              # 源网段
tcp port 443 and host 10.0.0.1  # 组合
not arp and not icmp            # 排除协议
```

### 实用操作

```
# 跟踪 TCP/HTTP 流：右键 → Follow → TCP Stream
# 导出 HTTP 对象：File → Export Objects → HTTP
# 会话统计：Statistics → Conversations
# 协议分层：Statistics → Protocol Hierarchy
```

## 二、mitmproxy 脚本编程

```python
# addon_example.py
from mitmproxy import http, ctx

class LogAddon:
    def request(self, flow: http.HTTPFlow):
        ctx.log.info(f"[REQ] {flow.request.method} {flow.request.url}")
        # 修改请求头
        flow.request.headers["X-Custom"] = "injected"

    def response(self, flow: http.HTTPFlow):
        ctx.log.info(f"[RSP] {flow.response.status_code} {flow.request.url}")
        # 修改响应体
        if "application/json" in flow.response.headers.get("content-type", ""):
            ctx.log.info(f"    Body: {flow.response.text[:200]}")

    def websocket_message(self, flow: http.HTTPFlow):
        msg = flow.websocket.messages[-1]
        direction = "->" if msg.from_client else "<-"
        ctx.log.info(f"[WS] {direction} {msg.content[:100]}")

addons = [LogAddon()]
# 运行: mitmproxy -s addon_example.py -p 8080
```

## 三、TCP/UDP 协议分析

### tcpdump 常用命令

```bash
tcpdump -i eth0 -nn port 8080                    # 抓指定端口
tcpdump -i eth0 -nn -w capture.pcap tcp port 443  # 保存到文件
tcpdump -r capture.pcap -nn                        # 读取文件
tcpdump -i eth0 -nn 'tcp[((tcp[12:1] & 0xf0) >> 2):4] = 0x47455420'  # 匹配 GET 请求
```

### 协议结构识别模式

```
常见协议层次:
┌──────────┬──────────┬──────────────────────┐
│  Header  │  Length  │     Payload          │
│ (固定)    │ (变长)    │  (Length 指定)        │
└──────────┴──────────┴──────────────────────┘

长度字段模式:
1. 固定长度: 每个包都是 N 字节
2. TLV (Type-Length-Value): [1B type][2B length][NB value]
3. 分隔符: 以 \r\n 或 \0 分隔
4. 长度前缀: [4B 长度][数据]
```

### Python struct 解析

```python
import struct

# 大端序解析
header = data[:4]
msg_type, msg_len = struct.unpack('>HH', header)
payload = data[4:4+msg_len]

# 小端序
val = struct.unpack('<I', data[:4])[0]

# 常见格式: >I (大端32位), <H (小端16位), >Q (大端64位)
# 网络字节序通常为大端（Big Endian）
```

### 字节序检测技巧

```python
# 方法：发送已知值，观察字节排列
# 值 0x12345678
# 大端: 12 34 56 78
# 小端: 78 56 34 12
# 通常：网络协议用大端，x86 本地程序用小端
```

## 四、Scapy 协议重放

```python
from scapy.all import *

# 基础包构造
pkt = IP(dst="10.0.0.1") / TCP(dport=8080, flags="S")  # SYN
resp = sr1(pkt)  # 发送并等待一个响应

# 自定义协议层
class MyProto(Packet):
    name = "MyProto"
    fields_desc = [
        ShortField("msg_type", 0),
        ShortField("msg_len", 0),
        StrLenField("payload", "", length_from=lambda p: p.msg_len),
    ]

pkt = IP(dst="10.0.0.1") / TCP(dport=9000) / MyProto(msg_type=1, payload=b"hello")
send(pkt)

# 从 pcap 读取并重放
pkts = rdpackets("capture.pcap")
for pkt in pkts:
    if pkt.haslayer(TCP) and pkt[TCP].dport == 8080:
        send(pkt[IP])  # 重放

# Fuzzing
pkt = IP(dst="10.0.0.1") / TCP(dport=8080) / MyProto(payload=Fuzz())
send(pkt, count=100)
```

## 五、Protobuf 逆向

### 识别

```
特征: 字节流以 0x0a (field 1, wire type 2) 开头
varint 编码: 最高位为 1 表示后续字节属于同一值
field tag = (field_number << 3) | wire_type
wire_type: 0=varint, 1=64bit, 2=length-delimited, 5=32bit
```

### 解码

```bash
# protoc 原始解码（无需 .proto 文件）
echo "0a0368656c6c6f" | xxd -r -p | protoc --decode_raw

# blackboxprotobuf（Python，无需 .proto）
pip install blackboxprotobuf
python3 -c "
import blackboxprotobuf
data = bytes.fromhex('0a0368656c6c6f')
message, typedef = blackboxprotobuf.decode_message(data)
print(message)
print(typedef)
"

# protobuf-inspector
pip install protobuf-inspector
cat data.bin | protobuf_inspector
```

### Proto 文件还原

```python
# 用 blackboxprotobuf 生成 typedef 后手动还原为 .proto
import blackboxprotobuf
data = open('sample.bin', 'rb').read()
message, typedef = blackboxprotobuf.decode_message(data)
# typedef 是字段定义字典，转换为 .proto 格式
```

### gRPC 反射

```bash
# 使用 grpcurl 调用反射 API
grpcurl -plaintext localhost:50051 list          # 列出服务
grpcurl -plaintext localhost:50051 describe pkg.ServiceName  # 描述服务
grpcurl -plaintext -d '{"key":"value"}' localhost:50051 pkg.ServiceName/Method
```

## 六、序列化格式识别

| 格式 | 魔数/特征 | 识别方法 |
|------|----------|---------|
| Protobuf | `0x0a` 开头，varint 编码 | protoc --decode_raw |
| MessagePack | `0xc0-0xdf` 前缀 | `msgpack -b data.bin` |
| Thrift | `0x80` 或 `0x00` 开头 | TBinaryProtocol: 4B version + method |
| Avro | `Obj\x01` 魔数 | avro-tools |
| CBOR | major type 前 3 bit | cbor2 Python 库 |
| JSON | `{` 或 `[` 开头 | 直接可读 |

### MessagePack 解码

```python
import msgpack
with open('data.bin', 'rb') as f:
    obj = msgpack.unpack(f)
    print(obj)
```

### 自定义二进制格式

```python
import struct

def parse_custom(data):
    offset = 0
    results = []
    while offset < len(data):
        # 假设: [2B type][2B length][NB payload]
        if len(data) - offset < 4:
            break
        msg_type, msg_len = struct.unpack('>HH', data[offset:offset+4])
        offset += 4
        payload = data[offset:offset+msg_len]
        offset += msg_len
        results.append({'type': msg_type, 'payload': payload})
    return results
```

## 七、RPC 协议逆向

### gRPC

```bash
# gRPC over HTTP/2
# 识别: HTTP/2 帧，Content-Type: application/grpc
# 帧格式: [1B compressed][4B length][NB message]

# 反射
grpcurl -plaintext localhost:50051 list
grpcurl -plaintext localhost:50051 describe package.Service

# 无需反射时：抓包分析 protobuf 编码的请求/响应
```

### JSON-RPC 2.0

```json
// 请求
{"jsonrpc":"2.0","method":"getUser","params":{"id":1},"id":1}
// 响应
{"jsonrpc":"2.0","result":{"name":"test"},"id":1}
// 特征: 固定 jsonrpc 字段，method/params/id 结构
```

### IPC 机制

```bash
# Named Pipes (Windows)
# 特征: \\.\pipe\pipename
# 工具: Pipe Monitor, Process Monitor

# Unix Domain Sockets (Linux)
# 特征: /tmp/.X11-unix/X0 等 socket 文件
strace -e trace=connect -f target_program

# D-Bus (Linux)
dbus-monitor --session   # 监控会话总线
dbus-monitor --system    # 监控系统总线
busctl list              # 列出总线连接
```

## 八、蓝牙与 IoT

### BLE 分析

```bash
# nRF Connect (手机 App) - 扫描 BLE 设备
# Wireshark - 导入 BLE 抓包
# 关键: GATT Service UUID → Characteristic UUID → Read/Write/Notify

# BLE 特征码
# Service: 0x1800 (Generic Access), 0x1801 (Generic Attribute)
# 常见: 0x180A (Device Information), 0x180F (Battery)
```

### MQTT

```bash
# 订阅所有主题
mosquitto_sub -h broker.example.com -t '#' -v

# 发布消息
mosquitto_h -h broker.example.com -t 'test/topic' -m 'hello'

# 抓包分析: Wireshark MQTT dissector
# 关键: CONNECT/SUBSCRIBE/PUBLISH 包, topic, payload
```

### Modbus

```bash
# 功能码: 01=读线圈, 02=读离散输入, 03=读保持寄存器, 04=读输入寄存器
# 05=写单个线圈, 06=写单个寄存器

# Wireshark 过滤
modbus && ip.addr == 192.168.1.100

# Python Modbus 客户端
from pymodbus.client import ModbusTcpClient
client = ModbusTcpClient('192.168.1.100', port=502)
result = client.read_holding_registers(0, 10, slave=1)
print(result.registers)
```

## 九、协议文档化

### 字段表模板

```markdown
## 消息格式: LoginRequest (type=0x01)

| 偏移 | 长度 | 类型 | 字段名 | 说明 |
|------|------|------|--------|------|
| 0x00 | 2 | uint16 BE | msg_type | 消息类型 = 0x01 |
| 0x02 | 2 | uint16 BE | msg_len | 后续数据长度 |
| 0x04 | 4 | uint32 BE | user_id | 用户 ID |
| 0x08 | N | string | username | 用户名（UTF-8） |
| 0x08+N | 16 | bytes | token | 认证令牌 |
```

### Wireshark Lua Dissector 模板

```lua
-- myproto.lua
local myproto = Proto("myproto", "My Custom Protocol")

myproto.fields.msg_type = ProtoField.uint16("myproto.type", "Message Type", base.HEX)
myproto.fields.msg_len  = ProtoField.uint16("myproto.len", "Length", base.DEC)
myproto.fields.payload  = ProtoField.bytes("myproto.payload", "Payload")

function myproto.dissector(buf, pinfo, tree)
    pinfo.cols.protocol = "MYPROTO"
    local subtree = tree:add(myproto, buf())
    subtree:add(myproto.fields.msg_type, buf(0,2))
    subtree:add(myproto.fields.msg_len, buf(2,2))
    local len = buf(2,2):uint()
    subtree:add(myproto.fields.payload, buf(4, len))
end

-- 注册到 TCP 端口
local tcp_table = DissectorTable.get("tcp.port")
tcp_table:add(9000, myproto)
-- 加载: wireshark -X lua_script:myproto.lua
```



## web-re

# Web 逆向参考手册

> 本文档包含 Web 逆向的详细加密分析代码和安全测试脚本，作为主文件的补充参考。

## 一、加密库指纹识别

先确定用了哪个加密库，再针对性分析。

```bash
# 在 JS bundle 中搜索加密库特征
curl -s https://example.com/static/js/app.js | grep -oiE \
  '(CryptoJS|JSEncrypt|jsencrypt|forge|crypto-js|aes|des|tripledes|rsa|sm2|sm4|gm|biginteger|bn\.js|elliptic|tweetnacl|sjcl)' \
  | sort | uniq -c | sort -rn
```

| 特征关键词 | 加密库 | 典型用途 |
|-----------|--------|---------|
| `JSEncrypt`, `setPublicKey`, `encrypt()` | jsencrypt | RSA 前端加密密码 |
| `CryptoJS.AES`, `CryptoJS.DES`, `CryptoJS.MD5` | crypto-js | 对称加密/哈希 |
| `forge.cipher`, `forge.random`, `forge.pki` | node-forge | RSA/AES/证书 |
| `sm2`, `sm3`, `sm4`, `gmCrypt` | sm-crypto/gm-crypto | 国密算法 |
| `nacl`, `tweetnacl`, `box`, `secretbox` | TweetNaCl | Ed25519/X25519 加密 |
| `sjcl.encrypt`, `sjcl.decrypt` | Stanford JS Crypto | AES-GCM |
| `BigInteger`, `bignum` | jsbn | RSA 大数运算 |
| `aes-ecb`, `aes-cbc`, `aes-gcm`, `aes-ctr` | Web Crypto API / 手动实现 | 浏览器原生加密 |
| `SubtleCrypto`, `crypto.subtle` | Web Crypto API | 现代浏览器原生 |
| `wasm`, `Module._malloc`, `ccall` | C/C++ 编译的 WASM 加密 | 高强度混淆 |

## 二、常见加密算法逆向

### RSA 加密（密码传输最常见）

```javascript
// 特征：公钥加密，私钥解密。前端通常只用公钥加密密码。
// 搜索关键词：setPublicKey, JSEncrypt, RSA, publicKey, encrypt

// 方法 1：Hook JSEncrypt 实例
const origEncrypt = JSEncrypt.prototype.encrypt;
JSEncrypt.prototype.encrypt = function(str) {
  console.log('[RSA] 公钥:', this.getPublicKey());
  console.log('[RSA] 明文:', str);
  const result = origEncrypt.call(this, str);
  console.log('[RSA] 密文:', result);
  return result;
};

// 方法 2：直接拦截表单提交
document.querySelector('form').addEventListener('submit', function(e) {
  const passwordField = this.querySelector('input[type="password"]');
  console.log('密码字段名:', passwordField.name);
  console.log('密码字段值:', passwordField.value);  // 加密前的明文
});
```

**Python 复现：**
```python
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64

def rsa_encrypt(plaintext: str, public_key_pem: str) -> str:
    """复现前端 JSEncrypt 的 RSA 加密"""
    key = RSA.import_key(public_key_pem)
    cipher = PKCS1_v1_5.new(key)
    encrypted = cipher.encrypt(plaintext.encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')

# 公钥通常从页面 JS 或接口获取
pub_key = """-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC...
-----END PUBLIC KEY-----"""
encrypted_pwd = rsa_encrypt("mypassword123", pub_key)
```

### AES 加密（参数加密/响应解密）

```javascript
// Hook CryptoJS.AES.encrypt
const origAESEncrypt = CryptoJS.AES.encrypt;
CryptoJS.AES.encrypt = function(message, key, cfg) {
  console.log('[AES] 明文:', typeof message === 'string' ? message : message.toString());
  console.log('[AES] 密钥:', typeof key === 'string' ? key : key.toString());
  console.log('[AES] IV:', cfg?.iv?.toString());
  console.log('[AES] 模式:', cfg?.mode?.toString());
  console.log('[AES] 填充:', cfg?.padding?.toString());
  const result = origAESEncrypt.call(this, message, key, cfg);
  console.log('[AES] 密文:', result.toString());
  return result;
};

// Hook CryptoJS.AES.decrypt（用于响应解密）
const origAESDecrypt = CryptoJS.AES.decrypt;
CryptoJS.AES.decrypt = function(ciphertext, key, cfg) {
  console.log('[AES-Decrypt] 密文:', typeof ciphertext === 'string' ? ciphertext : ciphertext.toString());
  console.log('[AES-Decrypt] 密钥:', typeof key === 'string' ? key : key.toString());
  const result = origAESDecrypt.call(this, ciphertext, key, cfg);
  console.log('[AES-Decrypt] 明文:', result.toString(CryptoJS.enc.Utf8));
  return result;
};
```

**Python 复现：**
```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

def aes_cbc_encrypt(plaintext: str, key: str, iv: str) -> str:
    cipher = AES.new(key.encode('utf-8'), AES.MODE_CBC, iv.encode('utf-8'))
    padded = pad(plaintext.encode('utf-8'), AES.block_size)
    return base64.b64encode(cipher.encrypt(padded)).decode('utf-8')

def aes_cbc_decrypt(ciphertext_b64: str, key: str, iv: str) -> str:
    cipher = AES.new(key.encode('utf-8'), AES.MODE_CBC, iv.encode('utf-8'))
    decrypted = cipher.decrypt(base64.b64decode(ciphertext_b64))
    return unpad(decrypted, AES.block_size).decode('utf-8')

def aes_ecb_encrypt(plaintext: str, key: str) -> str:
    cipher = AES.new(key.encode('utf-8'), AES.MODE_ECB)
    padded = pad(plaintext.encode('utf-8'), AES.block_size)
    return base64.b64encode(cipher.encrypt(padded)).decode('utf-8')
```

### SM2/SM4 国密算法

```javascript
// Hook SM2 加密
const origSM2 = sm2.doEncrypt;
sm2.doEncrypt = function(msg, publicKey, cipherMode) {
  console.log('[SM2] 明文:', msg);
  console.log('[SM2] 公钥:', publicKey);
  console.log('[SM2] 模式:', cipherMode);
  const result = origSM2.call(this, msg, publicKey, cipherMode);
  console.log('[SM2] 密文:', result);
  return result;
};

// Hook SM4 加密
const origSM4 = sm4.encrypt;
sm4.encrypt = function(msg, key) {
  console.log('[SM4] 明文:', msg);
  console.log('[SM4] 密钥:', key);
  const result = origSM4.call(this, msg, key);
  console.log('[SM4] 密文:', result);
  return result;
};
```

**Python 复现：**
```python
# pip install gmssl
from gmssl import sm2, sm4
import base64

def sm2_encrypt(plaintext: str, public_key: str) -> str:
    crypt = sm2.CryptSM2(public_key=public_key, private_key='')
    encrypted = crypt.encrypt(plaintext.encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')

def sm4_ecb_encrypt(plaintext: str, key: str) -> str:
    crypt = sm4.CryptSM4()
    crypt.set_key(key.encode('utf-8'), sm4.SM4_ENCRYPT)
    encrypted = crypt.crypt_ecb(plaintext.encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')

def sm4_cbc_encrypt(plaintext: str, key: str, iv: str) -> str:
    crypt = sm4.CryptSM4()
    crypt.set_key(key.encode('utf-8'), sm4.SM4_ENCRYPT)
    encrypted = crypt.crypt_cbc(iv.encode('utf-8'), plaintext.encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')
```

### DES/3DES 加密

```python
from Crypto.Cipher import DES, DES3
from Crypto.Util.Padding import pad
import base64

def des_ecb_encrypt(plaintext: str, key: str) -> str:
    cipher = DES.new(key.encode('utf-8'), DES.MODE_ECB)
    padded = pad(plaintext.encode('utf-8'), DES.block_size)
    return base64.b64encode(cipher.encrypt(padded)).decode('utf-8')

def triple_des_cbc_encrypt(plaintext: str, key: str, iv: str) -> str:
    cipher = DES3.new(key.encode('utf-8'), DES3.MODE_CBC, iv.encode('utf-8'))
    padded = pad(plaintext.encode('utf-8'), DES3.block_size)
    return base64.b64encode(cipher.encrypt(padded)).decode('utf-8')
```

## 三、签名机制逆向

### Hook 签名函数

```javascript
// 通用 Hook：拦截所有 MD5/SHA 调用
const origMD5 = CryptoJS.MD5;
CryptoJS.MD5 = function(msg) {
  const result = origMD5.call(this, msg);
  console.log('[MD5] 输入:', msg.toString());
  console.log('[MD5] 输出:', result.toString());
  return result;
};

const origSHA256 = CryptoJS.SHA256;
CryptoJS.SHA256 = function(msg) {
  const result = origSHA256.call(this, msg);
  console.log('[SHA256] 输入:', msg.toString());
  console.log('[SHA256] 输出:', result.toString());
  return result;
};

const origHmacSHA256 = CryptoJS.HmacSHA256;
CryptoJS.HmacSHA256 = function(msg, key) {
  const result = origHmacSHA256.call(this, msg, key);
  console.log('[HMAC-SHA256] 消息:', msg.toString());
  console.log('[HMAC-SHA256] 密钥:', key.toString());
  console.log('[HMAC-SHA256] 结果:', result.toString());
  return result;
};
```

**Python 复现：**
```python
import hashlib, hmac, time

def md5_sign(params: dict, secret: str) -> str:
    sorted_str = '&'.join(f'{k}={v}' for k, v in sorted(params.items()))
    return hashlib.md5(f'{sorted_str}&secret={secret}'.encode()).hexdigest()

def hmac_sha256_sign(message: str, secret: str) -> str:
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()

def timestamp_nonce_sign(params: dict, app_secret: str) -> str:
    ts = str(int(time.time() * 1000))
    nonce = 'random_string_here'
    sorted_params = '&'.join(f'{k}={v}' for k, v in sorted(params.items()))
    return hashlib.sha256(f'{ts}{nonce}{sorted_params}{app_secret}'.encode()).hexdigest()
```

## 四、响应数据解密

```javascript
// 拦截 XMLHttpRequest 响应
const origOpen = XMLHttpRequest.prototype.open;
const origSend = XMLHttpRequest.prototype.send;
XMLHttpRequest.prototype.open = function(method, url, ...args) {
  this._url = url;
  return origOpen.call(this, method, url, ...args);
};
XMLHttpRequest.prototype.send = function(body) {
  this.addEventListener('load', function() {
    if (this.responseText && this.responseText.length > 100) {
      console.log('[Response]', this._url, this.responseText.substring(0, 200));
    }
  });
  return origSend.call(this, body);
};

// 拦截 fetch 响应
const origFetch = window.fetch;
window.fetch = function(...args) {
  return origFetch.apply(this, args).then(response => {
    response.clone().text().then(body => {
      console.log('[Fetch]', args[0], body.substring(0, 200));
    });
    return response;
  });
};
```

## 五、WASM/字节码加密

```javascript
// Hook WASM 导出函数
const origInstantiate = WebAssembly.instantiate;
WebAssembly.instantiate = function(buffer, imports) {
  console.log('[WASM] 加载模块，大小:', buffer.byteLength);
  return origInstantiate.call(this, buffer, imports).then(result => {
    const exports = result.instance.exports;
    console.log('[WASM] 导出函数:', Object.keys(exports));
    for (const [name, fn] of Object.entries(exports)) {
      if (typeof fn === 'function') {
        const origFn = fn;
        exports[name] = function(...args) {
          console.log(`[WASM.${name}] 入参:`, args);
          const result = origFn.apply(this, args);
          console.log(`[WASM.${name}] 返回:`, result);
          return result;
        };
      }
    }
    return result;
  });
};
// 下载 .wasm 文件后用 wasm-decompile / Ghidra 静态分析
```

## 六、JS 混淆还原

```bash
# synchrony - javascript-obfuscator 专用
npm install -g synchrony
synchrony deobfuscate input.js -o output.js

# webcrack - webpack + obfuscator 还原
npm install -g webcrack
webcrack input.js -o output_dir

# de4js - 在线反混淆器: https://lelinhtinh.github.io/de4js/
# JStillery - 常量折叠 + 死代码消除
```

**动态调试技巧：**
1. Sources 面板 → 搜索 `encrypt` / `sign` / `hash`
2. 在匹配函数第一行打断点
3. 触发登录/请求 → 断点命中 → 查看调用栈
4. 沿调用栈向上找到密钥、IV 等参数来源

## 七、密钥提取技巧

```javascript
// 1. 硬编码在 JS 中（最常见）
// 搜索 Base64 字符串
curl -s https://example.com/static/js/app.js | \
  grep -oP '["'"'"'][A-Za-z0-9+/=]{16,}["'"'"']' | sort -u

// 2. 从页面 HTML 中提取
document.querySelectorAll('[data-key], [data-token], [data-secret], [name="csrf"]')

// 3. 从接口响应获取（首次加载时后端下发密钥/公钥）

// 4. 从 Cookie 中获取
document.cookie.split(';').forEach(c => console.log(c.trim()))
```

## 八、授权安全测试

### 认证安全测试

```bash
# 暴力破解防护检测
for i in $(seq 1 20); do
  STATUS=$(curl -s -o /dev/null -w '%{http_code}' -X POST https://target.com/api/login \
    -H 'Content-Type: application/json' \
    -d '{"username":"testuser","password":"wrong'$i'"}')
  echo "尝试 $i: HTTP $STATUS"
done

# 用户名枚举检测
curl -s -X POST https://target.com/api/login \
  -d '{"username":"admin","password":"wrong"}' | jq '.message'
curl -s -X POST https://target.com/api/login \
  -d '{"username":"nonexistent","password":"wrong"}' | jq '.message'
# 如果 message 不同 → 存在用户名枚举漏洞
```

### Session 安全测试

```bash
# Session 固定攻击测试
BEFORE=$(curl -sI https://target.com/login | grep -i 'set-cookie' | grep -oP 'session=\K[^;]+')
curl -s -c cookies.txt -X POST https://target.com/login \
  -d "username=test&password=test" > /dev/null
AFTER=$(curl -sI -b cookies.txt https://target.com/dashboard | grep -i 'set-cookie' | grep -oP 'session=\K[^;]+')
echo "登录前: $BEFORE  登录后: $AFTER"
# 如果相同 → Session 固定漏洞

# Cookie 安全属性检查
curl -sI https://target.com/login | grep -i 'set-cookie'
# 检查：HttpOnly, Secure, SameSite
```

### 授权绕过测试

```bash
# 水平越权
curl -s https://target.com/api/users/123 -H 'Authorization: Bearer <user_A_token>' | jq '.data'
# 换成其他用户 ID → 能返回数据 → 水平越权

# 垂直越权
curl -s https://target.com/api/admin/users -H 'Authorization: Bearer <normal_user_token>' | jq '.data'

# JWT alg=none 攻击
python3 -c "
import base64, json
header = base64.urlsafe_b64encode(json.dumps({'alg':'none','typ':'JWT'}).encode()).rstrip(b'=').decode()
payload = base64.urlsafe_b64encode(json.dumps({'sub':'admin','role':'admin'}).encode()).rstrip(b'=').decode()
print(f'{header}.{payload}.')
"
```

### 密码存储审计

```bash
# 密码重置流程检查
curl -s -X POST https://target.com/api/forgot-password \
  -d '{"email":"test@example.com"}' | jq '.message'
curl -s -X POST https://target.com/api/forgot-password \
  -d '{"email":"nonexistent@example.com"}' | jq '.message'
# 响应不同 → 邮箱枚举漏洞
```

### 安全测试报告模板

```markdown
## 安全测试报告

### 测试信息
- 目标：example.com
- 授权方：[公司名]
- 测试时间：YYYY-MM-DD ~ YYYY-MM-DD
- 测试范围：登录认证、用户管理、数据接口

### 发现的漏洞

#### [高危] 用户名枚举
- **端点：** POST /api/login
- **描述：** 不同用户名返回不同错误信息
- **修复建议：** 统一返回"用户名或密码错误"

#### [中危] Session 固定
- **描述：** 登录前后 Session ID 未变化
- **修复建议：** 登录成功后重新生成 Session ID
```

### 安全测试工具

| 工具 | 用途 | 适用场景 |
|------|------|---------|
| **Burp Suite** | 代理抓包 + 漏洞扫描 | 全流程渗透测试 |
| **sqlmap** | SQL 注入检测 | 参数化测试 |
| **nuclei** | 模板化漏洞扫描 | 批量已知漏洞检测 |
| **nikto** | Web 服务器扫描 | 配置错误检测 |
| **OWASP ZAP** | 开源代理 + 扫描器 | 替代 Burp 的免费方案 |
| **hydra** | 暴力破解 | 登录接口强度测试 |
| **jwt_tool** | JWT 安全测试 | JWT 伪造/混淆攻击 |

## 九、加密分析工具

| 工具 | 用途 | 命令/入口 |
|------|------|----------|
| **synchrony** | javascript-obfuscator 反混淆 | `synchrony deobfuscate input.js -o out.js` |
| **webcrack** | webpack + obfuscator 还原 | `webcrack input.js -o dir` |
| **de4js** | 在线 JS 反混淆器 | 网页工具 |
| **CyberChef** | 编码/解码/加解密瑞士军刀 | 网页工具 / 本地 |
| **jwt.io** | JWT 在线解码调试 | 网页工具 |
| **hashcat** | 哈希破解 | `hashcat -m 0 hash.txt wordlist` |
| **openssl** | 证书/密钥/加密命令行 | `openssl enc -aes-256-cbc -in plain -out enc` |
| **wasm-decompile** | WASM 反编译 | `wasm-decompile module.wasm` |


