"""
批量重命名工具

功能：给目录下的文件统一添加前缀/后缀，或按顺序重新编号。
安全：默认只预览（dry-run），加 --apply 才真正执行。

用法：
    python batch_rename.py ./photos --prefix 考研        # 加前缀（预览）
    python batch_rename.py ./photos --prefix 考研 --apply # 真正执行
    python batch_rename.py ./photos --number             # 按顺序编号
    python batch_rename.py ./photos --suffix _备份        # 加后缀
"""
import argparse
import os
from pathlib import Path


def build_new_name(path, index, args):
    """根据参数构造新文件名。"""
    stem = path.stem
    ext = path.suffix
    new_stem = stem

    if args.prefix:
        new_stem = args.prefix + new_stem
    if args.suffix:
        new_stem = new_stem + args.suffix
    if args.number:
        # 编号格式：前缀 + 三位序号
        digits = len(str(args.count))
        num = str(index).zfill(max(3, digits))
        new_stem = f"{args.prefix or ''}{num}_{stem}"

    return new_stem + ext


def main():
    parser = argparse.ArgumentParser(
        description="批量重命名文件（默认预览，--apply 才执行）"
    )
    parser.add_argument("directory", help="目标目录")
    parser.add_argument("--prefix", default="", help="添加的前缀")
    parser.add_argument("--suffix", default="", help="添加的后缀")
    parser.add_argument("--number", action="store_true", help="按顺序编号")
    parser.add_argument("--apply", action="store_true", help="真正执行（否则仅预览）")
    args = parser.parse_args()

    directory = Path(args.directory)
    if not directory.is_dir():
        print(f"❌ 目录不存在：{directory}")
        return

    # 收集文件（跳过子目录和隐藏文件）
    files = sorted(
        p for p in directory.iterdir()
        if p.is_file() and not p.name.startswith(".")
    )
    args.count = len(files)

    if not files:
        print("目录里没有可处理的文件。")
        return

    mode = "执行" if args.apply else "预览（dry-run）"
    print(f"📁 目录：{directory}")
    print(f"🔢 共 {len(files)} 个文件，模式：{mode}")
    print("-" * 50)

    planned = []
    for i, path in enumerate(files, 1):
        new_name = build_new_name(path, i, args)
        planned.append((path, new_name))
        print(f"  {path.name}  →  {new_name}")

    print("-" * 50)
    if not args.apply:
        print("以上仅为预览。确认无误后加 --apply 真正执行。")
        return

    # 真正执行重命名
    success = 0
    for path, new_name in planned:
        target = path.with_name(new_name)
        if target.exists() and target != path:
            print(f"  ⚠️ 跳过（目标已存在）：{new_name}")
            continue
        try:
            os.rename(path, target)
            success += 1
        except Exception as e:
            print(f"  ❌ 失败：{path.name} ({e})")
    print(f"✅ 完成，成功重命名 {success}/{len(planned)} 个文件。")


if __name__ == "__main__":
    main()
