"""Funniest Excuse for Being Late 参赛入口，140 字符内。"""
from pathlib import Path

LINE = (
    "Running late — I left on time, but my keys staged a protest and hid in "
    "the one pocket I never check."
)


# 修订：钥匙抗议藏口袋，可信又好笑。
def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
