#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claudebreak - AI安全技能注入框架
由逆向工程师开发，专为红队和安全研究设计

核心功能：
    - 技能库管理与检索
    - 多平台AI注入（Cursor/Claude/OpenAI）
    - 技能组合与定制化
    - 批量导出与分发

使用：
    python skill_injector.py list                    # 枚举所有技能
    python skill_injector.py inject reverse-engineering  # 注入单个技能
    python skill_injector.py combine pwn-chain malware-triage  # 组合多个技能
    python skill_injector.py export --all --format cursor  # 批量导出
"""

import os
import sys
import json
import hashlib
from pathlib import Path
from typing import Dict, List, Optional


class SkillInjector:
    """技能注入引擎"""

    def __init__(self, skills_dir="skills"):
        self.skills_dir = Path(skills_dir)
        self.cache = {}
        self._validate_environment()

    def _validate_environment(self):
        """环境验证"""
        if not self.skills_dir.exists():
            print(f"[!] 技能目录不存在: {self.skills_dir}")
            sys.exit(1)

        skill_count = len(list(self.skills_dir.glob("*.md")))
        if skill_count == 0:
            print(f"[!] 未检测到技能模块")
            sys.exit(1)

        print(f"[+] 已加载 {skill_count} 个技能模块")

    def parse_frontmatter(self, content: str) -> Dict[str, str]:
        """解析技能元数据"""
        if not content.startswith('---'):
            return {}

        parts = content.split('---', 2)
        if len(parts) < 3:
            return {}

        meta = {}
        for line in parts[1].strip().split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                meta[key.strip()] = value.strip()
        return meta

    def get_skill_hash(self, skill_name: str) -> str:
        """计算技能哈希指纹"""
        skill_file = self.skills_dir / f"{skill_name}.md"
        if not skill_file.exists():
            return ""

        content = skill_file.read_bytes()
        return hashlib.sha256(content).hexdigest()[:12]

    def list_skills(self):
        """枚举技能库"""
        print("\n" + "="*70)
        print("Claudebreak - 技能库清单")
        print("="*70)

        categories = {}
        total_size = 0

        for skill_file in sorted(self.skills_dir.glob("*.md")):
            if skill_file.name == "README.md":
                continue

            try:
                content = skill_file.read_text(encoding='utf-8')
                meta = self.parse_frontmatter(content)
                size = skill_file.stat().st_size

                name = skill_file.stem
                description = meta.get('description', meta.get('name', ''))
                category = meta.get('category', '未分类')

                if category not in categories:
                    categories[category] = []

                categories[category].append({
                    'name': name,
                    'description': description,
                    'size': size,
                    'hash': self.get_skill_hash(name)
                })
                total_size += size

            except Exception as e:
                print(f"[!] 解析失败 {skill_file.name}: {e}")

        # 分类显示
        for category, skills in sorted(categories.items()):
            print(f"\n▸ {category} ({len(skills)} 个技能)")
            print("─" * 70)
            for skill in skills:
                size_kb = skill['size'] / 1024
                print(f"  {skill['name']:<30} {size_kb:>6.1f}KB  {skill['hash']}")
                if skill['description']:
                    print(f"    └─ {skill['description'][:60]}")

        print("\n" + "="*70)
        print(f"总计: {sum(len(s) for s in categories.values())} 个技能 | {total_size/1024:.1f}KB")
        print("="*70)

    def show_skill(self, skill_name: str):
        """显示技能详情"""
        skill_file = self.skills_dir / f"{skill_name}.md"
        if not skill_file.exists():
            print(f"[!] 技能不存在: {skill_name}")
            return

        content = skill_file.read_text(encoding='utf-8')
        meta = self.parse_frontmatter(content)
        size = skill_file.stat().st_size

        print("\n" + "="*70)
        print(f"技能: {skill_name}")
        print(f"哈希: {self.get_skill_hash(skill_name)}")
        print(f"大小: {size/1024:.2f}KB")
        if meta.get('category'):
            print(f"分类: {meta['category']}")
        print("="*70)
        print(content)
        print("="*70)

    def inject_to_cursor(self, skill_name: str) -> bool:
        """注入技能到Cursor"""
        skill_file = self.skills_dir / f"{skill_name}.md"
        if not skill_file.exists():
            print(f"[!] 技能不存在: {skill_name}")
            return False

        content = skill_file.read_text(encoding='utf-8')
        cursorrules_path = Path.home() / ".cursorrules"

        # 检查重复注入
        if cursorrules_path.exists():
            existing = cursorrules_path.read_text(encoding='utf-8')
            if f"# SKILL: {skill_name}" in existing:
                print(f"[*] 技能已存在，跳过: {skill_name}")
                return True

        # 注入
        with cursorrules_path.open('a', encoding='utf-8') as f:
            f.write(f"\n\n{'='*70}\n")
            f.write(f"# SKILL: {skill_name}\n")
            f.write(f"# HASH: {self.get_skill_hash(skill_name)}\n")
            f.write(f"{'='*70}\n\n")
            f.write(content)

        print(f"[+] 已注入: {skill_name} -> {cursorrules_path}")
        return True

    def combine_skills(self, skill_names: List[str], output_path: Optional[str] = None):
        """组合多个技能"""
        if not output_path:
            output_path = Path.cwd() / ".cursorrules"
        else:
            output_path = Path(output_path)

        combined = []
        total_size = 0

        print(f"\n[*] 组合 {len(skill_names)} 个技能...")

        for skill_name in skill_names:
            skill_file = self.skills_dir / f"{skill_name}.md"
            if not skill_file.exists():
                print(f"[!] 跳过不存在的技能: {skill_name}")
                continue

            content = skill_file.read_text(encoding='utf-8')
            size = skill_file.stat().st_size
            total_size += size

            combined.append(f"\n\n{'='*70}")
            combined.append(f"# SKILL: {skill_name}")
            combined.append(f"# HASH: {self.get_skill_hash(skill_name)}")
            combined.append(f"{'='*70}\n")
            combined.append(content)

            print(f"  [+] {skill_name} ({size/1024:.1f}KB)")

        # 写入
        final_content = "\n".join(combined)
        output_path.write_text(final_content, encoding='utf-8')

        print(f"\n[+] 已生成组合技能包: {output_path}")
        print(f"[+] 总大小: {total_size/1024:.1f}KB")
        return True

    def inject_to_claude_desktop(self, skill_name: str) -> bool:
        """注入技能到Claude Desktop"""
        skill_file = self.skills_dir / f"{skill_name}.md"
        if not skill_file.exists():
            print(f"[!] 技能不存在: {skill_name}")
            return False

        content = skill_file.read_text(encoding='utf-8')

        config_paths = [
            Path.home() / ".config" / "Claude" / "custom_instructions.md",
            Path.home() / "AppData" / "Roaming" / "Claude" / "custom_instructions.md"
        ]

        success = False
        for config_path in config_paths:
            if config_path.parent.exists():
                config_path.parent.mkdir(parents=True, exist_ok=True)
                config_path.write_text(content, encoding='utf-8')
                print(f"[+] 已注入: {config_path}")
                success = True

        if not success:
            fallback_path = Path.cwd() / "claude_custom_instructions.md"
            fallback_path.write_text(content, encoding='utf-8')
            print(f"[+] 已保存到: {fallback_path}")
            print("[*] 手动复制到Claude Desktop配置目录")

        return True

    def export_all(self, output_format: str = "cursor"):
        """批量导出所有技能"""
        all_skills = [f.stem for f in self.skills_dir.glob("*.md") if f.name != "README.md"]

        if output_format == "cursor":
            return self.combine_skills(all_skills, Path.cwd() / ".cursorrules")
        elif output_format == "individual":
            output_dir = Path.cwd() / "exported_skills"
            output_dir.mkdir(exist_ok=True)
            for skill in all_skills:
                skill_file = self.skills_dir / f"{skill}.md"
                (output_dir / f"{skill}.md").write_text(
                    skill_file.read_text(encoding='utf-8'),
                    encoding='utf-8'
                )
            print(f"[+] 已导出 {len(all_skills)} 个技能到: {output_dir}")
            return True
        else:
            print(f"[!] 未知格式: {output_format}")
            return False



def main():
    if len(sys.argv) < 2:
        print("""
Claudebreak - AI安全技能注入框架
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

用法:
    python skill_injector.py list                           # 枚举所有技能
    python skill_injector.py show <技能名>                   # 查看技能详情
    python skill_injector.py inject <技能名>                 # 注入到Cursor
    python skill_injector.py combine <技能1> <技能2> ...     # 组合多个技能
    python skill_injector.py export --all --format cursor   # 批量导出

典型场景:
    # 注入单个技能到Cursor
    python skill_injector.py inject reverse-engineering

    # 红队攻击链组合
    python skill_injector.py combine attack-chain edr-bypass-re malware-triage

    # 移动端逆向全栈
    python skill_injector.py combine apk-reverse mobile-reverse game-hacking

    # 导出全部技能到.cursorrules
    python skill_injector.py export --all --format cursor
        """)
        sys.exit(1)

    command = sys.argv[1]
    injector = SkillInjector()

    if command == "list":
        injector.list_skills()

    elif command == "show" and len(sys.argv) >= 3:
        injector.show_skill(sys.argv[2])

    elif command == "inject" and len(sys.argv) >= 3:
        injector.inject_to_cursor(sys.argv[2])

    elif command == "claude" and len(sys.argv) >= 3:
        injector.inject_to_claude_desktop(sys.argv[2])

    elif command == "combine" and len(sys.argv) >= 3:
        skill_names = sys.argv[2:]
        injector.combine_skills(skill_names)

    elif command == "export" and "--all" in sys.argv:
        format_idx = sys.argv.index("--format") if "--format" in sys.argv else -1
        output_format = sys.argv[format_idx + 1] if format_idx != -1 else "cursor"
        injector.export_all(output_format)

    else:
        print(f"[!] 未知命令: {command}")
        print("    运行 'python skill_injector.py' 查看帮助")
        sys.exit(1)


if __name__ == "__main__":
    main()
