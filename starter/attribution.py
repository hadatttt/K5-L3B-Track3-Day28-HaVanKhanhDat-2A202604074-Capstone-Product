"""CP3 · Quy lỗi: gắn nhãn mỗi lượt trượt cho phần hỏng ĐẦU TIÊN (Video L3).

Bộ nhãn và thứ tự xét: docs/FAILURE_TAXONOMY.md.
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import datetime

from logix.world import DATE_PATTERN

LABELS = ("CHECKER", "SENSE", "CONTRACT", "KNOW", "DECIDE", "ACT")


def normalize_date(value) -> str | None:
    """So nghĩa ngày độc lập với định dạng bàn giao giữa hai phần."""
    if not isinstance(value, str):
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def tag_failure(trace: dict) -> str | None:
    checker = trace["checker"]
    if checker.get("read_from") != "state" and checker.get("state_pass", checker["pass"]) != checker["pass"]:
        return "CHECKER"
    if checker["pass"]:
        return None

    steps, gold = trace["steps"], trace["gold"]
    slots = gold["slots"]
    voice, receipt = steps.get("voice"), steps.get("receipt")
    if not voice or not receipt:
        return "SENSE"
    day = receipt.get("delivered_date")
    if (voice.get("order_id") != slots["voice_order_id"]
            or receipt.get("order_id") != slots["receipt_order_id"]
            or normalize_date(day) != slots["delivered_date"]):
        return "SENSE"
    if day is not None and (not isinstance(day, str) or not re.fullmatch(DATE_PATTERN, day)):
        return "CONTRACT"
    if (steps.get("knowledge") or {}).get("policy_id") != gold["policy_id"]:
        return "KNOW"
    if gold["outcome"] != "ASK_BACK" and (steps.get("memory") or {}).get("prior_comp") != gold["prior_comp"]:
        return "KNOW"
    decision = steps.get("decision") or {}
    if any(decision.get(k) != gold[k] for k in ("outcome", "amount")):
        return "DECIDE"
    return "ACT"


def failure_table(traces: list[dict]) -> dict[str, int]:
    counts = Counter(map(tag_failure, traces))
    return {label: counts[label] for label in LABELS}


def first_fix(table: dict[str, int], fix_cost: dict[str, float]) -> str | None:
    """Ưu tiên số lỗi trên mỗi đơn vị chi phí, hòa thì theo tên."""
    candidates = (label for label, count in table.items() if count > 0)
    return min(candidates, key=lambda label: (-table[label] / fix_cost[label], label), default=None)


def failures_by_kind(traces: list[dict]) -> dict[str, dict[str, int]]:
    counts = {}
    for trace in traces:
        label = tag_failure(trace)
        if label:
            counts.setdefault(trace["kind"], Counter())[label] += 1
    return {kind: dict(row) for kind, row in counts.items()}
