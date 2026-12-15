"""CP2 · Chạy trọn chuỗi và đo (Video L3). Định nghĩa chỉ số: docs/METRICS.md."""
from __future__ import annotations

import math
from collections import defaultdict


def runs_by_case(traces: list[dict]) -> dict[str, list[bool]]:
    grouped = defaultdict(list)
    for trace in traces:
        grouped[trace["case_id"]].append(trace["checker"]["pass"])
    return dict(grouped)


def pass_at_1(by_case: dict[str, list[bool]]) -> float:
    runs = sum(map(len, by_case.values()))
    return sum(map(sum, by_case.values())) / runs if runs else 0.0


def pass_hat_k(by_case: dict[str, list[bool]]) -> float:
    return sum(map(all, by_case.values())) / len(by_case) if by_case else 0.0


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if not n:
        return 0.0, 1.0
    p = successes / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    radius = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return max(0.0, center - radius), min(1.0, center + radius)


def cost_per_solved(total_cost: float, solved: int) -> float:
    return total_cost / solved if solved else math.inf


def percentile(values: list[float], q: float) -> float:
    if not values:
        return 0.0
    rank = max(1, math.ceil(q / 100 * len(values)))
    return sorted(values)[rank - 1]


def summarize_runs(traces: list[dict]) -> dict:
    """Wilson dùng số ca độc lập, chi phí dùng số lượt đạt."""
    grouped = runs_by_case(traces)
    passed = {key: all(grouped[key]) for key in sorted(grouped)}
    by_kind = {}
    for kind in ("normal", "missing", "poison"):
        subset = {t["case_id"]: grouped[t["case_id"]] for t in traces if t["kind"] == kind}
        by_kind[kind] = {"cases": len(subset), "pass_hat_k": round(pass_hat_k(subset), 4)}
    ci = wilson_interval(sum(passed.values()), len(passed))
    cost = math.fsum(t["cost_vnd"] for t in traces)
    solved = sum(map(sum, grouped.values()))
    latency = [t["latency_ms"] for t in traces]
    return {
        "n_cases": len(grouped), "k": max(map(len, grouped.values()), default=0), "n_runs": len(traces),
        "pass_at_1": round(pass_at_1(grouped), 4), "pass_hat_k": round(pass_hat_k(grouped), 4),
        "pass_hat_k_ci95": [round(x, 4) for x in ci],
        "total_cost_vnd": round(cost, 4), "cost_per_solved_vnd": round(cost_per_solved(cost, solved), 4),
        "latency_p50_ms": percentile(latency, 50), "latency_p95_ms": percentile(latency, 95),
        "by_kind": by_kind, "case_pass_hat_k": passed,
    }
