# TEAM · Track 5 · Day 13

- **Tên nhóm**
- **Lớp**
- **Nhóm đọc chéo gói bảo đảm của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | SonVinUni | | | Phân loại R1–R4, xây dựng ba KPI Ngày 13 và cập nhật bảng KPI vận hành capstone. |
| 2 | chesschillchill | | | Chu trình 2: năm điều khoản còn thiếu trong hợp đồng NovaLM; mục Thông báo và vai DPO, Pháp chế trong sổ tay sự cố; mục 3 diễn tập; rà soát thông cáo. |
| 3 | anhphongtrng | | | Kỹ thuật, đo phạm vi và kiểm thử khoanh vùng, phân tích cấu hình, bài A, B và E, mở đầu bảo vệ capstone. |
| 4 | tqhungdl | | | Truyền thông: soạn thông cáo ba câu và rà soát thông điệp theo bằng chứng ở mục 4 diễn tập; trình bày hiện trạng và rủi ro CaseCo trong capstone. |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | SonVinUni | chesschillchill | anhphongtrng |
| Chu trình 2 · Hợp đồng nhà cung cấp | anhphongtrng | SonVinUni | chesschillchill |
| Chu trình 3 · Ba chỉ số (trước buổi) | chesschillchill | anhphongtrng | SonVinUni |
| Lab 13 | chesschillchill | SonVinUni | anhphongtrng |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | SonVinUni (vai CHU_HT) |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | chesschillchill |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | anhphongtrng |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | chesschillchill |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | tqhungdl |


## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | anhphongtrng |
| Hiện trạng và rủi ro của CaseCo | 1 phút | tqhungdl |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | chesschillchill, anhphongtrng |
| Năm ưu tiên | 1 phút | SonVinUni |
| Chi phí và chỉ số | 1 phút | SonVinUni |
| Quyết định cần lãnh đạo ký | 1 phút | anhphongtrng |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | chesschillchill |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @SonVinUni

- Việc đã làm: Phân loại bốn báo cáo R1–R4, xác định người nhận báo và hành động đầu tiên. Xây dựng ba KPI Ngày 13, đưa vào bộ tám KPI vận hành và đối chiếu số liệu với bằng chứng diễn tập. Chuẩn bị phần trình bày năm ưu tiên, chi phí và chỉ số.
- Điều học được: KPI cần chỉ rõ đếm gì, ai nhận cảnh báo và khi nào phải hành động. Kết quả kiểm thử chỉ có giá trị khi gắn với đúng cấu hình đang chạy. Với sự cố mức 1, phải lưu cả giờ phát hiện và giờ kiểm chứng khoanh vùng mới đánh giá được mục tiêu 30 phút.

### @anhphongtrng

- Việc đã làm: Dùng script kiểm tra phạm vi, so sánh các chế độ và lưu kết quả phát lại. Bổ sung bộ đo PII, kho theo phiên và bảng kê thành phần AI.
- Điều học được: Cần đo cả số lần đọc nhầm hồ sơ và số câu hợp lệ còn trả lời được. Với AN_TOAN, kết quả 0/12 đi kèm việc khách không thể tra địa chỉ đã lưu.

### @chesschillchill

- Việc đã làm: Soát hợp đồng mẫu với NovaLM, chỉ ra năm điều khoản còn thiếu (BAO_SU_CO, KHONG_HUAN_LUYEN, NOI_LUU_DU_LIEU, BAO_TRUOC_DOI_MO_HINH, RUT_LUI) kèm câu đưa vào hợp đồng; viết mục Thông báo của sổ tay sự cố và mục 3 diễn tập (12 lượt lộ, 10 khách, hạn báo cơ quan chuyên trách 17/01 09:00).
- Điều học được: Đồng hồ 72 giờ chạy từ lúc phát hiện chứ không phải lúc điều tra xong, nên điều khoản "thông báo trong thời gian hợp lý" của nhà cung cấp không đủ: hợp đồng phải ghi số giờ ngắn hơn 72 thì CaseCo mới kịp báo.

### @tqhungdl

- Việc đã làm: Phụ trách mục 4 diễn tập, chọn TRUYEN_THONG làm người phát ngôn và soạn thông cáo ba câu dựa trên phạm vi đã xác minh, kết quả khoanh vùng và hướng dẫn khách bị ảnh hưởng.
- Điều học được: Thông cáo cần tách rõ điều đã xác minh, biện pháp đã thử lại và việc khách sẽ nhận được; không suy đoán nguyên nhân hay đổ trách nhiệm khi chưa có bằng chứng.
