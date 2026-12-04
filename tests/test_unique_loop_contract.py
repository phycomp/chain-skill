#!/usr/bin/env python3
"""RED/GREEN for the unique-closed-loop direction contract in chain-skill."""

from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "SKILL.md"


def text() -> str:
    return SKILL.read_text(encoding="utf-8")


def test_unique_loop_contract_section_exists():
    assert "唯一閉環方向契約" in text(), "缺少『唯一閉環方向契約』小節"


def test_unique_main_chain_declared():
    t = text()
    assert "skill-gvnor" in t and "rev-skill Gate 0" in t, (
        "未宣告 skill-gvnor → rev-skill Gate 0–6 主鏈"
    )


def test_single_direction_is_not_a_defect():
    t = text()
    assert "單向" in t and ("不是缺陷" in t or "刻意" in t), (
        "未宣告單向 hook 是刻意設計／非缺陷"
    )


def test_audit_does_not_require_bidirectional_every_edge():
    t = text()
    assert "稽核" in t and "雙向" in t, "未宣告稽核不以每邊雙向做通過條件"


def test_four_governance_skills_have_roles():
    t = text()
    for name in ("skill-crud", "skill-family", "dev-skill", "evolv-router"):
        assert name in t, f"未定位四技能角色：{name}"


def test_logic_check_line_added():
    t = text()
    assert "Logic check: 2026-11-30" in t, "未記錄 2026-11-30 Logic check"
