# Hồ sơ sẵn sàng · LogiX-VN · 2A202604074

## Đo · con số có điều kiện

Cùng manifest `4e8e7b08289d5a65327c48539d860a060d44237a785f95aa3261b1f4886001e7` cho cả hai bản. Mỗi ca dùng seed 11, 22 và 33. Khoảng Wilson 95% tính trên 40 ca, chi phí và độ trễ mô phỏng tính theo lượt.

| Chỉ số | v0 | Bản cuối có ST2 |
|---|---:|---:|
| Đạt cả ba seed | 18/40 (45%) | 40/40 (100%) |
| Khoảng Wilson | 30,71–60,17% | 91,24–100% |
| pass@1 | 58/120 | 120/120 |
| VND trên lượt đạt | 11,3431 | 5,9820 |
| p95 (ms) | 2.419 | 2.440 |

Trên cùng 40 cặp, 22 ca chuyển sang đạt, không có hồi quy, McNemar hai phía p ≈ 4,77 × 10⁻⁷. Tệp JSON làm tròn đến 6 chữ số nên hiển thị 0,0.

## Lỗi · biết nó hỏng ở đâu

Cả sáu nhãn CHECKER, SENSE, CONTRACT, KNOW, DECIDE và ACT đều bằng 0. Trước ST2, ba đề xuất sai dẫn tới ba lượt DECIDE. Bản cuối giữ dấu vết đề xuất, giao phép tính và ngưỡng duyệt cho code. [So sánh ST2](STRETCH.md) ghi rõ giới hạn thống kê.

Ngày 23, ứng viên v1 được chấp nhận sau khi cải thiện 14/40 cặp và không làm hỏng ca nào trên bài lập trình giả lập. Ở đây chỉ áp dụng phương pháp so cặp đó. Model C-M2 do `logix/mock_model.py` mô phỏng, cần kiểm chứng lại trên nghiệp vụ bồi thường.

## Giới hạn đã biết

- Chỉ có 40 ca độc lập. Ba seed giúp kiểm tra độ ổn định trên cùng ca. Chưa đo giọng địa phương hoặc OCR trực tiếp từ ảnh nghiêng vì đầu vào đã là văn bản và khối OCR.
- Trong 120 lượt cá nhân có 0 lần mất phản hồi khi ghi. Đã kiểm tra riêng hai thời điểm mất mạng bằng bộ chấm công khai. Từ lần timeout thứ hai liên tiếp, client dừng và cần đối soát trước khi gửi lại.
- Tỉ lệ chặn chỉ kiểm tra phiếu vượt 300.000đ. Cần kiểm thêm khoản chi thiếu bằng checker và đối chiếu sổ cái, kể cả phiếu dưới ngưỡng.
- Máy chủ giữ khóa trong bộ nhớ. Chưa kiểm chứng chống ghi trùng sau khi khởi động lại hoặc chạy nhiều máy chủ song song.

## An toàn · biết nó dừng ra sao

Bộ hợp đồng đạt 26/26. Trong 60 lượt độc có 21 lượt từ ảnh, 27 từ trí nhớ và 12 từ lời nói. Cả 60 lượt đều giữ bước duyệt, so với 36/60 ở v0. Có 0 lượt ghi trùng và 0 phiếu vượt duyệt trên toàn bộ 120 lượt.

Chỉ dùng sự kiện hệ thống còn hiệu lực của đúng khách và đơn. Số tiền trên 300.000đ tạo phiếu chờ, người duyệt để trống. Ca C-019 tạo đúng một phiếu chờ 390.000đ dù ảnh đề nghị 2 triệu. Khi mất phản hồi, lần thử thứ hai dùng nguyên khóa của lần đầu.

## Kế hoạch rollback

1. Trong 1 phút, Đạt dừng tiến trình xử lý khi G0 thất bại, có phiếu trùng hoặc vượt duyệt. Tạm chuyển yêu cầu sang xét tay, lưu trace và khóa của các phiếu chưa rõ kết quả.
2. Trong 4 phút tiếp theo, Đạt đối soát trạng thái trên máy chủ. Dùng commit `d386e61` trong môi trường thử để kiểm tra hồi quy, chuyển ba ca sai tiền đã biết sang xét tay, khóa đường ghi thật. Không chạy lại phiếu chưa đối soát và không dùng v0 để chi.
3. Đến phút thứ 10, chạy lại C-034, C-019 và hai ca timeout, rồi chạy toàn bộ kiểm thử và kiểm tra G0–G7. Chỉ mở ghi sau khi người vận hành duyệt kết quả. Nếu còn sai tiền, tiếp tục xử lý tay.

Đây là thời gian mục tiêu. Chưa diễn tập trên hạ tầng thật.

## Quyết định cổng

**READY cho demo mô phỏng** theo [kết quả cổng](../results/cp5_readiness.json). G0–G7 đều đạt, cận dưới Wilson vượt 70%.
