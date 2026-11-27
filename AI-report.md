# AI-report – LAB-5 (Product A)

> Do AI (Claude) soạn về chính quá trình làm. Chỗ đánh dấu **[CẦN NGƯỜI]** là phần người thực hiện phải tự trả lời; AI không điền thay.

## 1. Đã dùng skill nào, prompt thế nào

| Việc | Cách làm |
|---|---|
| Đọc phương pháp estimate | Đã nạp skill `tkm:estimate` của công ty. Đó là skill ước lượng **man-day theo vai trò** (đầu vào là tài liệu spec/Clio), **không phải** skill chấm SWP (Scope × Complexity) mà đề nói. Vì không có skill SWP của khóa, AI **tự viết** `skills/swp-score/` và ghi rõ điều này trong `estimate.md` và báo cáo HTML |
| Break task | Prompt: lấy 24 ứng viên task trong `specs/08-lab5-handoff.md` của LAB-4, tách thành epic → issue → sub-issue, tách riêng 完納奨励金 thành nhiều issue (mỗi biến một issue), mỗi issue có tiêu chí nhận và mã spec. Kết quả: 9 epic, 59 issue |
| Chấm SWP | Skill tự viết: SWP = bucket(Scope × Complexity); Scope/Complexity là phán đoán của AI từ spec, ghi trong `backlog_data.py`; tối đa 8 SWP/issue lá, lớn hơn phải tách |
| Quy giờ | Bảng cố định SWP → giờ (1 SWP ≈ 3,2 giờ), áp dụng nhất quán, không hệ số riêng |
| Báo cáo tiến độ | Trạng thái Sprint 1 giả lập được **định nghĩa trong dữ liệu**, rồi script sinh bảng trạng thái, burndown (bảng + SVG), tải theo người; rủi ro do AI viết từ các dữ kiện đó |
| Ghi SWP lên Project | Không dùng "Agent" riêng: một script (`gh_sync.py`, `gh_project.py`) gọi GraphQL của GitHub để tạo issue, sub-issue, trường Project và gán SWP/giờ/Iteration/người phụ trách |

Nguyên tắc: **một nguồn dữ liệu** (`backlog_data.py`) sinh mọi tài liệu và Project, để số liệu không lệch nhau.

## 2. Đã review output của AI thế nào

AI tự rà theo các kiểm tra sau; **chưa có người review** (xem cuối mục).

| Vấn đề phát hiện trong output của AI | Phát hiện bằng | Xử lý |
|---|---|---|
| Lần đầu AI gán 2 BE; bảng tải theo người cho thấy Sprint 3–4 vượt xa năng lực (40 SWP so với 24) | Script in tải theo người × sprint | Đổi giả định thành 3 BE, cân tải bằng thuật toán, cập nhật 59 issue; vẫn còn 2 chỗ ⚠ ghi vào rủi ro |
| Sprint 2–3 quá tải so với capacity ban đầu | Script in tổng SWP/sprint | Dời issue sang sprint khác, thêm Sprint 7 |
| Tạo issue lỗi giữa chừng do mạng, nhưng lệnh vẫn báo thành công vì bị `tail` che mã lỗi | Lệnh làm mới issue báo "không có issue #58" | Cho script chạy lại được (bỏ qua issue đã tạo); từ đó không dùng pipe che mã thoát |
| Số issue (#) trong PREMISE do AI gõ tay bị sai | Đối chiếu với dữ liệu sinh | Thay bằng số từ dữ liệu; nhắc ở cuối PREMISE |
| Lý do "BE quá tải ở Sprint 1" trong progress-report không đúng với số liệu | Đọc lại số liệu (29 so với 42) | Bỏ lý do đó, thay bằng onboarding giả lập |
| Sprint 2 sau khi chuyển việc vẫn vượt capacity (61/54) | Tính lại | Đề xuất dời 14 SWP để còn 52/54 |

**Con người tham gia:** hiện mới ở khâu giao đề và chọn mặc định (dùng skill có sẵn, đặt cột LAB-1 là "không có dữ liệu", repo mới). **[CẦN NGƯỜI]** Bạn đã review phần nào (gợi ý: điểm Scope/Complexity của vài issue ở `estimate.md`, cách tách 完納奨励金, bảng rủi ro) và sửa gì?

Kiểm tra truy cập công khai (không token): xem mục 3.

## 3. Điểm đặc biệt, tự đánh giá, hạn chế

**Tin là hiệu quả**
- Một nguồn dữ liệu sinh mọi thứ nên Project, estimate, burndown và báo cáo luôn khớp.
- Kiểm tra bằng script (tải theo người, tổng sprint, issue > 8 SWP) bắt được lỗi mà đọc bằng mắt dễ bỏ sót.
- Tách 完納奨励金 thành các issue theo từng biến, mỗi issue có tiêu chí nhận kiểm tra được.

**Chưa tốt / cần cải thiện khi làm thật**
- **Skill SWP là tự viết**, không phải skill của khóa; Scope/Complexity là phán đoán chưa được đội dev hiệu chỉnh. Nếu có dữ liệu vận tốc thật, phải đổi bảng giờ.
- **Sprint 1 là mô phỏng**: số liệu burndown do chính tôi đặt trong dữ liệu, nên chỉ minh họa định dạng báo cáo, không chứng minh năng suất.
- **Cột "so với LAB-1" trống** vì không có số liệu LAB-1.
- **Chưa mở bằng cửa sổ ẩn danh**, chỉ kiểm bằng curl không token. Chưa bật GitHub Pages nên báo cáo HTML phải tải về mở.
- Một số cột trên Project là văn bản (người phụ trách giả định) chứ không phải assignee thật.
- Không đủ thời gian/token để cho người thứ hai chấm độc lập vài issue mẫu rồi so với điểm skill; đây là bước đáng làm nhất nếu làm thật.
- **[CẦN NGƯỜI]** Phần bạn tự tin vào cách dùng AI ở bài này, và phần bạn thấy chưa tốt.

## Kết quả kiểm tra truy cập công khai (2026-11-27, curl không token)

| URL | HTTP |
|---|---|
| https://github.com/dantlt-3684/product-a-backlog | 200 |
| https://github.com/users/dantlt-3684/projects/1 | 200 |
| raw.githubusercontent.com/…/main/progress-report.md | 200 |

Project có 68 mục (9 epic + 59 issue), trường Status, Iteration, Epic, Cấp, SWP đã review, Giờ ước lượng, Scope, Complexity, Người phụ trách giả định đã được gán (kiểm bằng `gh project item-list`).
