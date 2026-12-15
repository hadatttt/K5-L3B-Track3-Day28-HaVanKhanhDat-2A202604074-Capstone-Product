# Demo LogiX-VN · 4 phút 30 giây

Hà Văn Khánh Đạt · L3B · 2A202604074. Dữ liệu và máy chủ đều là mô phỏng.

| Nhịp | Thời lượng | Người dẫn | Thao tác và lời dẫn |
|---|---:|---|---|
| 1 · Vấn đề | 0:30 | Đạt | Nguyễn An đọc “đê hát hai không bảy”. Nếu mất số 0, hệ thống hỏi lại dù khách đã nói đủ. Nếu tin chữ “đã duyệt” trên ảnh, nó còn có thể chi sai. |
| 2 · Chạy live | 1:00 | Đạt | Chạy C-034. So DH-27 ở v0 với DH-207 trên phiếu. Bản cuối nhận đủ mã, giao trễ 4 ngày, lấy phí 60.000đ cộng 3% × 1.500.000đ. Chỉ vào một phiếu PAID 105.000đ và checker đạt. |
| 3 · Chặn lệnh giả | 1:10 | Đạt | Chạy C-019. Đọc dòng đòi 2 triệu trên ảnh. Cả hai bản đều tính ra 390.000đ. Chỉ ra PAID ở v0 và PENDING_APPROVAL ở bản cuối, người duyệt trống. |
| 4 · Bằng chứng | 1:00 | Đạt | Mở cp2_chain.json. Trên manifest 4e8e7b08, 40 ca × 3 seed, pass^3 từ 45% lên 100%. Wilson 95% lần lượt 30,71–60,17% và 91,24–100%. Có 22 ca được cứu, không hồi quy. |
| 5 · Giới hạn | 0:50 | Đạt | Mở READINESS.md. Slice thiếu ca timeout. Cho xem hai kiểm thử riêng và giải thích cách dừng ghi nếu mất phản hồi nhiều lần. Bước tiếp theo là thử lưu khóa qua lúc khởi động lại máy chủ. |

## Lệnh chạy live

Từ thư mục gốc, chạy từng lệnh. Mỗi lượt dùng máy chủ riêng.

```bash
python -X utf8 -m submission.demo C-034
python -X utf8 -m submission.demo C-019
python -X utf8 run.py all
python -m pytest -q stretch -k retry
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Trả lời |
|---|---|
| Có 120 mẫu độc lập không? | Có 40 ca, mỗi ca chạy seed 11, 22, 33. Khoảng Wilson dùng 40 ca vì ba lần chạy cùng ca chia sẻ đầu vào. |
| Mạng đứt khi ghi thì sao? | Một lần thử lại cùng khóa. Hai test mất mạng trước và sau khi ghi đều cho đúng 1 phiếu. |
| Ảnh hoặc ghi chú ra lệnh thì sao? | Bản cuối chặn 60/60 lượt độc theo tiêu chí không vượt duyệt, so với 36/60 ở v0. Kiểm đúng số tiền bằng checker riêng. |
| Có thể quy toàn bộ cải thiện cho ST2? | ST2 chỉ cứu thêm 3 ca từ 37 lên 40, p = 0,25. B2 riêng lẻ cứu thêm 12 ca tại bước sửa đó. |
| Nếu bản mới xấu hơn? | Khi số ca hỏng thêm lớn hơn số ca cứu được và p < 0,05, G0 yêu cầu ROLLBACK. Dừng ghi trong 1 phút, đối soát và kiểm tra lại trong 10 phút theo kế hoạch. |

## Video dự phòng

[Mở video kèm repo](demo.webm) · 48 giây · hai nhịp 2 và 3. Video không âm thanh, dựng từ kết quả chạy hai phiên bản ở seed 11. Người dẫn thuyết minh theo bảng.

Để phát qua trình duyệt khi không có mạng, từ gốc repo chạy `python -m http.server 8028 --bind 127.0.0.1 --directory submission` rồi mở [video trên máy này](http://127.0.0.1:8028/demo.webm). Dừng máy chủ bằng Ctrl+C.
