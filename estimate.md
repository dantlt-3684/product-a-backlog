# Estimate

Báo cáo HTML của skill chấm SWP: [swp-report/index.html](swp-report/index.html)
*(Skill là **tự viết** – `skills/swp-score/` – vì skill chấm SWP của khóa không có trong môi trường làm bài; xem AI-report.md.)*

## 1. Issue mẫu skill chọn để kiểm

| Issue | Skill chấm (Scope × Complexity → SWP) | Chốt | Lý do |
|---|---|---|---|
| #10 B-01 | 2 × 3 = 6 → 5 SWP | giữ nguyên | Một util + thay vài chỗ gọi; đã có thiết kế rõ (D-02) |
| #22 C-04 | 3 × 4 = 12 → 8 SWP | giữ nguyên | Sửa hàm SQL trung tâm, nhiều nhánh theo loại và điều kiện; cần test nhiều tổ hợp |
| #27 L-02 | 3 × 3 = 9 → 8 SWP | 5 (đổi) | Ghi movement nằm cùng hàm confirm_trade đã có khóa dòng; không cần thiết kế concurrency mới |
| #43 K-04 | 3 × 3 = 9 → 8 SWP | 5 (đổi) | Tái dùng luồng phiếu điều chỉnh và cơ chế tách quyền sẵn có |
| #52 R-06 | 2 × 4 = 8 → 8 SWP | giữ nguyên | Ít logic nhưng nhạy cảm: sai một vector C.3 là sai tiền; kiểm tra kỹ |
| #55 R-09 | 3 × 4 = 12 → 8 SWP | giữ nguyên | Giữ nguyên: số ca biên nhiều, kỳ vọng phải được khách xác nhận (R-11) nên dễ làm lại |
| #38 D-04 | 3 × 4 = 12 → 8 SWP | giữ nguyên | IndexedDB + UX mất mạng trên tablet ướt/găng tay; ẩn số kiểm thử thiết bị |
| #16 B-07 | 2 × 3 = 6 → 5 SWP | giữ nguyên | Quy tắc làm tròn nhỏ nhưng chặn bởi khách; ước lượng không gồm thời gian chờ |

Hai issue đổi so với điểm skill chấm (L-02, K-04, đều giảm); R-09 giữ nguyên kèm giải thích. **[CẦN NGƯỜI]** xác nhận các điểm này vì đội dev thật chưa review.

## 2. Cách quy ra giờ

- **Cách chọn:** quy ước đổi SWP ra giờ bằng **bảng cố định**, không ước giờ riêng từng issue.
- **Vì sao:** ước trực tiếp dễ lệch giữa các issue tương tự; một bảng giữ nhất quán và cho phép hiệu chỉnh một chỗ khi có dữ liệu vận tốc thật.
- **Quy tắc:** áp dụng cho **mọi issue lá**, không hệ số riêng, không buffer ẩn. Rủi ro/chờ khách được xử lý ở progress-report (rủi ro), không cộng vào giờ. Test của 完納奨励金 là issue riêng (R-09) chứ không cộng thêm giờ.

| SWP | Giờ |
|---|---|
| 1 | 3 |
| 2 | 6 |
| 3 | 10 |
| 5 | 16 |
| 8 | 26 |
| 13 | 42 |

Ghi chú: 1 SWP ≈ 3,2 giờ. Nếu đội thật có vận tốc khác, chỉ cần đổi bảng này.

## 3. Tổng theo epic

| Epic | Số issue lá | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #1 — Nền tảng: ngày nghiệp vụ JST, khóa sổ, chỉ mục | 7 | 24 | 78 |  |
| #2 — Đối tác & căn cứ tham gia (許可/承認) | 7 | 40 | 130 | Phân nhánh 許可/承認 |
| #3 — Lô hàng & tồn khả dụng | 4 | 13 | 42 |  |
| #4 — Giao dịch (相対取引 / せり) | 5 | 27 | 88 | Phân nhánh 相対/せり |
| #5 — Giao nhận | 4 | 24 | 78 |  |
| #6 — Chốt sổ, điều chỉnh & xuất đối soát | 6 | 28 | 90 |  |
| #7 — 完納奨励金 – tiền thưởng thanh toán đủ hạn | 10 | 66 | 214 | Tách riêng, business logic nhiều biến |
| #8 — Bảo mật, phân quyền & audit | 7 | 38 | 124 |  |
| #9 — Thông báo, báo cáo & vận hành | 5 | 32 | 104 |  |
| **Tổng** | 55 | 292 | 948 | Chỉ tính issue lá, không tính rollup |

## 4. So với estimate LAB-1

| Phần | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| Toàn bộ backlog | Không có dữ liệu | 292 SWP / 948 giờ | — | Số liệu estimate LAB-1 không có trong phiên làm bài này. **[CẦN NGƯỜI]** điền cột LAB-1 theo bài LAB-1 và giải thích chênh |
