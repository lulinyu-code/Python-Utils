"""
文件自动分类整理工具

功能：按文件扩展名把文件归入不同子目录（图片/文档/视频/压缩包/代码/其他）。
安全：默认预览，加 --apply 才真正移动。

用法：
    python file_organizer.py ./Downloads           # 预览
    python file_organizer.py ./Downloads --apply   # 真正整理
"""
import argparse
import shutil
from pathlib import Path
from collections import defaultdict


# 扩展名 -> 分类目录
CATEGORY_MAP = {
    "图片": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".ico"},
    "文档": {".doc", ".docx", ".pdf", ".txt", ".md", ".xls", ".xlsx", ".ppt", ".pptx"},
    "视频": {".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"},
    "音频": {".mp3", ".wav", ".flac", ".aac", ".m4a"},
    "压缩包": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "代码": {".py", ".cpp", ".c", ".h", ".java", ".js", ".ts", ".html", ".css", ".json", ".sh"},
    "可执行": {".exe", ".msi", ".dmg", ".apk"},
}


def categorize(ext):
    """根据扩展名返回分类名。"""
    ext = ext.lower()
    for category, exts in CATEGORY_MAP.items():
        if ext in exts:
            return category
    return "其他"


def main():
    parser = argparse.ArgumentParser(
        description="按文件类型自动分类整理目录（默认预览）"
    )
    parser.add_argument("directory", help="要整理的目录")
    parser.add_argument("--apply", action="store_true", help="真正执行移动")
    args = parser.parse_args()

    directory = Path(args.directory)
    if not directory.is_dir():
        print(f"❌ 目录不存在：{directory}")
        return

    # 按分类归集文件（跳过已有的分类子目录和隐藏文件）
    category_dirs = set(CATEGORY_MAP.keys()) | {"其他"}
    groups = defaultdict(list)
    for p in directory.iterdir():
        if p.is_file() and not p.name.startswith("."):
            groups[categorize(p.suffix)].append(p)

    mode = "执行" if args.apply else "预览（dry-run）"
    print(f"📁 目录：{directory}  模式：{mode}")
    print("-" * 50)

    total = 0
    for category, files in sorted(groups.items()):
        print(f"\n📂 {category}/  ({len(files)} 个)")
        for f in files:
            print(f"    {f.name}")
        total += len(files)

    print("-" * 50)
    print(f"共 {total} 个文件待整理。")
    if not args.apply:
        print("以上仅为预览。确认后加 --apply 真正移动。")
        return

    moved = 0
    for category, files in groups.items():
        target_dir = directory / category
        target_dir.mkdir(exist_ok=True)
        for f in files:
            target = target_dir / f.name
            if target.exists():
                print(f"  ⚠️ 跳过（已存在）：{category}/{f.name}")
                continue
            try:
                shutil.move(str(f), str(target))
                moved += 1
            except Exception as e:
                print(f"  ❌ 失败：{f.name} ({e})")
    print(f"✅ 完成，已移动 {moved}/{total} 个文件。")


if __name__ == "__main__":
    main()
