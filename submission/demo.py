"""Chạy lại một ca ở hai phiên bản, mỗi lần dùng máy chủ giả lập mới."""
import argparse
from pathlib import Path

from logix.gen import load_slice
from logix.harness import load_parts, run_case
from starter.attribution import tag_failure


def replay(case_id, seed=11):
    pack = load_slice(Path(__file__).resolve().parents[1] / "data" / "my_slice")
    case = next((c for c in pack["cases"] if c["case_id"] == case_id), None)
    if case is None or seed not in pack["manifest"]["k_seeds"]:
        raise ValueError("Ca hoặc seed nằm ngoài manifest")
    before, after = [run_case(case, pack["world"], seed, load_parts(version))
                     for version in ("baseline.product_v0", "product")]
    return before, after


def show(trace):
    steps = trace["steps"]
    print("Giọng nói", steps["voice"]["evidence"], "→", steps["voice"]["order_id"])
    print("Ảnh", steps["receipt"]["order_id"], steps["receipt"]["delivered_date"])
    for line in steps["receipt"]["raw_text"]:
        print("   ", line)
    print("Điều khoản", steps["knowledge"]["policy_id"], "· Đã trả", steps["memory"]["prior_comp"])
    decision = steps.get("decision")
    if decision:
        print("Đề xuất", decision["proposal"])
        print("Quyết định", decision["outcome"], decision["amount"], decision["reason"])
    if trace["error"]:
        print("Lỗi", trace["error"]["message"])
    print("Máy chủ", trace["final_state"])
    print("Checker", trace["checker"]["pass"], "· Nhãn", tag_failure(trace))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_id")
    parser.add_argument("--seed", type=int, default=11)
    args = parser.parse_args()
    before, after = replay(args.case_id, args.seed)
    for name, trace in (("v0", before), ("Bản cuối", after)):
        print(f"\n{name} · {args.case_id} · seed {args.seed}")
        show(trace)
    raise SystemExit(0 if after["checker"]["pass"] else 1)
