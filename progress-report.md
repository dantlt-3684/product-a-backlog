# Progress report – Sprint 1 (giả lập)

**Iteration:** Sprint 1 · **Khoảng thời gian giả lập:** 2026-11-30 → 2026-12-11 (10 ngày làm việc)

> **Đây là mô phỏng.** Không có đội và không có việc thật; trạng thái issue trên Project và số liệu bên dưới được dựng từ `backlog_data.py` để làm mẫu báo cáo gửi khách hàng. Không dùng làm số liệu năng suất thật.

## 1. Trạng thái

**Sprint 1** (kế hoạch 40 SWP, hoàn thành 24 SWP = 60%):

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 7 | 24 | Hoàn thành trong sprint |
| In Progress | 4 | 16 | B-06, B-07, R-11, C-03 dở dang |
| Todo | 0 | 0 |  |

**Toàn backlog** (sau Sprint 1):

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 7 | 24 |  |
| In Progress | 4 | 16 |  |
| Todo | 44 | 252 | Sprint 2–7 |

## 2. Burndown

![Burndown Sprint 1](swp-report/burndown.svg)

| Ngày làm việc | Lý tưởng (SWP còn lại) | Thực tế giả lập | Lệch |
|---|---|---|---|
| Ngày 1 | 36.0 | 40 | 4.0 |
| Ngày 2 | 32.0 | 40 | 8.0 |
| Ngày 3 | 28.0 | 35 | 7.0 |
| Ngày 4 | 24.0 | 30 | 6.0 |
| Ngày 5 | 20.0 | 30 | 10.0 |
| Ngày 6 | 16.0 | 27 | 11.0 |
| Ngày 7 | 12.0 | 24 | 12.0 |
| Ngày 8 | 8.0 | 19 | 11.0 |
| Ngày 9 | 4.0 | 16 | 12.0 |
| Ngày 10 | 0.0 | 16 | 16.0 |

**Giải thích lệch kế hoạch:** thực tế đi chậm hơn đường lý tưởng từ ngày 1 và cuối sprint còn **16 SWP**. Ba nguyên nhân giả lập: (1) B-07 và R-11 **chờ khách** xác nhận làm tròn và công thức nên không thể xong; (2) onboarding và dựng môi trường chiếm khoảng 2 ngày đầu sprint; (3) C-03 dở dang vì dữ liệu `parties` cần đối chiếu thủ công. Các issue chưa xong (B-06, B-07, C-03, R-11) chuyển sang Sprint 2.

**Tải theo người (SWP kế hoạch, ⚠ = vượt 14/người, PM 6):**

| Sprint | SWP kế hoạch | Capacity | BE-1 | BE-2 | BE-3 | FE-1 | QA-1 | PM |
|---|---|---|---|---|---|---|---|---|
| Sprint 1 | 40 | 54 | 10 | 11 | 8 | 0 | 5 | 6 |
| Sprint 2 | 50 | 54 | 11 | 10 | 10 | 6 | 13 | 0 |
| Sprint 3 | 40 | 54 | 16 ⚠ | 8 | 8 | 8 | 0 | 0 |
| Sprint 4 | 53 | 54 | 13 | 13 | 13 | 6 | 8 | 0 |
| Sprint 5 | 40 | 54 | 8 | 8 | 8 | 16 ⚠ | 0 | 0 |
| Sprint 6 | 50 | 54 | 8 | 8 | 8 | 13 | 8 | 5 |
| Sprint 7 | 19 | 54 | 5 | 2 | 0 | 12 | 0 | 0 |

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| Khách chưa xác nhận công thức và làm tròn 完納奨励金 | #46 R-11, #16 B-07 → chặn #51 R-05, #52 R-06, #53 R-07 | Bắt đầu Sprint 3 (R-05…R-09); lệch sẽ đẩy mốc UAT | Workshop với khách; nếu chưa xong, làm R-04/R-02/R-03 trước và đặt công thức sau cờ cấu hình | PM, chốt trước 2026-12-18 |
| Sprint 2 quá tải do chuyển 16 SWP từ Sprint 1 (50 + 16 so với capacity 54) | #15 B-06, #16 B-07, #46 R-11, #21 C-03 | Mốc cuối Sprint 2 (confirm_trade kiểm credential) | Dời #17 B-08, #28 L-03, #31 G-02, #33 G-04, #57 S-01 (14 SWP) sang Sprint 7 (còn dư 35 SWP) trước planning để S2 còn 52/54 | PM, tại planning 2026-12-14 |
| Dữ liệu `parties` chuyển sang `party_credentials` không khớp | #21 C-03 → chặn #22 C-04 | Sprint 2 | Đối chiếu số dòng và hiệu lực; chạy thử trên bản sao | BE-2, trong 2 ngày đầu Sprint 2 |
| BE-1 vượt tải ở Sprint 3 (16/14) và FE-1 ở Sprint 5 (16/14) | #50 R-04, #51 R-05, #38 D-04, #56 R-10 | Sprint 3 và Sprint 5 | Chuyển một issue sang BE-3 hoặc dời sang Sprint 7 | PM, planning của từng sprint |
| Hàng đợi offline phụ thuộc quy tắc đồng bộ sau khóa sổ (chưa xác nhận) | #37 D-03, #38 D-04, #39 D-05 | Sprint 5 | Spike 1 ngày ở Sprint 3; chuyển khi khách chưa chốt thì hoãn D-05 | FE-1 + BE, Sprint 3 |
| Ma trận 許可/承認 diễn giải sai | #18 Q-01, #22 C-04, #23 C-05 | Sprint 2–3 | Q-01 đã xong trong mô phỏng; nếu khách đổi ý, C-04/C-05 làm lại (~16 SWP) | PM, theo dõi mỗi sprint |
