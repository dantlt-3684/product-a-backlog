# Task breakdown – Product A (từ LAB-4)

## 1. Nguyên tắc chia task

- **Độ hạt:** issue lá tối đa **8 SWP (≈ 26 giờ, khoảng 3 ngày một người)**. Lớn hơn thì tách. Mỗi issue lá có một người làm, một pull request, một tiêu chí nhận kiểm tra được.
- **Khi nào tách sub-issue:** khi một việc có hai phần giao được độc lập (ví dụ schema và script chuyển dữ liệu), hoặc cần hai người khác vai trò (BE và QA). Issue cha chỉ là rollup, không có Scope/Complexity riêng, tổng SWP của cha = tổng con và **không đếm hai lần**.
- **Không chia:** quyết định kiến trúc (ADR) và tài liệu đã đủ; những việc dưới 1 SWP gộp vào issue gần nhất.
- **Định nghĩa xong (DoD):** (1) code + test tự động xanh; (2) migration có đường lùi; (3) quyền theo vai trò và audit đúng spec; (4) spec/ADR cập nhật nếu hành vi đổi; (5) review của một người khác; (6) tiêu chí nhận trong issue được kiểm.
- **Cách dùng Project:** *Epic* (issue có nhãn `epic`) → *issue* → *sub-issue* bằng tính năng sub-issue của GitHub. Mỗi mục có các trường: Status, Iteration, Epic, Cấp, SWP đã review, Giờ ước lượng, Scope, Complexity, Người phụ trách giả định. Tổng SWP chỉ lấy **Cấp = Issue/Sub-issue lá**, bỏ qua dòng rollup.

## 2. Spec → issue

| Spec (LAB-4) | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| 01-business-rules §2.4 (ngày nghiệp vụ JST), D-02 | #1 — Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục | #10 B-01, #11 B-02 | Giờ phục vụ 02:00–10:00 là điều kiện vận hành, không có việc lập trình riêng |
| BR-CLOSE-01, D-15 | #1 — Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục | #12 B-03, #13 B-04, #14 B-05, #15 B-06 | — |
| D-12, SCR-04 F-04-08 (làm tròn tiền) | #1 — Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục | #16 B-07 | Quy tắc thật phải do khách chốt (xem GAP-7) |
| D-09 (chỉ mục), NFR-PERF-01 | #1 — Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục | #17 B-08 | Dữ liệu 7 năm chỉ mô phỏng, chưa có dữ liệu thật |
| 01-business-rules §2.1, ADR-008, SCR-02 | #2 — Đối tác & căn cứ tham gia (許可/承認) | #18 Q-01, #19 C-01, #20 C-02, #21 C-03, #22 C-04, #23 C-05, #24 C-06, #25 C-07 | Thêm bên mới (A-02-01) đã có ở prototype |
| SCR-03, D-03, D-04, BR-LOT-02 | #3 — Lô hàng & tồn khả dụng | #26 L-01, #27 L-02, #28 L-03, #29 L-04 | Phân hạng do người nhập đã có ở prototype |
| SCR-04, 01-business-rules §2.2, BR-PERM-01, ADR-003 | #4 — Giao dịch (相対取引 / せり) | #30 G-01, #31 G-02, #32 G-03, #33 G-04, #34 G-05 | confirm_trade đã có; chỉ bổ sung. Phần credential ở E2 (#22 C-04) |
| SCR-05, 02-state-machines §2.4, ADR-007 | #5 — Giao nhận | #35 D-01, #36 D-02, #37 D-03, #38 D-04, #39 D-05 | — |
| SCR-06, SCR-07, FORM-CORR-01, IF-ACC-01 | #6 — Chốt sổ, điều chỉnh & xuất đối soát | #40 K-01, #41 K-02, #42 K-03, #43 K-04, #44 K-05, #45 K-06 | Truyền tự động sang kế toán (API) chưa có issue: phương thức chưa chốt (ADR-007) |
| SCR-08, BR-INC-01, GOV-RULE-01, ADR-005, D-05…D-07 | #7 — 完納奨励金 – tiền thưởng thanh toán đủ hạn | #46 R-11, #47 R-01, #48 R-02, #49 R-03, #50 R-04, #51 R-05, #52 R-06, #53 R-07, #54 R-08, #55 R-09, #56 R-10 | Giữ công thức demo cho tới khi R-11 xong |
| SCR-00, SCR-09, ADR-002/004/006, D-10 | #8 — Bảo mật, phân quyền & audit | #57 S-01, #58 S-02, #59 S-03, #60 S-04, #61 S-05, #62 S-06, #63 S-07 | — |
| SCR-01, BR-NOTIFY-01, KPI-04, NFR-PERF-02, NFR-AVL-03 | #9 — Thông báo, báo cáo & vận hành | #64 O-01, #65 O-02, #66 O-03, #67 O-04, #68 O-05 | 99,5% khả dụng và RTO/RPO là cấu hình hạ tầng: mới có runbook/diễn tập (O-05), chưa có issue cấu hình hạ tầng |
| ADR-001 (modular monolith) | — | — | Quyết định kiến trúc, không phát sinh việc |
| 08-lab5-handoff T-12 (CHECK kind↔basis, reopen_reason) | — | — | Bỏ khỏi backlog đợt này vì ưu tiên P2 (xem PREMISE.md, P-05) |

## 3. Hạng mục chịu ràng buộc đặc thù của đề (Product A)

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| 完納奨励金 (BR-INC-01, GOV-RULE-01) | #47 R-01, #48 R-02, #49 R-03, #50 R-04, #51 R-05, #52 R-06, #53 R-07, #54 R-08, #55 R-09, #56 R-10, #46 R-11 | Đề bắt buộc tách. Nhiều biến: phiên bản biểu phí theo ngày, hệ số 110/100, cắt JPY sau tính, không ân hạn, ngày JST, điều chỉnh sinh chênh lệch kỳ sau. Mỗi biến một issue có test riêng thay vì một task 'tính tiền thưởng' |
| Phân nhánh 許可 / 承認 (RFP 02-08, BR-PERM-01) | #22 C-04, #23 C-05, #24 C-06, #30 G-01, #18 Q-01 | Hai căn cứ có quy trình khác nhau (thẩm định, tái thẩm định); gộp sẽ che mất nhánh |
| せり: người nhập tay kết quả cuối (SCOPE-OUT-02) | #31 G-02 | Ràng buộc 'không suy luận ký hiệu' ảnh hưởng thiết kế form và validation |
| Ngày nghiệp vụ JST (giờ làm 02:00–10:00) | #10 B-01, #11 B-02 | Sai múi giờ làm sai mọi ngày khóa sổ và hiệu lực |
| Khóa sổ và tách quyền (BR-CLOSE-01, FORM-CORR-01) | #12 B-03, #13 B-04, #14 B-05, #15 B-06, #42 K-03, #43 K-04 | Ngày khóa không sửa trực tiếp; người đề nghị ≠ người duyệt |
| Con người giữ quyết định (CAP-HUMAN-01) | #29 L-04, #31 G-02, #39 D-05 | Hệ thống chỉ ghi/gợi ý; không tự quyết đánh giá chất lượng hay kết quả せり |

## 4. Chỗ hở hoặc mâu thuẫn của spec LAB-4 phát hiện khi break

| Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|
| GAP-1 · SCR-06 A-06-02 vs 02-state-machines §2.6 | Cần 'người duyệt thứ hai' khi mở khóa nhưng máy trạng thái chỉ có open/locked | Đã sửa thiết kế (PREMISE.md P-01); #43 K-04 |
| GAP-2 · ADR-005 vs 05-database-design D-07 | ADR nói rule_versions tổng quát, D-07 nói tổng quát khi có quy tắc thứ hai | Đã sửa thiết kế (PREMISE.md P-02) |
| GAP-3 · SCR-08 F-08-02 | 'Không lùi về quá khứ đã có kết quả đã chốt' nhưng kết quả khuyến khích chưa có khái niệm 'đã chốt' | Đã sửa thiết kế (PREMISE.md P-03) |
| GAP-4 · ADR-007 vs BR-CLOSE-01 | Hàng đợi offline đồng bộ sau khi ngày bị khóa sẽ ghi vào ngày đã khóa | Đã sửa thiết kế (PREMISE.md P-04); #39 D-05 |
| GAP-5 · 02-state-machines §2.4 (returned) | Không nói trả hàng có hoàn tồn khả dụng hay không | Giả định (PREMISE.md AS-04); tạo issue làm rõ #35 D-01 |
| GAP-6 · BR-INC-01 | 'Không ân hạn' nhưng không nói ngày đến hạn lấy từ đâu | Giả định (PREMISE.md AS-05); tạo issue làm rõ #46 R-11 |
| GAP-7 · SCR-04 F-04-08 | Quy tắc làm tròn thành tiền chưa chốt | Giả định (PREMISE.md AS-03); tạo issue làm rõ #16 B-07, #46 R-11 |
| GAP-8 · 08-lab5-handoff (T-12 P2) | Hai việc nhỏ (CHECK kind↔basis, ghi đè reopen_reason) chưa đủ giá trị | Để mở và bỏ khỏi backlog (PREMISE.md P-05): hậu quả thấp, audit vẫn giữ lịch sử |
| GAP-9 · 08-lab5-handoff (đội, capacity) | LAB-4 không nêu quy mô đội, không có giờ ước lượng | Giả định (PREMISE.md AS-01, AS-02) |
