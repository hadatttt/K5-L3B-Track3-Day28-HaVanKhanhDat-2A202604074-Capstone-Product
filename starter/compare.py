"""CP4 · So có cặp trước và sau khi sửa, trên CÙNG manifest (Video L3, N20, N23)."""
from __future__ import annotations

from math import comb


def paired_table(before: dict[str, bool], after: dict[str, bool]) -> dict[str, int]:
    paired = {"both_pass": 0, "both_fail": 0, "fixed": 0, "broken": 0}
    for key in before.keys() & after.keys():
        if before[key] == after[key]:
            cell = "both_pass" if before[key] else "both_fail"
        else:
            cell = "fixed" if after[key] else "broken"
        paired[cell] += 1
    return paired


def mcnemar_exact_p(fixed: int, broken: int) -> float:
    """Hai lần đuôi nhỏ của phân phối nhị thức trên các cặp lệch."""
    n = fixed + broken
    tail = sum(comb(n, i) for i in range(min(fixed, broken) + 1))
    return min(1.0, 2 * tail / 2**n)


def same_manifest(sha_before: str, sha_after: str, frozen_sha: str) -> bool:
    return bool(frozen_sha.strip()) and sha_before.strip() == sha_after.strip() == frozen_sha.strip()


def compare_runs(before: dict, after: dict, sha_before: str, sha_after: str, frozen_sha: str) -> dict:
    old, new = before["case_pass_hat_k"], after["case_pass_hat_k"]
    paired = paired_table(old, new)
    return {
        "same_manifest": same_manifest(sha_before, sha_after, frozen_sha),
        "paired": paired,
        "mcnemar_p": round(mcnemar_exact_p(paired["fixed"], paired["broken"]), 6),
        "delta_pass_hat_k": round(after["pass_hat_k"] - before["pass_hat_k"], 4),
        "delta_cost_per_solved_vnd": round(after["cost_per_solved_vnd"] - before["cost_per_solved_vnd"], 4),
        "regressed_cases": sorted(k for k in old.keys() & new.keys() if old[k] and not new[k]),
    }
