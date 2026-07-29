#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
技能库搜索工具
快速查找和预览技能内容
"""

import os
import sys
from pathlib import Path


class SkillSearch:
    """技能搜索引擎"""

    def __init__(self, skills_dir="skills"):
        self.skills_dir = Path(skills_dir)

    def search_keyword(self, keyword):
        """按关键词搜索技能"""
        print(f"\n搜索关键词: {keyword}")
        print("="*70)

        results = []
        for skill_file in sorted(self.skills_dir.glob("*.md")):
            if skill_file.name == "README.md":
                continue

            try:
                content = skill_file.read_text(encoding='utf-8')
                if keyword.lower() in content.lower():
                    # 统计出现次数
                    count = content.lower().count(keyword.lower())

                    # 提取上下文
                    lines = content.split('\n')
                    contexts = []
                    for i, line in enumerate(lines):
                        if keyword.lower() in line.lower():
                            contexts.append(line.strip())
                            if len(contexts) >= 3:  # 最多显示3个上下文
                                break

                    results.append({
                        'file': skill_file.stem,
                        'count': count,
                        'contexts': contexts
                    })
            except Exception as e:
                print(f"警告：读取 {skill_file.name} 失败: {e}")

        # 按出现次数排序
        results.sort(key=lambda x: x['count'], reverse=True)

        if not results:
            print(f"未找到包含 '{keyword}' 的技能")
            return

        print(f"\n找到 {len(results)} 个相关技能:\n")
        for i, result in enumerate(results, 1):
            print(f"{i}. {result['file']:<30} (出现 {result['count']} 次)")
            for ctx in result['contexts'][:2]:
                if len(ctx) > 100:
                    ctx = ctx[:97] + "..."
                print(f"   └─ {ctx}")
            print()

    def search_tool(self, tool_name):
        """搜索使用特定工具的技能"""
        print(f"\n搜索工具: {tool_name}")
        print("="*70)

        results = []
        for skill_file in sorted(self.skills_dir.glob("*.md")):
            if skill_file.name == "README.md":
                continue

            try:
                content = skill_file.read_text(encoding='utf-8')
                # 查找工具链部分
                if '## 工具链' in content or '## Tool' in content:
                    if tool_name.lower() in content.lower():
                        results.append(skill_file.stem)
            except:
                pass

        if not results:
            print(f"未找到使用 '{tool_name}' 的技能")
            return

        print(f"\n找到 {len(results)} 个使用 {tool_name} 的技能:\n")
        for skill in results:
            print(f"  • {skill}")

    def list_by_category(self):
        """按类别列出所有技能"""
        print("\n技能分类列表")
        print("="*70)

        categories = {
            '逆向工程': [],
            '渗透测试': [],
            '恶意代码分析': [],
            'AI安全': [],
            '开发辅助': [],
            '工程纪律': [],
            '其他': []
        }

        for skill_file in sorted(self.skills_dir.glob("*.md")):
            if skill_file.name == "README.md":
                continue

            try:
                content = skill_file.read_text(encoding='utf-8')

                # 解析category
                category = '其他'
                for line in content.split('\n')[:20]:
                    if line.startswith('category:'):
                        category = line.split(':', 1)[1].strip()
                        break

                if category not in categories:
                    category = '其他'

                categories[category].append(skill_file.stem)
            except:
                categories['其他'].append(skill_file.stem)

        for category, skills in categories.items():
            if skills:
                print(f"\n【{category}】({len(skills)}个)")
                for skill in sorted(skills):
                    print(f"  • {skill}")

    def show_summary(self, skill_name):
        """显示技能摘要"""
        skill_file = self.skills_dir / f"{skill_name}.md"

        if not skill_file.exists():
            print(f"错误：技能不存在 {skill_name}")
            return

        content = skill_file.read_text(encoding='utf-8')
        lines = content.split('\n')

        print(f"\n{'='*70}")
        print(f"技能: {skill_name}")
        print('='*70)

        # 显示前30行（通常包含元数据和简介）
        for line in lines[:30]:
            print(line)

        if len(lines) > 30:
            print(f"\n... (完整内容共 {len(lines)} 行)")
            print(f"\n查看完整内容: cat skills/{skill_name}.md")

    def get_stats(self):
        """获取技能库统计信息"""
        print("\n技能库统计")
        print("="*70)

        total_size = 0
        total_lines = 0
        skill_sizes = []

        for skill_file in self.skills_dir.glob("*.md"):
            if skill_file.name == "README.md":
                continue

            size = skill_file.stat().st_size
            total_size += size

            lines = len(skill_file.read_text(encoding='utf-8').split('\n'))
            total_lines += lines

            skill_sizes.append({
                'name': skill_file.stem,
                'size': size,
                'lines': lines
            })

        # 排序
        skill_sizes.sort(key=lambda x: x['size'], reverse=True)

        print(f"\n总技能数: {len(skill_sizes)}")
        print(f"总大小: {total_size / 1024:.1f} KB")
        print(f"总行数: {total_lines:,}")
        print(f"平均大小: {total_size / len(skill_sizes) / 1024:.1f} KB")

        print(f"\n最大的10个技能:")
        for i, skill in enumerate(skill_sizes[:10], 1):
            print(f"{i:2}. {skill['name']:<35} {skill['size']/1024:>6.1f} KB  ({skill['lines']:>5} 行)")

    def export_tools_list(self):
        """导出所有技能中提到的工具列表"""
        print("\n提取工具列表...")
        print("="*70)

        tools = set()

        for skill_file in self.skills_dir.glob("*.md"):
            if skill_file.name == "README.md":
                continue

            try:
                content = skill_file.read_text(encoding='utf-8')

                # 简单提取：查找常见工具名称模式
                import re
                # 匹配代码块中的命令
                commands = re.findall(r'`([a-z0-9_-]+)`', content)
                tools.update(commands)

            except:
                pass

        # 过滤常见词
        common_words = {'the', 'and', 'for', 'with', 'from', 'this', 'that', 'use', 'can', 'will'}
        tools = {t for t in tools if len(t) > 2 and t not in common_words}

        print(f"\n共提取 {len(tools)} 个潜在工具名称")
        print("\n常见工具:")
        for tool in sorted(tools)[:50]:
            print(f"  • {tool}")


def main():
    if len(sys.argv) < 2:
        print("""
技能库搜索工具

用法:
    python skill_search.py search <关键词>       # 搜索关键词
    python skill_search.py tool <工具名>         # 搜索工具
    python skill_search.py category              # 按类别列出
    python skill_search.py show <技能名>         # 显示技能摘要
    python skill_search.py stats                 # 统计信息
    python skill_search.py tools                 # 导出工具列表

示例:
    python skill_search.py search frida
    python skill_search.py tool IDA
    python skill_search.py show game-hacking
        """)
        sys.exit(0)

    searcher = SkillSearch()
    command = sys.argv[1]

    if command == "search" and len(sys.argv) >= 3:
        searcher.search_keyword(sys.argv[2])

    elif command == "tool" and len(sys.argv) >= 3:
        searcher.search_tool(sys.argv[2])

    elif command == "category":
        searcher.list_by_category()

    elif command == "show" and len(sys.argv) >= 3:
        searcher.show_summary(sys.argv[2])

    elif command == "stats":
        searcher.get_stats()

    elif command == "tools":
        searcher.export_tools_list()

    else:
        print("错误：无效的命令")
        sys.exit(1)


if __name__ == "__main__":
    main()
