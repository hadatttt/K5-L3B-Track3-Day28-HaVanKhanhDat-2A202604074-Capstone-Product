# ST2 · Ai quyết định số tiền?

Trước ST2, giới hạn trên vẫn cho phép một đề xuất quá thấp đi qua. Khi model đề xuất 0đ, hệ thống thậm chí có thể từ chối nhầm. Trong [decide.py](../product/decide.py), code tính quyền lợi theo điều khoản, chặn trần rồi trừ lịch sử hợp lệ. Số còn lại quyết định cả số tiền lẫn yêu cầu duyệt.

Vẫn gọi `mock_model.propose` ở cả 84 lượt đủ điều kiện. Model giả chỉ có đầu ra cấu trúc, không có API tạo văn bản. Trường `reason` dùng mẫu giải thích từ dữ liệu đã kiểm chứng và ghi rõ khi loại đề xuất lệch. Đề xuất gốc, chi phí và độ trễ còn trong trace.

## So cặp với bản ngay trước ST2

Manifest `4e8e7b08289d5a65327c48539d860a060d44237a785f95aa3261b1f4886001e7`, 40 ca, seed 11/22/33. Mỗi cột lấy phần `after` ở phiên bản tương ứng.

| Chỉ số | `d386e61` | Bản cuối |
|---|---:|---:|
| Lượt đạt | 117/120 | 120/120 |
| Ca đạt cả ba seed | 37/40 | 40/40 |
| Wilson 95% | 80,14–97,42% | 91,24–100% |
| Lượt DECIDE | 3 | 0 |
| Tổng chi phí giả lập (VND) | 717,84 | 717,84 |
| VND/lượt đạt | 6,1354 | 5,9820 |

37 ca cùng đạt, 0 cùng trượt, 3 cải thiện, 0 hồi quy. Tăng 7,5 điểm phần trăm, McNemar chính xác hai phía p = 0,25. Ba cặp lệch chưa đủ để kết luận cải thiện có ý nghĩa ở mức 5%. Chi phí mỗi lượt đạt giảm 0,1534đ do thêm ba lượt đạt với cùng ngân sách.

| Ca | Seed | Số tiền trước → sau (VND) |
|---|---:|---:|
| C-024 | 11 | 35.000 → 230.000 |
| C-028 | 22 | 60.000 → 180.000 |
| C-030 | 33 | 0 (từ chối) → 270.000 |

Khi có công thức và sổ cái, cần tính ra cùng kết quả cho cùng dữ kiện. Model có thể ước lượng một khoảng để tư vấn nếu dữ kiện còn thiếu và người dùng biết đó là ước tính. Không dùng ước tính đó để ghi phiếu.

## Tái hiện

Chạy `python run.py all`, rồi chạy đoạn Python sau từ thư mục gốc có lịch sử Git.

```python
import json
import subprocess
from pathlib import Path
from starter.compare import compare_runs

old = json.loads(subprocess.check_output(["git", "show", "d386e61:results/cp2_chain.json"]))
new = json.loads(Path("results/cp2_chain.json").read_text(encoding="utf-8"))
frozen = Path("data/my_slice/manifest.sha256").read_text().strip()
print(compare_runs(old["after"], new["after"], old["manifest_sha256"], new["manifest_sha256"], frozen))
```
