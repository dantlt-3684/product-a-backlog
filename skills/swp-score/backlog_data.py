"""Nguồn dữ liệu duy nhất của backlog LAB-5 (Product A). Mọi file .md / báo cáo HTML / Project đều sinh từ đây.
Mỗi issue: (key, epic, parent, title, spec, scope, complexity, iteration, who, sim, day, tags, acceptance)
sim: done | prog | todo   (trạng thái trong sprint giả lập S1);  day: ngày làm việc hoàn thành trong S1 (1–10)
tags: JP = phân nhánh nghiệp vụ đặc thù Nhật; RULE = business logic nhiều biến (完納奨励金); ASK = cần khách xác nhận."""

EPICS = {
 "E1": "Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục",
 "E2": "Đối tác & căn cứ tham gia (許可/承認)",
 "E3": "Lô hàng & tồn khả dụng",
 "E4": "Giao dịch (相対取引 / せり)",
 "E5": "Giao nhận",
 "E6": "Chốt sổ, điều chỉnh & xuất đối soát",
 "E7": "完納奨励金 – tiền thưởng thanh toán đủ hạn",
 "E8": "Bảo mật, phân quyền & audit",
 "E9": "Thông báo, báo cáo & vận hành",
}

ITERATIONS = [  # (tên, bắt đầu, kết thúc)
 ("Sprint 1", "2026-11-30", "2026-12-11"), ("Sprint 2", "2026-12-14", "2026-12-25"),
 ("Sprint 3", "2026-12-28", "2027-01-08"), ("Sprint 4", "2027-01-11", "2027-01-22"),
 ("Sprint 5", "2027-01-25", "2027-02-05"), ("Sprint 6", "2027-02-08", "2027-02-19"),
 ("Sprint 7", "2027-02-22", "2027-03-05"),
]
CAPACITY = 54  # SWP / sprint (giả định: 3 BE, 1 FE, 1 QA, 1 PM bán thời gian; 14 SWP/người, PM 6)

I = [
 # E1
 ("B-01", "E1", None, "Tính business_date theo JST ở server, thay toISOString()", "D-02, 01-business-rules §2.4", 2, 3, 1, "BE-1", "done", 3, "", "Không còn new Date().toISOString() cho ngày nghiệp vụ; API trả ngày JST"),
 ("B-02", "E1", "B-01", "Test múi giờ: UTC 17:00–23:59 ↔ JST 02:00–08:59", "D-02", 1, 2, 1, "QA-1", "done", 4, "", "Test chạy xanh với mốc 02:00 và 08:59 JST"),
 ("B-03", "E1", None, "Chặn ghi trên ngày đã khóa (BR-CLOSE-01)", "D-15, SCR-03/05", 0, 0, 1, "BE-1", "prog", 0, "", "Rollup của 3 sub-issue"),
 ("B-04", "E1", "B-03", "Lô và đánh giá lô kiểm khóa sổ", "D-15, SCR-03", 2, 2, 1, "BE-1", "done", 6, "", "Ghi lô/đánh giá ngày đã khóa trả 409 BR-CLOSE-01"),
 ("B-05", "E1", "B-03", "Giao nhận kiểm khóa sổ", "D-15, SCR-05", 2, 2, 1, "BE-1", "done", 7, "", "Xác nhận giao nhận ngày đã khóa trả 409"),
 ("B-06", "E1", "B-03", "Test 409 BR-CLOSE-01 cho mọi route ghi", "D-15", 2, 2, 1, "QA-1", "prog", 0, "", "Bảng route × kết quả; tất cả xanh"),
 ("B-07", "E1", None, "Quy tắc làm tròn thành tiền tường minh", "D-12, SCR-04 F-04-08", 2, 3, 1, "BE-2", "prog", 0, "ASK", "Test 0,33 kg × 1.001 theo quy tắc khách chốt"),
 ("B-08", "E1", None, "Chỉ mục DB + đo p95 tìm kiếm", "D-09, NFR-PERF-01", 2, 2, 2, "BE-2", "todo", 0, "", "p95 ≤ 2 giây trên dữ liệu mô phỏng 7 năm"),
 # E2
 ("Q-01", "E2", None, "Làm rõ ma trận 許可/承認/登録 và người thẩm định với khách", "PREMISE LAB-4 A-03, A-04", 1, 3, 1, "PM", "done", 4, "ASK", "Khách xác nhận bằng văn bản; cập nhật 01-business-rules §2.1"),
 ("C-01", "E2", None, "Tạo party_credentials và chuyển dữ liệu", "ADR-008, D-01", 0, 0, 1, "BE-2", "prog", 0, "JP", "Rollup của 2 sub-issue"),
 ("C-02", "E2", "C-01", "Schema party_credentials + CHECK + chỉ mục", "ADR-008", 2, 3, 1, "BE-2", "done", 8, "JP", "Migration chạy được; ràng buộc type/status/valid_*"),
 ("C-03", "E2", "C-01", "Script chuyển dữ liệu từ parties và đối chiếu", "ADR-008, D-01", 2, 3, 1, "BE-2", "prog", 0, "JP", "Số dòng và hiệu lực trước/sau khớp"),
 ("C-04", "E2", None, "confirm_trade kiểm credential đúng loại và conditions", "BR-PERM-01, ADR-008, SCR-04", 3, 4, 2, "BE-1", "todo", 0, "JP", "仲卸 cần 許可 active; 売買参加者 cần 承認; sai loại bị chặn"),
 ("C-05", "E2", None, "API thẩm định/tái thẩm định 許可", "02-state-machines §2.2, SCR-02 A-02-04/05", 3, 4, 3, "BE-2", "todo", 0, "JP", "pending_review → active; gỡ tạm dừng 許可 phải qua pending_review; người duyệt ≠ người đề xuất"),
 ("C-06", "E2", None, "UI SCR-02: trạng thái credential, thẩm định, tạm dừng/gỡ theo loại", "SCR-02", 3, 3, 3, "FE-1", "todo", 0, "JP", "Nút theo vai trò; S1–S5 hiển thị đúng"),
 ("C-07", "E2", None, "Cảnh báo credential sắp hết hạn (≤ 30 ngày)", "SCR-02 S5", 2, 2, 7, "FE-1", "todo", 0, "", "Badge cam; danh sách lọc được"),
 # E3
 ("L-01", "E3", None, "Cột lots.status và chuyển trạng thái", "D-03, 02-state-machines §2.1", 2, 2, 1, "BE-1", "done", 9, "", "received → evaluated → trading → sold_out theo máy trạng thái"),
 ("L-02", "E3", None, "lot_stock_movements, ghi trong confirm_trade", "BR-LOT-02, D-04", 3, 3, 2, "BE-1", "todo", 0, "", "Mỗi thay đổi tồn có một dòng movement; tổng khớp available_qty"),
 ("L-03", "E3", None, "Mã lô sinh bằng sequence thay COUNT", "SCR-03 (khác prototype)", 1, 2, 2, "BE-2", "todo", 0, "", "Tạo đồng thời 2 lô không trùng mã"),
 ("L-04", "E3", None, "UI SCR-03: validation field và trạng thái S1–S4", "SCR-03", 2, 2, 4, "FE-1", "todo", 0, "", "Số lượng ≤ 100.000, tối đa 2 số lẻ; khóa form khi ngày đã khóa"),
 # E4
 ("G-01", "E4", None, "Danh sách bên mua lọc theo hiệu lực và lý do loại trừ", "SCR-04 F-04-03, BR-PERM-01", 2, 3, 6, "FE-1", "todo", 0, "JP", "Bên hết hạn/tạm dừng bị loại kèm lý do khi hover"),
 ("G-02", "E4", None, "Nhập kết quả せり: mã phiên S-YYMMDD, chỉ kết quả cuối", "SCR-04 F-04-07, SCOPE-OUT-02", 2, 2, 2, "FE-1", "todo", 0, "JP", "Mã phiên đúng mẫu; không có ô nhập ký hiệu tự do"),
 ("G-03", "E4", None, "Hủy giao dịch qua phiếu điều chỉnh (cancelled)", "02-state-machines §2.3", 3, 3, 6, "BE-1", "todo", 0, "", "Hủy hoàn lại tồn và giao nhận; audit trước/sau"),
 ("G-04", "E4", None, "UI SCR-04: thành tiền hiển thị trước, trạng thái S1–S5, chống bấm đúp", "SCR-04", 2, 2, 2, "FE-1", "todo", 0, "", "Nút khóa khi đang xử lý; S4 dẫn tới phiếu điều chỉnh"),
 ("G-05", "E4", None, "Test hồi quy confirm_trade (BR-PERM/LOT/CLOSE, 2 request đồng thời)", "ADR-003", 3, 3, 2, "QA-1", "todo", 0, "", "Hai request cùng lô không bán vượt tồn"),
 # E5
 ("D-01", "E5", None, "Trạng thái returned và điều chỉnh tồn khi trả hàng", "02-state-machines §2.4, SCR-05 A-05-02", 2, 3, 7, "BE-2", "todo", 0, "ASK", "exception → returned; quy tắc hoàn tồn theo khách"),
 ("D-02", "E5", None, "UI SCR-05: trạng thái S1–S4, hiển thị người và giờ xác nhận", "SCR-05", 2, 2, 4, "FE-1", "todo", 0, "", "Hoàn tất khóa chỉnh sửa; ngoại lệ hiện lý do"),
 ("D-03", "E5", None, "Hàng đợi cục bộ xác nhận giao nhận khi mất mạng", "ADR-007, PREMISE LAB-4 A-07", 0, 0, 5, "FE-1", "todo", 0, "", "Rollup của 2 sub-issue"),
 ("D-04", "E5", "D-03", "Hàng đợi IndexedDB và hiển thị 'Chờ đồng bộ'", "ADR-007", 3, 4, 5, "FE-1", "todo", 0, "", "Mất mạng 5 phút không mất thao tác"),
 ("D-05", "E5", "D-03", "Đồng bộ lại, cảnh báo lệch/trùng, xử lý khi ngày đã khóa", "ADR-007, BR-CLOSE-01", 3, 4, 5, "BE-2", "todo", 0, "ASK", "Đồng bộ sau khóa sổ tạo phiếu điều chỉnh, không ghi đè"),
 # E6
 ("K-01", "E6", None, "Bằng chứng đính kèm: Storage và bảng attachments", "D-11, SCR-07 F-07-05", 3, 3, 3, "BE-2", "todo", 0, "", "Tệp ≤ 5 MB PDF/JPG/PNG; liên kết với phiếu"),
 ("K-02", "E6", None, "UI SCR-07: tải bằng chứng và validation", "SCR-07", 2, 3, 6, "FE-1", "todo", 0, "", "Bắt buộc khi ảnh hưởng giao nhận/quyết toán"),
 ("K-03", "E6", None, "Chặn gửi trùng phiếu pending cho cùng giao dịch", "SCR-07 F-07-01", 1, 2, 7, "BE-2", "todo", 0, "", "Gửi lần 2 trả lỗi rõ"),
 ("K-04", "E6", None, "Mở khóa sổ cần người duyệt thứ hai", "SCR-06 A-06-02, 02-state-machines §2.6", 3, 3, 4, "BE-1", "todo", 0, "ASK", "Cần thêm trạng thái reopen_pending; người duyệt ≠ người đề nghị"),
 ("K-05", "E6", None, "UI SCR-06: lý do không chốt được, dòng bị giữ, trạng thái", "SCR-06", 2, 2, 6, "FE-1", "todo", 0, "", "S1–S4 hiển thị đúng"),
 ("K-06", "E6", None, "Xuất CSV đối soát theo IF-ACC-01 (thuế theo khách chốt)", "SCR-06 A-06-03, PREMISE LAB-4 A-06", 2, 3, 4, "BE-1", "todo", 0, "ASK", "Cột đúng IF-ACC-01; thuế theo quy tắc đã xác nhận"),
 # E7  (tách riêng, business logic nhiều biến)
 ("R-11", "E7", None, "Workshop xác nhận công thức, làm tròn, vector kiểm thử với khách", "PREMISE LAB-4 A-05, Appendix C.3", 1, 3, 1, "PM", "prog", 0, "ASK RULE", "Văn bản xác nhận công thức + bộ ví dụ biên"),
 ("R-01", "E7", None, "Mô hình dữ liệu khuyến khích", "D-05, D-06", 0, 0, 2, "BE-2", "todo", 0, "RULE", "Rollup của 2 sub-issue"),
 ("R-02", "E7", "R-01", "Bảng trade_payments: ngày đến hạn, ngày trả, JST, không ân hạn", "BR-INC-01, D-05", 2, 3, 2, "BE-2", "todo", 0, "RULE", "on_time suy ra từ ngày; không còn boolean tay"),
 ("R-03", "E7", "R-01", "Bảng incentive_results và incentive_adjustments", "BR-INC-01, D-06", 2, 3, 2, "BE-2", "todo", 0, "RULE", "Kết quả lưu theo kỳ; liên kết phiên bản quy tắc"),
 ("R-04", "E7", None, "Phiên bản biểu phí: hiệu lực theo ngày, ≤ 4 lần/năm, không lùi", "ADR-005, GOV-RULE-01, D-07", 3, 3, 3, "BE-1", "todo", 0, "RULE", "Chọn bản approved lớn nhất ≤ business_date; vượt 4 bản bị chặn"),
 ("R-05", "E7", None, "Hàm calc_incentive lõi: chọn phiên bản theo ngày, tỷ lệ × số tiền", "BR-INC-01", 3, 4, 3, "BE-1", "todo", 0, "RULE", "Giao dịch đổi phiên bản giữa tháng tính đúng bản"),
 ("R-06", "E7", None, "Hệ số thuế 110/100 và cắt JPY sau tính, test vector C.3", "BR-INC-01, Appendix C.3", 2, 4, 4, "BE-1", "todo", 0, "RULE", "Mọi vector C.3 khớp; cắt sau nhân thuế"),
 ("R-07", "E7", None, "Điều chỉnh sinh chênh lệch ở kỳ sau", "BR-INC-01, 05-database-design D-06", 3, 4, 4, "BE-2", "todo", 0, "RULE", "Điều chỉnh giao dịch kỳ trước tạo delta kỳ kế; kỳ cũ giữ nguyên"),
 ("R-08", "E7", None, "Rollback phiên bản và tính lại kỳ cũ đúng", "ADR-005", 2, 3, 4, "BE-2", "todo", 0, "RULE", "Rollback không sửa lịch sử; tính lại ra cùng kết quả"),
 ("R-09", "E7", None, "Bộ test vector: ngày biên, ranh giới tháng, trả đúng ngày đến hạn, đổi bản", "Appendix C.3", 3, 4, 4, "QA-1", "todo", 0, "RULE", "≥ 20 ca; ca biên ghi rõ kỳ vọng"),
 ("R-10", "E7", None, "UI SCR-08: kết quả theo kỳ, chênh lệch, khóa form khi đủ 4 lần", "SCR-08", 3, 3, 5, "FE-1", "todo", 0, "RULE", "S1–S5 hiển thị đúng"),
 # E8
 ("S-01", "E8", None, "Trigger chặn UPDATE/DELETE audit_logs", "D-10, ADR-006", 2, 2, 2, "BE-2", "todo", 0, "", "UPDATE/DELETE audit bị từ chối"),
 ("S-02", "E8", None, "Chuyển thao tác nhạy cảm còn lại vào hàm SQL (audit atomic)", "ADR-006", 4, 3, 4, "BE-1", "todo", 0, "", "Lỗi giữa chừng không để lại thay đổi thiếu audit"),
 ("S-03", "E8", None, "Test tự động: mọi API route phải qua route()", "ADR-002", 2, 3, 2, "QA-1", "todo", 0, "", "CI fail nếu route không bọc"),
 ("S-04", "E8", None, "MFA TOTP cho sys_admin, rule_admin, settlement", "ADR-004, NFR-SEC-01", 3, 3, 5, "BE-2", "todo", 0, "", "Vai trò ở trên bắt buộc MFA"),
 ("S-05", "E8", None, "Session timeout, khóa tạm khi nhập sai, thu hồi phiên khi khóa", "ADR-004, NFR-SEC-03", 3, 3, 5, "BE-2", "todo", 0, "", "Idle 30 phút về /login; sai 5 lần khóa 15 phút"),
 ("S-06", "E8", None, "Lọc/tìm audit theo đối tượng, người, ngày", "SCR-09 A-09-03", 2, 2, 7, "FE-1", "todo", 0, "", "Lọc trả đúng bản ghi"),
 ("S-07", "E8", None, "UI SCR-00/SCR-09: trạng thái, lỗi, chặn tự khóa", "SCR-00, SCR-09", 2, 2, 7, "FE-1", "todo", 0, "", "S1–S5 SCR-00; S1–S4 SCR-09"),
 # E9
 ("O-01", "E9", None, "Outbox thông báo in-app/email, retry ≤ 3", "BR-NOTIFY-01, D-08", 3, 4, 6, "BE-1", "todo", 0, "", "Gửi lỗi 3 lần dừng và ghi trạng thái"),
 ("O-02", "E9", None, "Batch báo cáo ngày hoàn tất trước 11:00 JST", "KPI-04", 3, 3, 6, "BE-2", "todo", 0, "", "Báo cáo xong trước 11:00 JST với tải mô phỏng"),
 ("O-03", "E9", None, "Load test theo FIG-LOAD-01", "NFR-PERF-02", 3, 3, 6, "QA-1", "todo", 0, "", "60 đồng thời, 1.200 giao dịch/ngày, p95 ≤ 2 giây"),
 ("O-04", "E9", None, "Dashboard SCR-01: ngày JST, trạng thái S1–S4", "SCR-01", 2, 2, 7, "FE-1", "todo", 0, "", "Mặc định ngày JST; S4 có nút Thử lại"),
 ("O-05", "E9", None, "Runbook vận hành 02:00–10:00 và diễn tập restore", "NFR-AVL-03, ADR-001", 2, 3, 6, "PM", "todo", 0, "", "Runbook + một lần diễn tập có biên bản"),
]

# Chốt khác điểm của skill (người/AI review): key -> (swp_chốt, lý do)
OVERRIDES = {
 "L-02": (5, "Ghi movement nằm cùng hàm confirm_trade đã có khóa dòng; không cần thiết kế concurrency mới"),
 "K-04": (5, "Tái dùng luồng phiếu điều chỉnh và cơ chế tách quyền sẵn có"),
 "R-09": (8, "Giữ nguyên: số ca biên nhiều, kỳ vọng phải được khách xác nhận (R-11) nên dễ làm lại"),
}
