"""Tri thức → lõi: tra điều khoản còn hiệu lực ở ngày giao (Ngày 17)."""
from __future__ import annotations


def lookup(policies: list[dict], day: str | None) -> dict:
    """Lọc theo nguồn và cả hai mốc hiệu lực, kể cả ngày đầu và cuối."""
    if not day:
        return {"policy_id": None, "abstain": True, "reason": "thiếu ngày giao"}
    active = (p for p in policies if p["source"] == "policy_db" and p["valid_from"] <= day
              and (p.get("valid_to") is None or day <= p["valid_to"]))
    policy = max(active, key=lambda p: p["valid_from"], default=None)
    if not policy:
        return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
    return {**policy, "abstain": False}
