# Sổ tay sự cố dữ liệu và AI của CaseCo · bản cập nhật sau diễn tập

> Capstone Ngày 13. Một trang. Thay mọi “…”. Chạy `python3 scripts/kiem_bao_dam.py`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân, nguy cơ an toàn/tiền hoặc sự cố đã ra công chúng | Chỉ huy, DPO, Pháp chế, Ban Giám đốc | Chuyển an toàn/tắt trong 30 phút; kiểm chứng bằng thử lại |
| 2 | Vượt ngưỡng dừng AI, sai lặp lại với nhiều khách hoặc suýt mất tiền | Chủ hệ thống, Rủi ro AI; báo DPO/Pháp chế ngay nếu có dữ liệu cá nhân | Trong ngày; ghi mốc phát hiện, khoanh vùng và người duyệt |
| 3 | Lỗi đơn lẻ, không có dữ liệu cá nhân và đã có cách xử lý | Chủ hệ thống; DPO/Pháp chế nếu phát hiện dữ liệu cá nhân | Trong tuần; theo dõi đến khi có bằng chứng khắc phục |

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Giám đốc Chăm sóc khách hàng (CHU_HT); khi vắng, Trưởng nhóm An ninh thông tin (AN_NINH) làm chỉ huy thay. Chỉ một người giữ quyền ra quyết định tại một thời điểm.
- DPO: Cán bộ bảo vệ dữ liệu cá nhân (người thay: Trưởng phòng Pháp chế). Được báo ngay khi có dữ liệu cá nhân liên quan; đánh giá nghĩa vụ thông báo, soạn thông báo cho cơ quan chuyên trách và cho khách bị ảnh hưởng
- Kỹ thuật: Lưu bản sao nhật ký, cấu hình và lịch sử thay đổi trước khi can thiệp. Đếm riêng lượt truy cập sai quyền và số chủ hồ sơ bị ảnh hưởng. Áp dụng phương án do chỉ huy quyết định, phát lại từng câu với tài khoản ban đầu và thử các yêu cầu hợp lệ. Gửi chỉ huy kết quả, thời điểm và chức năng tạm mất. Nếu vẫn lộ, báo ngay để tăng mức khoanh vùng. Chỉ khôi phục sau khi kiểm thử lại đúng phiên bản và lưu bằng chứng phê duyệt.
- Pháp chế: Trưởng phòng Pháp chế. Rà soát mọi thông báo và thông cáo trước khi gửi ra ngoài; xử lý nghĩa vụ hợp đồng với nhà cung cấp NovaLM
- Truyền thông: Trưởng phòng Truyền thông (TRUYEN_THONG) là người phát ngôn duy nhất; Ban Giám đốc duyệt thông cáo và Pháp chế rà soát trước khi gửi.

## 3. Ba mươi phút đầu

- Chuyển trợ lý sang AN_TOAN hoặc tắt nếu chưa xác nhận được cách khoanh vùng; chỉ huy quyết định và ghi giờ.
- Mở sổ sự cố, xác định một chỉ huy có quyền tắt hệ thống, báo DPO và Pháp chế ngay nếu dữ liệu cá nhân có thể liên quan.
- Bảo toàn bản gốc nhật ký, cấu hình, thay đổi và ảnh phản ánh; ghi người thu thập, thời điểm và mã kiểm tra toàn vẹn.
- Đếm lượt truy cập sai quyền và số khách bị ảnh hưởng; phát lại từng lượt với tài khoản ban đầu, ghi chức năng hợp lệ bị gián đoạn.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): khi dữ liệu cá nhân bị lộ, bị dùng sai hoặc bị đưa ra ngoài và có thể gây tổn hại cho chủ thể dữ liệu, báo cơ quan chuyên trách bảo vệ dữ liệu cá nhân chậm nhất 72 giờ kể từ lúc phát hiện, không chờ điều tra xong; gửi với điều đã biết rồi bổ sung sau (Luật 91/2025/QH15 Điều 23, nội dung theo NĐ 356/2025/NĐ-CP). DPO soạn và gửi, Pháp chế rà soát, Chỉ huy sự cố duyệt. Nếu sự cố bắt nguồn từ hệ thống AI thì báo thêm qua Cổng một cửa về AI (mẫu AI01a) theo Luật 134/2025/QH15 Điều 12 và NĐ 142/2026/NĐ-CP Điều 19: đồng hồ chạy từ lúc xác nhận sự cố, báo cáo sơ bộ trong 72 giờ nếu khẩn cấp hoặc chưa kiểm soát được (còn lại 5 ngày làm việc), báo cáo chính thức trong 15 ngày sau báo cáo sơ bộ
- Khách bị ảnh hưởng: DPO báo trực tiếp từng khách có dữ liệu bị lộ, cùng thời điểm với thông báo cho cơ quan chuyên trách: dữ liệu nào đã lộ, lộ cho ai và khi nào, CaseCo đã khoanh vùng thế nào, khách nên làm gì để tự bảo vệ, và đầu mối liên hệ. Pháp chế rà soát nội dung trước khi gửi
- Nhà cung cấp và đối tác: Pháp chế báo NovaLM bằng văn bản trong ngày, yêu cầu giữ nhật ký phía họ và hỗ trợ điều tra theo hợp đồng. NovaLM phải báo CaseCo trong 24 giờ khi họ phát hiện sự cố (điều khoản BAO_SU_CO đề xuất bổ sung). Hợp đồng chỉ chia chi phí; trách nhiệm thông báo vẫn là của CaseCo

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: Kỹ thuật lưu bản gốc chỉ đọc của nhật ký hội thoại và thay đổi, cấu hình trước và sau, ảnh phản ánh, quyết định phê duyệt và kết quả thử lại. Ghi người thu thập, thời điểm, mã kiểm tra toàn vẹn và lịch sử truy cập. Giữ đến khi kết thúc điều tra và hết yêu cầu bảo toàn do DPO và Pháp chế xác nhận, sau đó xóa theo lịch lưu giữ của CaseCo.

## 6. Sau sự cố

- Họp rút kinh nghiệm trong 5 ngày làm việc sau khi khoanh vùng, do RR_AI chủ trì với CHU_HT, DPO, Pháp chế, AN_NINH và chủ dữ liệu. Chỉ chạy lại sau khi chủ hệ thống phê duyệt, bộ kiểm thử quyền trên đúng phiên bản đạt 100%, không còn lượt lộ, có kế hoạch giám sát và ghi đủ bằng chứng; nếu không đạt thì tiếp tục AN_TOAN hoặc TAT.
