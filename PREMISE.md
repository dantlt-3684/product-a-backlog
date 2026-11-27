# PREMISE – Backlog khác bản LAB-4 ở đâu

## 1. Spec thêm/bỏ/sửa so với LAB-4

| Spec (mã/file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|
| P-01 · 02-state-machines §2.6, SCR-06 A-06-02 | Sửa | Ngày nghiệp vụ chỉ `open ↔ locked` → thêm `reopen_pending` (mở khóa cần người duyệt thứ hai) | SCR-06 yêu cầu "người duyệt thứ hai" nhưng máy trạng thái không có chỗ cho bước đó; lộ ra khi break K-04 (GAP-1) | #43 K-04 |
| P-02 · ADR-005 vs 05-database-design D-07 | Sửa | `rule_versions` tổng quát → mở rộng `incentive_rates` (thêm cột hiệu lực, trạng thái); tổng quát hóa khi có quy tắc thứ hai | ADR-005 và D-07 mâu thuẫn nhau; hiện chỉ có một loại quy tắc nên làm tổng quát là thừa (YAGNI) (GAP-2) | #50 R-04 |
| P-03 · SCR-08 F-08-02 | Sửa | "Không lùi về quá khứ đã có kết quả đã chốt" → định nghĩa: `effective_from` không được ≤ ngày cuối của kỳ có `incentive_results` đã khóa; thêm cột `period_locked` | "Đã chốt" chưa có nghĩa cho kết quả khuyến khích (GAP-3) | #49 R-03, #50 R-04 |
| P-04 · ADR-007, BR-CLOSE-01 | Sửa | Đồng bộ hàng đợi offline ghi thẳng → nếu ngày đã khóa thì tự tạo **phiếu điều chỉnh** chờ duyệt, không ghi đè | Hàng đợi đồng bộ sau khi sổ khóa sẽ vi phạm BR-CLOSE-01 (GAP-4) | #39 D-05 |
| P-05 · 08-lab5-handoff T-12 | Bỏ | Hai việc P2 (CHECK `kind`↔`basis`, không ghi đè `reopen_reason`) → không đưa vào backlog đợt này | Giá trị thấp, audit vẫn giữ lịch sử; ưu tiên P2 trong LAB-4 | — |

## 2. Giả định bổ sung

| Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng tới issue/estimate |
|---|---|---|
| AS-01 · Đội gồm 3 BE, 1 FE, 1 QA, 1 PM bán thời gian; 14 SWP/người/sprint (PM 6) → capacity 54 SWP | LAB-4 không nêu quy mô đội | Số sprint (7), bảng tải theo người, mọi cảnh báo quá tải |
| AS-02 · 1 SWP ≈ 3,2 giờ (bảng cố định trong estimate.md) | LAB-4 không có giờ; không có dữ liệu vận tốc | Toàn bộ cột giờ (948 giờ) |
| AS-03 · Làm tròn thành tiền: cắt xuống JPY từng dòng, tới khi khách xác nhận | D-12, SCR-04 F-04-08 chưa chốt quy tắc | #16 B-07 (có thể làm lại), R-06 |
| AS-04 · Trả hàng (`returned`) **không** tự hoàn tồn khả dụng | 02-state-machines §2.4 không nói | #35 D-01 |
| AS-05 · Ngày đến hạn thanh toán lấy từ biểu phí/hợp đồng (trường `due_date`), không suy từ ngày giao dịch | BR-INC-01 chỉ nói "không ân hạn" | #48 R-02, #46 R-11 |
| AS-06 · Khách cử người tham gia workshop trong Sprint 1 | Q-01, R-11 phụ thuộc phía khách | Mốc Sprint 2–3 |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Biểu phí/quy tắc | `rule_versions` tổng quát (ADR-005) hoặc `incentive_rates` (prototype) | Mở rộng `incentive_rates` (P-02) | Chỉ có một quy tắc; tránh làm thừa |
| Offline | PWA offline-first toàn bộ hoặc hàng đợi một thao tác (ADR-007) | Hàng đợi IndexedDB chỉ cho xác nhận giao nhận; đồng bộ sau khóa → phiếu điều chỉnh (P-04) | Giữ BR-LOT-02/BR-CLOSE-01 cần dữ liệu tức thời |
| Audit atomic | Hàm SQL hoặc trigger (ADR-006) | Hàm SQL cho thao tác nhạy cảm + trigger chặn sửa/xóa audit | Một transaction cho thao tác và audit |
| Thứ tự làm | Theo lát dọc (từng màn hình) hoặc theo tầng | **Theo tầng**: dữ liệu và quy tắc trước (Sprint 1–4), UI hoàn thiện sau (Sprint 4–7) | Sửa lỗi hành vi (JST, khóa sổ) và tách 完納奨励金 phải xong trước khi dựa UI vào |

> Số issue (#) tham chiếu repo này. Nếu issue bị tạo lại, cập nhật lại các số trên.
