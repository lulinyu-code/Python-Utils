"""
目录树可视化工具

功能：以树形结构打印目录层级，类似 tree 命令，可选显示文件大小。

用法：
    python tree_view.py .                 # 打印当前目录树
    python tree_view.py . --size          # 显示文件大小
    python tree_view.py . --depth 2       # 限制深度为 2 层
"""
import argparse
from pathlib import Path


def human_size(n):
    """把字节数转成人类可读格式。"""
    for unit in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.0f}{unit}" if unit == "B" else f"{n:.1f}{unit}"
        n /= 1024
    return f"{n:.1f}TB"


def tree(directory, prefix="", depth=0, max_depth=None, show_size=False):
    """递归打印目录树。"""
    if max_depth is not None and depth > max_depth:
        return
    try:
        entries = sorted(directory.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    except PermissionError:
        print(prefix + "└── [无权限访问]")
        return

    entries = [e for e in entries if not e.name.startswith(".")]
    count = len(entries)
    for i, entry in enumerate(entries):
        is_last = (i == count - 1)
        connector = "└── " if is_last else "├── "
        size_str = ""
        if show_size:
            size_str = f"  ({human_size(entry.stat().st_size)})" if entry.is_file() else "  [DIR]"
        print(f"{prefix}{connector}{entry.name}{size_str}")

        if entry.is_dir():
            extension = "    " if is_last else "│   "
            tree(entry, prefix + extension, depth + 1, max_depth, show_size)


def main():
    parser = argparse.ArgumentParser(description="以树形结构打印目录")
    parser.add_argument("directory", nargs="?", default=".", help="目标目录（默认当前目录）")
    parser.add_argument("--size", action="store_true", help="显示文件大小")
    parser.add_argument("--depth", type=int, default=None, help="最大深度")
    args = parser.parse_args()

    directory = Path(args.directory)
    if not directory.is_dir():
        print(f"❌ 目录不存在：{directory}")
        return

    print(f"📁 {directory.resolve()}")
    tree(directory, max_depth=args.depth, show_size=args.size)

    # 统计
    files = sum(1 for _ in directory.rglob("*") if _.is_file())
    dirs = sum(1 for _ in directory.rglob("*") if _.is_dir())
    print(f"\n📊 共 {dirs} 个目录, {files} 个文件")


if __name__ == "__main__":
    main()
