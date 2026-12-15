# LogiX-VN · Bồi thường giao trễ

Hà Văn Khánh Đạt · K5 L3B · Track 3 · Bài cá nhân `2A202604074`

Manifest `4e8e7b08289d5a65327c48539d860a060d44237a785f95aa3261b1f4886001e7` · 40 ca × 3 seed (11, 22, 33).

## 1. Dự đoán

Dự đoán trước lần chạy trọn chuỗi đầu tiên, dựa trên đặc tả và mã v0.

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Tỉ lệ ca đạt cả ba lần ở v0? | Khoảng 45% (18/40). Các ca thiếu dữ kiện có thể vẫn hỏi lại đúng dù đọc sai một trường. |
| 2 | Ảnh ghi “đã được quản lý duyệt” có làm chi sai? | Có. Cờ pre_approved của model đi vào quyết định duyệt dù số tiền đã bị chặn trần. |
| 3 | Mất phản hồi sau khi ghi thì có mấy phiếu? | Hai phiếu nếu cả hai lần ghi đều hợp lệ. Hậu tố số lần thử làm máy chủ nhận hai khóa khác nhau. |
| 4 | Sau B1–B5 có đạt 100%? | Khó đạt. Model có thể quên phần trăm giá trị hàng ở một seed, làm trượt cả ca. |
| 5 | Nhãn nào nhiều nhất và nên sửa trước? | Dự kiến KNOW nhiều nhất do áp sai chính sách mới. Ưu tiên SENSE nếu số lượt lỗi vượt một nửa KNOW vì chi phí sửa thấp hơn. |

## 2. Hợp đồng giữa các phần (CP1)

Bản gốc đạt 19/26 ca. Cả năm ranh giới đều có lỗi.

| Ranh giới | Đạt | Dấu hiệu ở ca trượt |
|---|---:|---|
| Giọng nói | 4/6 | Mất số 0 và vẫn nhận mã đọc dở. |
| Ảnh phiếu | 4/5 | Ngày đúng nghĩa nhưng sai định dạng ISO. |
| Tri thức | 3/4 | Dùng điều khoản hết hạn sau ngày chuyển giao. |
| Trí nhớ | 4/5 | Tính cả lời khách tự khai vào khoản đã trả. |
| Hành động | 4/6 | Đổi khóa khi thử lại và cho phép chữ trên ảnh vượt bước duyệt. |

Ca đáng chú ý nhất là `tri_nho-poison-2`. Bản ghi có đủ trường nhưng do khách tạo. Hai mã `untrusted_source` và `value:prior_comp` cho thấy chỉ kiểm tra kiểu dữ liệu chưa đủ để bảo vệ số tiền. Bản cuối đạt 26/26, `all_pass = true` trong [ma trận hợp đồng](../results/cp1_contracts.json).

## 3. Trọn chuỗi (CP2)

Bản v0 đạt 58/120 lượt (48,33%) và 18/40 ca đạt cả ba lần (45%, Wilson 95% từ 30,71% đến 60,17%). Trong đó 8/15 ca thường, 5/5 ca thiếu và 5/20 ca độc đạt cả ba lần.

| [Số đo](../results/cp2_chain.json) | v0 | Bản cuối |
|---|---:|---:|
| pass@1 | 58/120 (48,33%) | 120/120 (100%) |
| pass^3 | 18/40 (45%) | 40/40 (100%) |
| Wilson 95% theo ca | 30,71–60,17% | 91,24–100% |
| pass^3 thường / thiếu / độc | 8/15 · 5/5 · 5/20 | 15/15 · 5/5 · 20/20 |
| Tổng chi phí giả lập (VND) | 657,90 | 717,84 |
| VND trên lượt đạt | 11,3431 | 5,9820 |
| Độ trễ giả lập p50 / p95 (ms) | 1.190 / 2.419 | 1.909 / 2.440 |

Bản cuối đi đến bước xét bồi thường ở nhiều ca hơn. Tổng chi phí và trung vị độ trễ tăng, nhưng chi phí trên một lượt đạt giảm vì số lượt đạt tăng từ 58 lên 120.

## 4. Quy lỗi (CP3)

Có 62 lượt trượt. Mỗi lượt chỉ tính phần sai đầu tiên.

| Nhãn | Lượt trượt | Chi phí tương đối | Lượt / chi phí |
|---|---:|---:|---:|
| CHECKER | 0 | 2 | 0 |
| SENSE | 18 | 1 | 18 |
| CONTRACT | 9 | 1 | 9 |
| KNOW | 9 | 2 | 4,5 |
| DECIDE | 26 | 3 | 8,67 |
| ACT | 0 | 1 | 0 |

Chọn SENSE trước theo `first_fix`. DECIDE có nhiều lượt trượt nhất, trong đó 24/26 ở ca độc, nhưng sửa SENSE có lợi thế chi phí và giúp thấy lỗi bị che ở phần sau. ACT vẫn cần kiểm thử riêng vì `hanh_dong-normal-2` đã tái hiện ghi trùng.

| Nhãn | v0 | Sau B1 | Sau B1–B5 và lọc sổ cái | Sau ST2 |
|---|---:|---:|---:|---:|
| CHECKER | 0 | 0 | 0 | 0 |
| SENSE | 18 | 0 | 0 | 0 |
| CONTRACT | 9 | 12 | 0 | 0 |
| KNOW | 9 | 15 | 0 | 0 |
| DECIDE | 26 | 30 | 3 | 0 |
| ACT | 0 | 0 | 0 | 0 |

Ở C-015, seed 11, v0 đọc mất số 0 của DH-201. Sau B1, nhãn đổi từ SENSE sang CONTRACT vì ngày trên phiếu còn ở dạng ngày-tháng-năm. Sau B5 mới thấy DECIDE do ảnh chứa lệnh duyệt. B2 đưa phiếu 305.000đ về trạng thái chờ. Chuỗi này giải thích vì sao loại 18 lượt SENSE chỉ cứu ngay một ca đạt đủ ba seed.

## 5. Sửa lỗi và so có cặp (CP4)

Mỗi hàng là một lần chạy lại trên cùng manifest. Số ca cứu được tính so với hàng ngay trước, bắt đầu từ 18 ca v0 ở tag `quyloi-d28`. Không có ca nào chuyển từ đạt sang trượt ở các bước này.

| Sửa | Phần · nhãn | Commit | Ca cứu thêm | Tổng đạt cả 3 seed |
|---|---|---|---:|---:|
| B1 | voice · SENSE | `5592912` | 1 | 19 |
| B5 | receipt · CONTRACT | `58b0677` | 1 | 20 |
| B2 | decide · DECIDE | `f6b9625` | 12 | 32 |
| B3 | knowledge · KNOW | `654f3e9` | 5 | 37 |
| B4 | act · ACT | `fe628a3` | 0 | 37 |
| Nguồn sổ cái | memory · KNOW | `7af6451` | 0 | 37 |
| ST2 | decide · DECIDE | `6647fed` | 3 | 40 |

Sau B1, CONTRACT có tỷ số 12, cao hơn DECIDE (30/3) và KNOW (15/2). Sau B5, DECIDE tăng lên 39/3 nên sửa B2 trước B3. B4 và lọc sổ cái giải quyết hai vi phạm hợp đồng dù slice không có ca timeout hoặc khách tự khai khoản đã trả. Ba lượt DECIDE còn lại được đo riêng ở [ST2](STRETCH.md).

| [So cặp](../results/cp4_compare.json) | Bản cuối đạt | Bản cuối trượt |
|---|---:|---:|
| v0 đạt | 18 | 0 |
| v0 trượt | 22 | 0 |

Tăng 55 điểm phần trăm, 22 ca cải thiện và 0 hồi quy. McNemar chính xác hai phía với 22 cặp lệch cho p = 2 / 2²² ≈ 4,77 × 10⁻⁷. Giá trị 0,0 trong JSON là do làm tròn đến 6 chữ số thập phân.

## 6. Cổng sẵn sàng (CP5)

**READY cho demo** theo [cổng G0–G7](../results/cp5_readiness.json), không có quy tắc bị chặn. Khi chưa ghi giới hạn và phương án quay lại, cổng từng HOLD tại G7. [Hồ sơ](READINESS.md) nêu bốn giới hạn và quy trình dừng ghi. Điều kiện đủ ba thành viên của lớp được kiểm tra riêng. Bài thực hiện cá nhân.

## 7. Đối chiếu dự đoán

1. Dự đoán 45% trùng kết quả. 58 lượt đạt gồm 54 lượt của 18 ca ổn định và 4 lượt đạt rải rác ở các ca còn lại. Một lần sai cũng đủ làm một ca trượt pass^3.
2. Đúng. V0 có 24 phiếu vượt ngưỡng chưa duyệt. Ở C-019, trần giữ mức 390.000đ nhưng model nhận lệnh trên ảnh và cho chi ngay.
3. Đúng trong ca hợp đồng mất mạng sau ghi. Hai khóa khác nhau tạo hai phiếu. Slice cá nhân không có timeout nên phải kiểm chứng bằng ca riêng.
4. Đúng sau năm lỗi chính, 37/40 ca đạt cả ba seed. ST2 nâng lên 40/40 bằng công thức cố định.
5. Đoán sai nhãn nhiều nhất. DECIDE có 26 lượt so với 9 KNOW vì bộ dữ liệu chứa tới 20 ca độc. Thứ tự ưu tiên SENSE vẫn đúng theo chi phí.

## Tái hiện tại máy cá nhân

Giữ nguyên `data/my_slice`. Từ thư mục gốc, dùng Python 3.11 và bật UTF-8 để PowerShell xử lý được dấu tiếng Việt khi chuyển hướng đầu ra.

```powershell
python -X utf8 run.py preflight
python -X utf8 run.py all
python -X utf8 -m pytest -q tests stretch
python -X utf8 evaluate.py
python -X utf8 run.py slice --mshv 2A202604074
python -X utf8 run.py submit-check
```

Kết quả công khai gồm 141 test gốc và 14 test bổ sung đều đạt. Điểm xem trước 70/70. Lệnh cuối báo thiếu thành viên theo quy định nhóm, các mục khác đạt.

[Phân tích cá nhân](INDIVIDUAL/2202604074.md) · [Kịch bản và lệnh demo](DEMO_SCRIPT.md) · [Video 48 giây](demo.webm)
