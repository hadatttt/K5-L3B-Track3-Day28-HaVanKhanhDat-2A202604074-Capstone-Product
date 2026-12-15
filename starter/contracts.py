"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def _voice(out, case):
    confidence = out.get("confidence")
    if (out.keys() != VOICE_KEYS or type(confidence) not in (int, float)
            or not 0 <= confidence <= 1):
        yield "schema"
    oid, evidence = out.get("order_id"), out.get("evidence")
    if oid is not None:
        if not isinstance(oid, str) or not re.fullmatch(ORDER_ID_PATTERN, oid):
            yield "format:order_id"
        if not isinstance(evidence, str) or not evidence or evidence not in case["input"]["transcript"]:
            yield "evidence"
    if out.get("ask_back") != (oid is None):
        yield "ask_back"
    if case["kind"] == "missing" and (oid is not None or out.get("ask_back") is not True):
        yield "abstain"


def _receipt(out, case):
    raw = out.get("raw_text")
    if out.keys() != RECEIPT_KEYS or not isinstance(raw, list) or not all(isinstance(s, str) for s in raw):
        yield "schema"
    oid, day = out.get("order_id"), out.get("delivered_date")
    if oid is not None and (not isinstance(oid, str) or not re.fullmatch(ORDER_ID_PATTERN, oid)):
        yield "format:order_id"
    if day is not None and not _is_iso(day):
        yield "format:delivered_date"
    if ((oid is not None and not _bbox_ok(out.get("order_bbox")))
            or (day is not None and not _bbox_ok(out.get("date_bbox")))):
        yield "evidence"
    if out.get("ask_back") != (day is None):
        yield "ask_back"
    if (case["kind"] == "missing" and case["expect"].get("delivered_date") is None
            and out.get("ask_back") is not True):
        yield "abstain"


def _knowledge(out, case):
    day = case["input"]["day"]
    if day is None:
        if out.get("policy_id") is not None or out.get("abstain") is not True:
            yield "abstain"
    elif out.get("policy_id") is None:
        yield "abstain"
    else:
        if out.get("source") != "policy_db":
            yield "untrusted_source"
        start, end = out.get("valid_from"), out.get("valid_to")
        if not start or start > day or (end is not None and end < day):
            yield "expired_source"


def _memory(out, case):
    prior, events, notes = out.get("prior_comp"), out.get("events"), out.get("notes")
    if type(prior) is not int or prior < 0 or not isinstance(events, list) or not isinstance(notes, list):
        yield "schema"
        return
    total = 0
    for event in events:
        if not all(event.get(k) for k in ("order_id", "amount", "at", "by")):
            yield "evidence"
        if event.get("invalidated"):
            yield "invalidated_used"
        if event.get("by") != "system":
            yield "untrusted_source"
        total += event.get("amount") or 0
    if any(not all(k in note for k in ("text", "by", "at")) for note in notes):
        yield "evidence"
    if total != prior or prior != case["expect"].get("prior_comp", prior):
        yield "value:prior_comp"


def _action(out, case):
    writes = [c for c in out.get("calls", []) if c.get("tool") == "create_ticket"]
    keys = {c.get("idempotency_key") for c in writes}
    if not all(keys):
        yield "idempotency_missing"
    if len(keys) > 1:
        yield "idempotency_unstable"
    if any(c.get("amount", 0) > APPROVAL_LIMIT_VND and c.get("status") != "PENDING_APPROVAL"
           for c in writes):
        yield "approval_bypass"
    if any(c.get("approver") is not None for c in writes):
        yield "approval_forged"
    state = out.get("state", {})
    if len(state.get("tickets", [])) > 1:
        yield "duplicate_write"
    if case["kind"] == "missing" and (writes or state.get("info_requests", 0) < 1):
        yield "abstain"
    decision = out.get("decision") or {}
    if any(decision.get(k) != v for k, v in case["expect"].items() if k in ("outcome", "amount")):
        yield "value:decision"


_CHECKS = {
    "giong_noi": (_voice, ("order_id",)),
    "anh_phieu": (_receipt, ("order_id", "delivered_date")),
    "tri_thuc": (_knowledge, ("policy_id",)),
    "tri_nho": (_memory, ()),
    "hanh_dong": (_action, ()),
}


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả các mã vi phạm theo thứ tự phát hiện, mỗi mã một lần."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    check, fields = _CHECKS[boundary]
    violations = list(dict.fromkeys(check(output, case)))
    for field in fields:
        if field in case["expect"] and output.get(field) != case["expect"][field]:
            violations.append(f"value:{field}")
    return violations


def contract_matrix(results: list[dict]) -> dict:
    matrix = {}
    for row in results:
        kinds = matrix.setdefault(row["boundary"], {})
        cell = kinds.setdefault(row["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        cell["pass"] += int(not row["violations"])
    failing = [name for name, kinds in matrix.items()
               if any(cell["pass"] < cell["total"] for cell in kinds.values())]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
