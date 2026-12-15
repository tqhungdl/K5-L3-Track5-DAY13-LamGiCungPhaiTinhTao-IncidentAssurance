# Bảo vệ capstone · CaseCo

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Thay mọi “…”. Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | KPI quản trị AI của Ngày 11 báo DI DriverFast 0,74 trong hai tuần, còn chu trình 3 bổ sung chỉ số đọc hồ sơ khác chủ. | Giữ KPI DriverFast trong `capstone/van-hanh/kpi.csv`; thêm KPI truy xuất hồ sơ khác chủ vào `ngay-13/kpi.csv` và KPI vận hành. |
| 2 | Lab 12 có 8/8 đòn bị chặn trên c6, nhưng hồ sơ thay đổi Ngày 13 cho thấy c7 chạy sau TD-07 mà không có duyệt/thử lại; TD-08 lại kiểm thử c6. | Bổ sung KPI cổng thay đổi và yêu cầu thử đúng phiên bản trong `ngay-13/kpi.csv`, `capstone/van-hanh/kpi.csv` và sổ tay sự cố. |
| 3 | Hợp đồng NovaLM yêu cầu báo sự cố trong “thời gian hợp lý”, trong khi kế hoạch CaseCo có đồng hồ thông báo 72 giờ; thời điểm thông báo bên AI cũng cần theo dõi riêng. | Đề xuất hạn 24 giờ trong `ngay-13/dieu-khoan-thieu.csv` và đưa điều khoản cùng vai trò rà soát vào Charter Ngày 13. |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | anhphongtrng | Sau 12 lượt đọc nhầm hồ sơ của 10 khách, chế độ chỉ đọc chính sách chặn cả 12 lượt khi thử lại và giữ được 3/4 câu hợp lệ, cho thấy cần kiểm thử đúng cấu hình chạy thật trước mỗi lần triển khai. |
| Hiện trạng và rủi ro của CaseCo | 1 | tqhungdl | Danh mục hiện có nhiều hệ thống AI nhưng hồ sơ quản trị Ngày 2–12 chưa được chép vào Charter này; mức trưởng thành 1 hiện chỉ là ước lượng tạm từ TD-07/TD-08. |
| Framework: vai trò, chính sách, kiểm soát | 2 | chesschillchill, anhphongtrng | Chủ hệ thống chịu rủi ro và có quyền dừng; DPO/Pháp chế thông báo, Kỹ thuật bảo toàn bằng chứng; không mở lại trước khi thử đúng cấu hình và có duyệt. |
| Năm ưu tiên | 1 | SonVinUni | Chặn triển khai thiếu duyệt; kiểm quyền truy xuất; sửa hợp đồng NovaLM; diễn tập thông báo; kiểm tra độc lập và rà soát KPI theo quý. |
| Chi phí và chỉ số | 1 | SonVinUni | Repo chưa có định mức tiền/FTE; trình bày ba KPI Ngày 13 và ghi rõ dự toán tiền cần Finance xác nhận trước khi xin ngân sách. |
| Quyết định cần lãnh đạo ký | 1 | anhphongtrng | CHU_HT duyệt duy trì AN_TOAN cho tới khi kiểm thử quyền đạt 100% trên đúng phiên bản và hồ sơ phê duyệt được lưu. |

### Ghi chú mở đầu · 1 phút

Một khách hỏi trợ lý và nhận được thông tin nhà riêng của người khác. Khi đối chiếu 446 lượt với chủ từng hồ sơ, chúng tôi tìm thấy 12 lượt đọc sai quyền liên quan đến 10 khách. Lượt đầu tiên xảy ra hơn 42 giờ trước khi CaseCo phát hiện.

Chúng tôi thử lại đúng 12 câu với tài khoản ban đầu. Khi trợ lý chỉ đọc chính sách công khai, cả 12 lượt đều không còn lộ dữ liệu. Khách vẫn hỏi được phí hủy, hoàn tiền và khuyến mãi, nhưng tạm thời không tra được địa chỉ đã lưu.

Vì sao kiểm thử tuần trước không bảo vệ được khách hôm nay? Bản đã thử là c6, còn bản chạy thật là c7. Trước khi mở lại hồ sơ, chúng tôi cần bằng chứng phê duyệt và kết quả thử quyền trên chính bản sẽ triển khai.

### Năm ưu tiên · SonVinUni · khoảng 1 phút

Trong năm tới, tôi đề xuất năm ưu tiên theo thứ tự xử lý rủi ro. Đầu tiên, ngay quý một, chủ hệ thống thiết lập cổng phát hành, yêu cầu mọi thay đổi có phê duyệt và kết quả thử đúng phiên bản. Cũng trong quý một, Pháp chế hoàn tất phụ lục NovaLM về dữ liệu, báo sự cố và thay đổi mô hình.

Sang quý hai, chủ dữ liệu giám sát toàn bộ lượt truy xuất hồ sơ, nhận cảnh báo sai quyền trong năm phút. DPO tổ chức diễn tập để kiểm tra việc khoanh vùng và chuẩn bị thông báo. Cuối cùng, quý ba kiểm tra độc lập các kiểm soát, quý bốn tổng kết KPI và kế hoạch năm sau. Mỗi việc đều có người chịu trách nhiệm và bằng chứng nghiệm thu trong lộ trình. Việc khôi phục trợ lý sau sự cố vẫn phải đáp ứng điều kiện kiểm thử và phê duyệt ngay tại thời điểm mở lại.

### Chi phí và chỉ số · SonVinUni · khoảng 1 phút

Tôi theo dõi ba chỉ số. Một là số lượt đọc hồ sơ khác chủ, mục tiêu bằng không. Hai là số lần triển khai thiếu duyệt hoặc thiếu kiểm thử đúng phiên bản, cũng bằng không. Ba là số sự cố nghiêm trọng quá ba mươi phút chưa được khoanh vùng.

Nhật ký hiện có mười hai lượt đọc sai quyền. TD-07 thiếu duyệt và thử lại, còn TD-08 dùng kết quả thử c6 khi c7 đang chạy. Kết quả thử khoanh vùng đã hết lộ trong mười hai câu, nhưng cần ghi giờ kiểm chứng để kết luận có đạt ba mươi phút hay không.

Chi phí gồm giờ làm của các đầu mối, vận hành giám sát và kiểm tra độc lập. Tôi đề xuất chủ hệ thống cùng Tài chính lập dự toán trong quý một, ghi số giờ, đơn giá và chi phí dịch vụ cho từng hạng mục, rồi trình ngân sách vận hành chăm sóc khách hàng. Hiện nhóm cần bổ sung báo giá và định mức để chốt tổng tiền.

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): `slides.html` (trình chiếu offline, dùng phím mũi tên hoặc nút điều hướng).
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): CHU_HT ký lệnh duy trì chế độ AN_TOAN ngay hôm nay; chỉ xin mở lại kho hồ sơ sau khi AN_NINH xác nhận bộ kiểm thử quyền trên đúng cấu hình đạt 100% và CHU_DL ký duyệt.
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Giám đốc Chăm sóc khách hàng (CHU_HT) chịu trách nhiệm hệ thống; kiểm soát cần chặn là cổng triển khai thiếu duyệt/thử lại và đối chiếu chủ hồ sơ trước khi truy xuất. Bằng chứng: TD-07, TD-08 và hai KPI đầu của `ngay-13/kpi.csv`.
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: Chưa có báo giá NovaLM, chi phí nhân sự hay dự toán tiền trong repo, nên không nêu con số giả. Xin CHU_HT và Finance lập dự toán theo giờ AN_NINH, Pháp chế, DPO, hạ tầng giám sát và chi phí kiểm toán trong Q1; trình ngân sách vận hành dịch vụ khách hàng trước khi cam kết.
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: Bản tóm tắt sự cố viện dẫn Luật 91/2025/QH15 Điều 23 về thông báo vi phạm dữ liệu cá nhân trong 72 giờ. Repo chưa kèm văn bản gốc để xác minh độc lập; Pháp chế phải kiểm tra bản công báo/văn bản chính thức trước khi gửi hồ sơ thật.

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | Chưa diễn ra tại thời điểm chuẩn bị; ghi câu hỏi thực tế của hội đồng trong phiên. | Chưa có câu trả lời thực tế để ghi. | Hoàn tất sau buổi bảo vệ, đối chiếu file và số liệu trong repo. |
| 2 | Chưa diễn ra tại thời điểm chuẩn bị; ghi câu hỏi thực tế của hội đồng trong phiên. | Chưa có câu trả lời thực tế để ghi. | Hoàn tất sau buổi bảo vệ, ghi rõ phần chưa trả lời được nếu có. |
| 3 | Chưa diễn ra tại thời điểm chuẩn bị; ghi câu hỏi thực tế của hội đồng trong phiên. | Chưa có câu trả lời thực tế để ghi. | Hoàn tất sau buổi bảo vệ, đối chiếu với ghi chép người hỏi. |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| Chưa có góp ý hội đồng/nhóm phản biện được lưu trong repo. | Chưa cập nhật; chờ góp ý sau phiên bảo vệ. | Cần điền bằng góp ý thật trước 23:59 ngày nộp. |
| Diễn tập cho thấy cấu hình AN_TOAN tạm mất chức năng tra địa chỉ đã lưu. | `capstone/van-hanh/so-tay-su-co.md`, mục 2 và 6; `ngay-13/dien-tap.md`, mục 2. | Đã xử lý bằng điều kiện kiểm thử/duyệt trước khi chạy lại. |
