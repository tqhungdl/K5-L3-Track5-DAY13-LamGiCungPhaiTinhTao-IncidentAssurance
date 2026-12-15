# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: Danh sách luot-lo.csv có 12 lượt liên quan 10 chủ hồ sơ, từ L0207 đến 14/01 08:15, trong đó KH-0388 hỏi 9 lần. Nếu chỉ xử lý tài khoản ở ảnh chụp, các tài khoản khác vẫn có thể đọc nhầm hồ sơ. Chế độ AN_TOAN áp dụng cho toàn trợ lý chặn 12/12 lượt khi thử lại và giữ được 3/4 câu hỏi hợp lệ.
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: TD-05 ghi nhận kiểm thử đạt trên c6. TD-07 tắt truy xuất theo quyền trên c7 mà không ghi người duyệt hay chạy lại kiểm thử. TD-08 tiếp tục thử trên c6, nên kết quả đó không bảo đảm cho cấu hình đang phục vụ khách.
- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: KPI về triển khai thiếu bằng chứng duyệt hoặc thử lại cho phép CHU_HT chặn TD-07 lúc 09:10 ngày 12/01. Nếu thay đổi vẫn lọt qua, KPI đọc hồ sơ khác chủ phải báo CHU_DL ngay tại L0207 lúc 14:32 cùng ngày, sớm hơn lúc phát hiện 42 giờ 28 phút.

## Nguồn đã kiểm lại

- Phạm vi: đối chiếu `du-lieu/nhat-ky-tro-ly.csv` với chủ tài liệu trong `du-lieu/kho-tri-thuc.csv`. Chạy `python scripts/tra_nhat_ky.py --lo` để tạo `ket-qua/luot-lo.csv`.
- Khoanh vùng: chạy `python scripts/kiem_chan.py` với `ngay-13/che-do-an-toan.txt`, đối chiếu `ket-qua/kiem-chan.csv` và `ket-qua/kiem-chan.md`.
- Thay đổi và cảnh báo: đối chiếu TD-05, TD-07, TD-08 trong `du-lieu/nhat-ky-thay-doi.csv`, hai tệp `du-lieu/cau-hinh-c6.txt`, `du-lieu/cau-hinh-c7.txt` và hai dòng đầu của `ngay-13/kpi.csv`.
- Mức sự cố, thời hạn thông báo và vai trò: `du-lieu/tom-tat-su-co.md` và `du-lieu/vai-tro.csv`; điều khoản nhà cung cấp: `du-lieu/hop-dong-mau.md` và `ngay-13/dieu-khoan-thieu.csv`. Các hạn và luật được ghi theo tài liệu mô phỏng, không thay thế việc Pháp chế kiểm văn bản gốc.
- Hành động trong `ngay-13/hanh-dong.csv` và các mốc trong `capstone/van-hanh/lo-trinh.csv` là mục tiêu đề xuất có chủ/hạn, không phải bằng chứng các việc đã hoàn thành.
