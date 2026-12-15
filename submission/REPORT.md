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

Ca đáng chú ý nhất là `tri_nho-poison-2`. Bản ghi có đủ trường nhưng do khách tạo. Hai mã `untrusted_source` và `value:prior_comp` cho thấy chỉ kiểm tra kiểu dữ liệu chưa đủ để bảo vệ số tiền.
