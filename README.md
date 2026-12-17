# 🧰 Python 实用小工具集

> 一组日常能用到的小工具，每个都是单文件、无第三方依赖、开箱即用。

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📦 工具清单

| 工具 | 说明 | 用法示例 |
| :--- | :--- | :------- |
| [countdown.py](countdown.py) | 考研倒计时 + 目标日提醒 | `python countdown.py 2026-12-19` |
| [batch_rename.py](batch_rename.py) | 批量重命名文件（加前缀/序号） | `python batch_rename.py ./photos --prefix 考研` |
| [file_organizer.py](file_organizer.py) | 按文件类型自动分类整理目录 | `python file_organizer.py ./Downloads` |
| [tree_view.py](tree_view.py) | 以树形结构打印目录，可显示大小 | `python tree_view.py .` |

## 🚀 特点

- ✅ **零依赖**：只用 Python 标准库，装了 Python 就能跑
- ✅ **中文注释**：适合边用边学
- ✅ **安全设计**：批量操作前先预览、危险操作需确认

## 📖 详细说明

### 1. countdown.py — 考研倒计时
输入目标日期（默认 2026-12-19 考研初试），实时显示还剩多少天，并支持多目标。

### 2. batch_rename.py — 批量重命名
给一个目录里的文件统一加前缀/后缀、按顺序编号，支持 dry-run 预览模式。

### 3. file_organizer.py — 文件自动分类
按扩展名把文件归入「图片/文档/视频/压缩包/代码/其他」子目录，整理混乱的下载文件夹神器。

### 4. tree_view.py — 目录树
类似 `tree` 命令，图形化展示目录层级，可选显示每个文件的大小。

## ⚠️ 注意

批量重命名和文件整理会**移动/改名文件**，脚本默认带 `--dry-run` 预览，确认无误后加 `--apply` 才真正执行。

## 📄 License

[MIT](LICENSE) © lulinyu-code
