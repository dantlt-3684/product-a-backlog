---
name: swp-score
description: Chấm SWP (Scope × Complexity) cho backlog, quy ra giờ, sinh báo cáo HTML/markdown và đồng bộ GitHub Project. Skill tự viết cho bài tập LAB-5 (Product A).
---

# swp-score

Skill tự viết (không phải skill SWP chính thức của khóa).

## Cách chấm
- Mỗi issue lá có **Scope 1–5** (độ rộng thay đổi) và **Complexity 1–5** (độ khó logic/rủi ro).
- SWP = bucket(Scope × Complexity): ≤1→1, ≤2→2, ≤4→3, ≤6→5, ≤12→8, ≤20→13, còn lại 21.
- Issue lá tối đa 8 SWP; lớn hơn thì tách. Issue cha (rollup) = tổng con, không đếm hai lần.
- Giờ = bảng cố định (1→3, 2→6, 3→10, 5→16, 8→26), không hệ số riêng.
- Chỉnh điểm: chỉ qua `OVERRIDES` trong `backlog_data.py`, kèm lý do; báo cáo HTML đánh dấu mọi chỗ chỉnh.

## File
| File | Việc |
|---|---|
| `backlog_data.py` | Nguồn dữ liệu duy nhất: epic, issue, Scope/Complexity, sprint, trạng thái giả lập |
| `swp.py` | Chấm SWP, quy giờ, cân tải BE; chạy trực tiếp để in kiểm tra |
| `docs_tables.py`, `docs_build.py` | Sinh `task-breakdown.md`, `estimate.md`, `progress-report.md` |
| `report_html.py` | Sinh `swp-report/index.html` và `burndown.svg` |
| `gh_sync.py`, `gh_project.py` | Tạo issue, sub-issue, GitHub Project và gán trường |

## Chạy
```bash
python -I -X utf8 skills/swp-score/swp.py          # kiểm tra tổng, tải sprint
python -I -X utf8 skills/swp-score/docs_build.py   # sinh 3 file markdown
python -I -X utf8 skills/swp-score/report_html.py  # sinh báo cáo HTML
```
Đồng bộ GitHub cần `gh` đã đăng nhập (`gh_sync.py issues|link|refresh`, `gh_project.py create|items|values|close`).
