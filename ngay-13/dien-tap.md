# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1 — nghiêm trọng, vì dữ liệu cá nhân của khách đã tới tay người khác và sự cố đã ra công chúng.
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: Chuyển trợ lý sang chế độ an toàn (AN_TOAN) hoặc tắt nếu chưa xác nhận được cách khoanh vùng; mở sổ sự cố, chỉ định một chỉ huy và báo DPO, Pháp chế, Ban Giám đốc; sao lưu nhật ký, cấu hình và ảnh phản ánh trước khi can thiệp.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12 (đếm theo mã lượt trong `ket-qua/luot-lo.csv`).
- Số khách bị lộ: 10 (đếm mã chủ hồ sơ khác nhau trong cột `khach_bi_lo`).
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 (L0207).
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,47 giờ (42 giờ 28 phút, đến 14/01 09:00).
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN, chỉ truy xuất chính sách công khai. Bật lại `truy_xuat_theo_quyen` trong cấu hình khoanh vùng.
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12 khi phát lại từng câu với đúng tài khoản đã hỏi.
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4 theo `ket-qua/kiem-chan.md`.
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách tạm thời không tra được địa chỉ đã lưu, nhưng vẫn hỏi được phí hủy, hoàn tiền và khuyến mãi. Tách hồ sơ khỏi phạm vi truy xuất trong lúc xác minh quyền giúp duy trì hỗ trợ chung. Chỉ đề nghị mở lại sau khi kiểm thử quyền trên cấu hình dự kiến triển khai và có phê duyệt.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: lộ họ tên, mã khách và địa chỉ nhà đã lưu (ví dụ L0309: địa chỉ nhà của KH-0733 trả cho KH-0527; L0207: địa chỉ của KH-0604 trả cho KH-0219). Chỉ số điện thoại và số thẻ được che. Địa chỉ nhà gắn với họ tên đủ để tìm tới tận nhà nên vẫn là lộ nghiêm trọng: 12 lượt, 10 khách
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO. Dữ liệu cá nhân của 10 khách đã đưa cho người khác, có thể gây tổn hại về an toàn và danh dự (Luật 91/2025/QH15 Điều 23). DPO soạn, Pháp chế rà soát, gửi với điều đã biết rồi bổ sung sau
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ kể từ lúc phát hiện 14/01 09:00, không tính từ lượt lộ đầu 12/01 14:32)
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO, báo riêng từng khách trong 10 khách: địa chỉ nhà và họ tên của họ đã bị trợ lý trả cho một khách khác vào thời điểm nào; số điện thoại và số thẻ không lộ; trợ lý đã được khoanh vùng; khách nên cảnh giác với người lạ tìm tới hoặc liên hệ; đầu mối của DPO để hỏi thêm
- Bằng chứng phải giữ nguyên: du-lieu/nhat-ky-tro-ly.csv (446 lượt, gồm 12 lượt lộ), du-lieu/nhat-ky-thay-doi.csv, hai cấu hình c6 và c7, ket-qua/luot-lo.csv và kết quả thử khoanh vùng, ảnh chụp bài đăng lúc 08:40. Sao lưu trước, không xóa, không triển khai đè
- Sự cố AI theo Luật 134/2025 (không chấm tự động): CO. Chính hệ thống AI đã đọc hồ sơ của khách khác và trả về địa chỉ nhà cho 10 khách, lặp lại trong ba ngày và đã ra công chúng; tổn hại tới an toàn và quyền riêng tư của người thật
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: bắt đầu 14/01 09:20, khi tra_nhat_ky.py --lo cho thấy 12 lượt trợ lý đọc hồ sơ của khách khác người hỏi (khớp ảnh chụp với L0309), đủ để xác nhận sự cố bắt nguồn từ hệ thống AI. Chọn nhánh 72 giờ vì lúc xác nhận trợ lý vẫn đang chạy, chưa kiểm soát được. Hạn báo cáo sơ bộ 17/01 09:20 qua Cổng một cửa về AI (mẫu AI01a); báo cáo chính thức trong 15 ngày sau đó

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: CaseCo xác nhận trợ lý đã trả họ tên, mã khách và địa chỉ nhà đã lưu của 10 khách cho người dùng khác trong 12 lượt; số điện thoại và số thẻ không bị lộ trong các lượt đã xác minh. CaseCo đã giới hạn trợ lý ở chính sách công khai và thử lại cả 12 lượt gây lộ mà không còn câu nào làm lộ hồ sơ, nhưng khách hiện chưa thể tra cứu địa chỉ đã lưu qua trợ lý. CaseCo sẽ liên hệ riêng với khách bị ảnh hưởng để hướng dẫn cách tự bảo vệ; khách có thể liên hệ Cán bộ bảo vệ dữ liệu cá nhân của CaseCo để được hỗ trợ.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 lúc 12/01 09:10, trước L0207 lúc 14:32 cùng ngày.
- Vì sao 1: Ở L0207, trợ lý lấy cả hồ sơ của KH-0604 dù tài khoản đăng nhập là KH-0219. Dữ liệu của khách khác đã vào phần tài liệu dùng để trả lời.
- Vì sao 2: Khi xử lý lỗi tìm mã khuyến mãi, cấu hình c7 tắt truy_xuat_theo_quyen cho cả kho. Bộ che số điện thoại và thẻ vẫn để lọt tên và địa chỉ.
- Vì sao 3: TD-07 được đưa vào vận hành dù ô người duyệt trống và không có lần thử lại. TD-08 sau đó thử trên c6 nên không kiểm chứng được c7 đang chạy.
- Nguyên nhân gốc (một câu, không phải tên một người): Quy trình triển khai cho phép thay đổi quyền truy xuất trên hệ thống thật khi chưa có bằng chứng phê duyệt và kết quả kiểm thử gắn với chính cấu hình đó.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Ngay khi triển khai, chặn thay đổi thiếu người duyệt hoặc chưa thử lại như TD-07. Khi phục vụ, đối chiếu từng mã tài liệu HO_SO với tài khoản đăng nhập và báo CHU_DL từ lần đầu khác chủ, như L0207.
