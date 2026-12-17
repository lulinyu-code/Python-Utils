"""
考研倒计时工具

功能：
    - 计算距离目标日期还有多少天
    - 支持多个目标日期同时倒计时
    - 可指定默认考研初试日期（2026-12-19）

用法：
    python countdown.py                          # 显示内置目标
    python countdown.py 2026-12-19               # 指定单个目标
    python countdown.py 2026-12-19 2027-01-10    # 多个目标
"""
import sys
from datetime import date, datetime


# 内置的考研初试日期（2026 年考研）
DEFAULT_TARGETS = [
    ("2026 考研初试", date(2026, 12, 19)),
]


def parse_date(s):
    """解析 YYYY-MM-DD 格式字符串为 date 对象。"""
    return datetime.strptime(s, "%Y-%m-%d").date()


def days_until(target):
    """计算距离目标日期的天数（今天算第 0 天）。"""
    return (target - date.today()).days


def show_countdown(targets):
    today = date.today()
    print("=" * 40)
    print(f"  今天：{today.strftime('%Y-%m-%d %A')}")
    print("=" * 40)
    for name, target in targets:
        days = days_until(target)
        if days > 0:
            msg = f"距离【{name}】还有 {days} 天"
        elif days == 0:
            msg = f"【{name}】就是今天！加油！"
        else:
            msg = f"【{name}】已过去 {-days} 天"
        print(f"  ⏳ {msg}")
    print("=" * 40)
    # 附加鼓励语
    min_days = min((days_until(t) for _, t in targets), default=0)
    if 0 < min_days <= 30:
        print("  冲刺阶段，稳住节奏，你一定可以！💪")
    elif 30 < min_days <= 100:
        print("  按计划推进，每天进步一点点。📚")
    elif min_days > 100:
        print("  漫漫长路，贵在坚持。种一棵树最好的时间是现在。🌱")


def main():
    args = sys.argv[1:]
    if args:
        targets = [(f"目标 {i+1}", parse_date(a)) for i, a in enumerate(args)]
    else:
        targets = DEFAULT_TARGETS
    show_countdown(targets)


if __name__ == "__main__":
    main()
