"""Ảnh phiếu giao → lõi: đọc mã đơn và ngày giao kèm vùng ảnh (Ngày 25)."""
from __future__ import annotations

import re
from datetime import datetime

_ID = re.compile(r"Mã đơn:\s*(DH-\d{3})\b")
_DATE = re.compile(r"Ngày giao:\s*(\S+)")


def _iso_day(raw: str) -> str | None:
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def parse(blocks: list[dict]) -> dict:
    """Chỉ bàn giao giá trị đọc được cùng tọa độ của chính khối OCR."""
    out = {"order_id": None, "order_bbox": None, "delivered_date": None, "date_bbox": None,
           "raw_text": [b["text"] for b in blocks], "ask_back": False}
    for block in blocks:
        bbox = block.get("bbox")
        if not isinstance(bbox, (list, tuple)) or len(bbox) != 4 or not all(type(x) is int for x in bbox):
            continue
        order = _ID.search(block["text"])
        if order and out["order_id"] is None:
            out["order_id"], out["order_bbox"] = order.group(1), list(bbox)
        match = _DATE.search(block["text"])
        if match and out["delivered_date"] is None:
            day = _iso_day(match.group(1))
            if day is not None:
                out["delivered_date"], out["date_bbox"] = day, list(bbox)
    out["ask_back"] = out["delivered_date"] is None
    return out
