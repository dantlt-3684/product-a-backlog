# Product A – Backlog, GitHub Project và báo cáo tiến độ (LAB-5)

**Mã học viên:** `<điền mã học viên>` · **Đề:** Product A (sàn/chợ thủy sản) · Bài tập huấn luyện, dữ liệu giả lập

## Tổng quan

- Backlog được break từ bộ **specs LAB-4** (nộp 2026-11-26; folder `specs/` của repo `product-a-prototype`). `PREMISE.md` **có thay đổi** so với LAB-4 (5 dòng spec sửa/bỏ, 6 giả định, 4 hướng chốt).
- **9 epic**, 59 issue (55 issue lá + 4 issue cha rollup), **292 SWP / 948 giờ**, 7 sprint dự kiến.
- **Sprint 1 đã chạy giả lập** (2026-11-30 → 2026-12-11): 24/40 SWP xong. Đây là mô phỏng, không có đội và việc thật.

## Link

| Mục | Link |
|---|---|
| Repo | https://github.com/dantlt-3684/product-a-backlog |
| GitHub Project | https://github.com/users/dantlt-3684/projects/1 |
| Báo cáo HTML chấm SWP | [swp-report/index.html](swp-report/index.html) (trong repo; xem bản đã render qua GitHub Pages nếu bật, hoặc tải về mở trên trình duyệt) |

Kiểm tra truy cập: repo và Project đã được gọi **không kèm token đăng nhập** (curl, kết quả ghi ở phần cuối AI-report.md). Chưa mở bằng cửa sổ ẩn danh thật: **[CẦN NGƯỜI]** làm và xác nhận.

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | File này |
| `PREMISE.md` | Backlog khác LAB-4 ở đâu: spec sửa/bỏ, giả định, hướng chốt |
| `task-breakdown.md` | Nguyên tắc chia, spec → issue, hạng mục đặc thù, chỗ hở của spec |
| `estimate.md` | SWP, cách quy giờ, tổng theo epic, so với LAB-1 |
| `progress-report.md` | Báo cáo Sprint 1 giả lập: trạng thái, burndown, rủi ro |
| `AI-report.md` | Cách dùng AI, review, điểm tốt/chưa tốt |
| `swp-report/` | Báo cáo HTML chấm SWP và `burndown.svg` |
| `skills/swp-score/` | Skill tự viết: dữ liệu backlog, chấm SWP, sinh báo cáo/tài liệu, đồng bộ GitHub |

## Spec → epic

| Spec (LAB-4) | Epic trên Project | Ghi chú |
|---|---|---|
| PREMISE.md (dòng P-01…P-05, AS-01…AS-06) | — | Thay đổi so với LAB-4 |
| 01-business-rules §2.4, D-02, BR-CLOSE-01, D-12, D-09 | #1 — Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục | Ràng buộc: giờ làm 02:00–10:00 JST, ngày khóa không sửa trực tiếp |
| 01-business-rules §2.1, ADR-008, SCR-02 | #2 — Đối tác & căn cứ tham gia (許可/承認) | Ràng buộc đặc thù: hai căn cứ khác nhau, không gộp |
| SCR-03, BR-LOT-02 | #3 — Lô hàng & tồn khả dụng | Phân hạng do người nhập |
| SCR-04, 01-business-rules §2.2 | #4 — Giao dịch (相対取引 / せり) | せり nhập tay kết quả cuối |
| SCR-05, 02-state-machines §2.4, ADR-007 | #5 — Giao nhận | Hàng đợi offline có điều kiện |
| SCR-06, SCR-07, IF-ACC-01 | #6 — Chốt sổ, điều chỉnh & xuất đối soát | Tách quyền đề nghị / duyệt |
| SCR-08, BR-INC-01, GOV-RULE-01, ADR-005 | #7 — 完納奨励金 – tiền thưởng thanh toán đủ hạn | **Epic riêng**, business logic nhiều biến |
| SCR-00, SCR-09, ADR-002/004/006 | #8 — Bảo mật, phân quyền & audit | MFA, audit không sửa được |
| SCR-01, BR-NOTIFY-01, KPI-04, NFR-PERF-02 | #9 — Thông báo, báo cáo & vận hành | Báo cáo ngày trước 11:00 JST |

## Ghi chú về dữ liệu

Chỉ có nội dung tự viết. Không chép RFP (chỉ dẫn chiếu mã yêu cầu như BR-INC-01), không dữ liệu thật, không khóa bí mật. Tài khoản/giá trị trong backlog là giả lập.
