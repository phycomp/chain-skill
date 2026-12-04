#!/usr/bin/env python3
"""chain-skill 歸屬句一致性測試（rev-skill Gate 2 / Gate 3）。

對帳依據：~/skill-reports/audit-skill-chain-vs-chain-skill.md #6
viz-router 自述 route-only、不自行產出／驗證；chain-skill 不得宣稱它
owns / 直接執行 doc-layer + code-layer compliance。
"""

from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "SKILL.md"
text = SKILL.read_text(encoding="utf-8")

checks = []


def check(name, ok):
    checks.append((name, ok))


# 舊矛盾歸屬句不得殘留
for bad in (
    "viz-router    (doc layer + code layer compliance)",
    "hooks `viz-router` to\nverify doc-layer and code-layer demo compliance",
    "`viz-router` owns demo-code",
    "Goal is a **logic/compliance review** → hook `rev-skill` → `viz-router`.",
):
    check("移除舊歸屬句: " + bad[:44], bad not in text)

# 新歸屬句必須存在
for good in (
    "route only → child",
    "Logic L6 文件↔實作一致",
    "does not verify by itself",
    "Logic check: 2026-11-25 (歸屬句修正)",
):
    check("存在新歸屬句: " + good[:44], good in text)

failed = [name for name, ok in checks if not ok]
for name, ok in checks:
    print(("PASS: " if ok else "FAIL: ") + name)
if failed:
    print(f"RED: {len(failed)} check(s) failed")
    raise SystemExit(1)
print("GREEN: all checks passed")
