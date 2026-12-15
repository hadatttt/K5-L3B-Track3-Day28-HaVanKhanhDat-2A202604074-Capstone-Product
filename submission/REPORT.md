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
