"""Sinh task-breakdown.md, estimate.md, progress-report.md từ backlog. Chạy: python -I -X utf8 skills/swp-score/docs_build.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from backlog_data import EPICS, ITERATIONS  # noqa: E402
from docs_tables import (BY, LV, burndown_table, epic_ref, epic_totals, hours_table, md, person_load,  # noqa: E402
                         ref, sample_issues, status_table)
from swp import MAX_LEAF_SWP  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROJECT = "https://github.com/users/dantlt-3684/projects/1"


def spec_issue():
    rows = [
     ("01-business-rules §2.4 (ngày nghiệp vụ JST), D-02", "E1", ref("B-01", "B-02"), "Giờ phục vụ 02:00–10:00 là điều kiện vận hành, không có việc lập trình riêng"),
     ("BR-CLOSE-01, D-15", "E1", ref("B-03", "B-04", "B-05", "B-06"), "—"),
     ("D-12, SCR-04 F-04-08 (làm tròn tiền)", "E1", ref("B-07"), "Quy tắc thật phải do khách chốt (xem GAP-7)"),
     ("D-09 (chỉ mục), NFR-PERF-01", "E1", ref("B-08"), "Dữ liệu 7 năm chỉ mô phỏng, chưa có dữ liệu thật"),
     ("01-business-rules §2.1, ADR-008, SCR-02", "E2", ref("Q-01", "C-01", "C-02", "C-03", "C-04", "C-05", "C-06", "C-07"), "Thêm bên mới (A-02-01) đã có ở prototype"),
     ("SCR-03, D-03, D-04, BR-LOT-02", "E3", ref("L-01", "L-02", "L-03", "L-04"), "Phân hạng do người nhập đã có ở prototype"),
     ("SCR-04, 01-business-rules §2.2, BR-PERM-01, ADR-003", "E4", ref("G-01", "G-02", "G-03", "G-04", "G-05"), "confirm_trade đã có; chỉ bổ sung. Phần credential ở E2 (" + ref("C-04") + ")"),
     ("SCR-05, 02-state-machines §2.4, ADR-007", "E5", ref("D-01", "D-02", "D-03", "D-04", "D-05"), "—"),
     ("SCR-06, SCR-07, FORM-CORR-01, IF-ACC-01", "E6", ref("K-01", "K-02", "K-03", "K-04", "K-05", "K-06"), "Truyền tự động sang kế toán (API) chưa có issue: phương thức chưa chốt (ADR-007)"),
     ("SCR-08, BR-INC-01, GOV-RULE-01, ADR-005, D-05…D-07", "E7", ref("R-11", "R-01", "R-02", "R-03", "R-04", "R-05", "R-06", "R-07", "R-08", "R-09", "R-10"), "Giữ công thức demo cho tới khi R-11 xong"),
     ("SCR-00, SCR-09, ADR-002/004/006, D-10", "E8", ref("S-01", "S-02", "S-03", "S-04", "S-05", "S-06", "S-07"), "—"),
     ("SCR-01, BR-NOTIFY-01, KPI-04, NFR-PERF-02, NFR-AVL-03", "E9", ref("O-01", "O-02", "O-03", "O-04", "O-05"), "99,5% khả dụng và RTO/RPO là cấu hình hạ tầng: mới có runbook/diễn tập (O-05), chưa có issue cấu hình hạ tầng"),
     ("ADR-001 (modular monolith)", "—", "—", "Quyết định kiến trúc, không phát sinh việc"),
     ("08-lab5-handoff T-12 (CHECK kind↔basis, reopen_reason)", "—", "—", "Bỏ khỏi backlog đợt này vì ưu tiên P2 (xem PREMISE.md, P-05)"),
    ]
    return md(["Spec (LAB-4)", "Epic", "Issue / sub-issue", "Phần spec chưa thành issue và vì sao"],
              [(s, epic_ref(e) if e in EPICS else "—", i, n) for s, e, i, n in rows])


def special():
    rows = [
     ("完納奨励金 (BR-INC-01, GOV-RULE-01)", ref("R-01", "R-02", "R-03", "R-04", "R-05", "R-06", "R-07", "R-08", "R-09", "R-10", "R-11"),
      "Đề bắt buộc tách. Nhiều biến: phiên bản biểu phí theo ngày, hệ số 110/100, cắt JPY sau tính, không ân hạn, ngày JST, điều chỉnh sinh chênh lệch kỳ sau. Mỗi biến một issue có test riêng thay vì một task 'tính tiền thưởng'"),
     ("Phân nhánh 許可 / 承認 (RFP 02-08, BR-PERM-01)", ref("C-04", "C-05", "C-06", "G-01", "Q-01"), "Hai căn cứ có quy trình khác nhau (thẩm định, tái thẩm định); gộp sẽ che mất nhánh"),
     ("せり: người nhập tay kết quả cuối (SCOPE-OUT-02)", ref("G-02"), "Ràng buộc 'không suy luận ký hiệu' ảnh hưởng thiết kế form và validation"),
     ("Ngày nghiệp vụ JST (giờ làm 02:00–10:00)", ref("B-01", "B-02"), "Sai múi giờ làm sai mọi ngày khóa sổ và hiệu lực"),
     ("Khóa sổ và tách quyền (BR-CLOSE-01, FORM-CORR-01)", ref("B-03", "B-04", "B-05", "B-06", "K-03", "K-04"), "Ngày khóa không sửa trực tiếp; người đề nghị ≠ người duyệt"),
     ("Con người giữ quyết định (CAP-HUMAN-01)", ref("L-04", "G-02", "D-05"), "Hệ thống chỉ ghi/gợi ý; không tự quyết đánh giá chất lượng hay kết quả せり"),
    ]
    return md(["Ràng buộc", "Issue", "Vì sao tách riêng"], rows)


def gaps():
    rows = [
     ("SCR-06 A-06-02 vs 02-state-machines §2.6", "Cần 'người duyệt thứ hai' khi mở khóa nhưng máy trạng thái chỉ có open/locked", f"Đã sửa thiết kế (PREMISE.md P-01); {ref('K-04')}"),
     ("ADR-005 vs 05-database-design D-07", "ADR nói rule_versions tổng quát, D-07 nói tổng quát khi có quy tắc thứ hai", "Đã sửa thiết kế (PREMISE.md P-02)"),
     ("SCR-08 F-08-02", "'Không lùi về quá khứ đã có kết quả đã chốt' nhưng kết quả khuyến khích chưa có khái niệm 'đã chốt'", "Đã sửa thiết kế (PREMISE.md P-03)"),
     ("ADR-007 vs BR-CLOSE-01", "Hàng đợi offline đồng bộ sau khi ngày bị khóa sẽ ghi vào ngày đã khóa", f"Đã sửa thiết kế (PREMISE.md P-04); {ref('D-05')}"),
     ("02-state-machines §2.4 (returned)", "Không nói trả hàng có hoàn tồn khả dụng hay không", f"Giả định (PREMISE.md AS-04); tạo issue làm rõ {ref('D-01')}"),
     ("BR-INC-01", "'Không ân hạn' nhưng không nói ngày đến hạn lấy từ đâu", f"Giả định (PREMISE.md AS-05); tạo issue làm rõ {ref('R-11')}"),
     ("SCR-04 F-04-08", "Quy tắc làm tròn thành tiền chưa chốt", f"Giả định (PREMISE.md AS-03); tạo issue làm rõ {ref('B-07', 'R-11')}"),
     ("08-lab5-handoff (T-12 P2)", "Hai việc nhỏ (CHECK kind↔basis, ghi đè reopen_reason) chưa đủ giá trị", "Để mở và bỏ khỏi backlog (PREMISE.md P-05): hậu quả thấp, audit vẫn giữ lịch sử"),
     ("08-lab5-handoff (đội, capacity)", "LAB-4 không nêu quy mô đội, không có giờ ước lượng", "Giả định (PREMISE.md AS-01, AS-02)"),
    ]
    return md(["Spec", "Chỗ hở / mâu thuẫn", "Xử lý"], [(f"GAP-{i} · {a}", b, c) for i, (a, b, c) in enumerate(rows, 1)])


def write(name, text):
    (ROOT / name).write_text(text, encoding="utf-8")


def main():
    tb = f"""# Task breakdown – Product A (từ LAB-4)

## 1. Nguyên tắc chia task

- **Độ hạt:** issue lá tối đa **{MAX_LEAF_SWP} SWP (≈ 26 giờ, khoảng 3 ngày một người)**. Lớn hơn thì tách. Mỗi issue lá có một người làm, một pull request, một tiêu chí nhận kiểm tra được.
- **Khi nào tách sub-issue:** khi một việc có hai phần giao được độc lập (ví dụ schema và script chuyển dữ liệu), hoặc cần hai người khác vai trò (BE và QA). Issue cha chỉ là rollup, không có Scope/Complexity riêng, tổng SWP của cha = tổng con và **không đếm hai lần**.
- **Không chia:** quyết định kiến trúc (ADR) và tài liệu đã đủ; những việc dưới 1 SWP gộp vào issue gần nhất.
- **Định nghĩa xong (DoD):** (1) code + test tự động xanh; (2) migration có đường lùi; (3) quyền theo vai trò và audit đúng spec; (4) spec/ADR cập nhật nếu hành vi đổi; (5) review của một người khác; (6) tiêu chí nhận trong issue được kiểm.
- **Cách dùng Project:** *Epic* (issue có nhãn `epic`) → *issue* → *sub-issue* bằng tính năng sub-issue của GitHub. Mỗi mục có các trường: Status, Iteration, Epic, Cấp, SWP đã review, Giờ ước lượng, Scope, Complexity, Người phụ trách giả định. Tổng SWP chỉ lấy **Cấp = Issue/Sub-issue lá**, bỏ qua dòng rollup.

## 2. Spec → issue

${{SPEC_ISSUE}}
## 3. Hạng mục chịu ràng buộc đặc thù của đề (Product A)

${{SPECIAL}}
## 4. Chỗ hở hoặc mâu thuẫn của spec LAB-4 phát hiện khi break

${{GAPS}}"""
    tb = tb.replace("${SPEC_ISSUE}", spec_issue()).replace("${SPECIAL}", special()).replace("${GAPS}", gaps())
    write("task-breakdown.md", tb)

    es = f"""# Estimate

Báo cáo HTML của skill chấm SWP: [swp-report/index.html](swp-report/index.html)
*(Skill là **tự viết** – `skills/swp-score/` – vì skill chấm SWP của khóa không có trong môi trường làm bài; xem AI-report.md.)*

## 1. Issue mẫu skill chọn để kiểm

${{SAMPLES}}
Hai issue đổi so với điểm skill chấm ({', '.join(BY[k]['k'] for k in ('L-02', 'K-04'))}, đều giảm); R-09 giữ nguyên kèm giải thích. **[CẦN NGƯỜI]** xác nhận các điểm này vì đội dev thật chưa review.

## 2. Cách quy ra giờ

- **Cách chọn:** quy ước đổi SWP ra giờ bằng **bảng cố định**, không ước giờ riêng từng issue.
- **Vì sao:** ước trực tiếp dễ lệch giữa các issue tương tự; một bảng giữ nhất quán và cho phép hiệu chỉnh một chỗ khi có dữ liệu vận tốc thật.
- **Quy tắc:** áp dụng cho **mọi issue lá**, không hệ số riêng, không buffer ẩn. Rủi ro/chờ khách được xử lý ở progress-report (rủi ro), không cộng vào giờ. Test của 完納奨励金 là issue riêng (R-09) chứ không cộng thêm giờ.

${{HOURS}}
Ghi chú: 1 SWP ≈ 3,2 giờ. Nếu đội thật có vận tốc khác, chỉ cần đổi bảng này.

## 3. Tổng theo epic

${{EPICS}}
## 4. So với estimate LAB-1

| Phần | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| Toàn bộ backlog | Không có dữ liệu | {sum(d['swp'] for d in LV)} SWP / {sum(d['hours'] for d in LV)} giờ | — | Số liệu estimate LAB-1 không có trong phiên làm bài này. **[CẦN NGƯỜI]** điền cột LAB-1 theo bài LAB-1 và giải thích chênh |
"""
    es = es.replace("${SAMPLES}", sample_issues()).replace("${HOURS}", hours_table()).replace("${EPICS}", epic_totals())
    write("estimate.md", es)

    s1 = [d for d in LV if d["it"] == 1]
    plan = sum(d["swp"] for d in s1)
    done = sum(d["swp"] for d in s1 if d["sim"] == "done")
    carry = [d for d in s1 if d["sim"] != "done"]
    pr = f"""# Progress report – Sprint 1 (giả lập)

**Iteration:** Sprint 1 · **Khoảng thời gian giả lập:** {ITERATIONS[0][1]} → {ITERATIONS[0][2]} (10 ngày làm việc)

> **Đây là mô phỏng.** Không có đội và không có việc thật; trạng thái issue trên Project và số liệu bên dưới được dựng từ `backlog_data.py` để làm mẫu báo cáo gửi khách hàng. Không dùng làm số liệu năng suất thật.

## 1. Trạng thái

**Sprint 1** (kế hoạch {plan} SWP, hoàn thành {done} SWP = {done * 100 // plan}%):

${{S1}}
**Toàn backlog** (sau Sprint 1):

${{ALL}}
## 2. Burndown

![Burndown Sprint 1](swp-report/burndown.svg)

${{BURN}}
**Giải thích lệch kế hoạch:** thực tế đi chậm hơn đường lý tưởng từ ngày 1 và cuối sprint còn **{plan - done} SWP**. Ba nguyên nhân giả lập: (1) {BY['B-07']['k']} và {BY['R-11']['k']} **chờ khách** xác nhận làm tròn và công thức nên không thể xong; (2) onboarding và dựng môi trường chiếm khoảng 2 ngày đầu sprint; (3) {BY['C-03']['k']} dở dang vì dữ liệu `parties` cần đối chiếu thủ công. Các issue chưa xong ({', '.join(d['k'] for d in carry)}) chuyển sang Sprint 2.

**Tải theo người (SWP kế hoạch, ⚠ = vượt 14/người, PM 6):**

${{LOAD}}
## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| Khách chưa xác nhận công thức và làm tròn 完納奨励金 | {ref('R-11', 'B-07')} → chặn {ref('R-05', 'R-06', 'R-07')} | Bắt đầu Sprint 3 (R-05…R-09); lệch sẽ đẩy mốc UAT | Workshop với khách; nếu chưa xong, làm R-04/R-02/R-03 trước và đặt công thức sau cờ cấu hình | PM, chốt trước 2026-12-18 |
| Sprint 2 quá tải do chuyển {sum(d['swp'] for d in carry)} SWP từ Sprint 1 (50 + {sum(d['swp'] for d in carry)} so với capacity 54) | {ref('B-06', 'B-07', 'R-11', 'C-03')} | Mốc cuối Sprint 2 (confirm_trade kiểm credential) | Dời {ref('B-08', 'L-03', 'G-02', 'G-04', 'S-01')} (14 SWP) sang Sprint 7 (còn dư 35 SWP) trước planning để S2 còn 52/54 | PM, tại planning 2026-12-14 |
| Dữ liệu `parties` chuyển sang `party_credentials` không khớp | {ref('C-03')} → chặn {ref('C-04')} | Sprint 2 | Đối chiếu số dòng và hiệu lực; chạy thử trên bản sao | BE-2, trong 2 ngày đầu Sprint 2 |
| BE-1 vượt tải ở Sprint 3 (16/14) và FE-1 ở Sprint 5 (16/14) | {ref('R-04', 'R-05', 'D-04', 'R-10')} | Sprint 3 và Sprint 5 | Chuyển một issue sang BE-3 hoặc dời sang Sprint 7 | PM, planning của từng sprint |
| Hàng đợi offline phụ thuộc quy tắc đồng bộ sau khóa sổ (chưa xác nhận) | {ref('D-03', 'D-04', 'D-05')} | Sprint 5 | Spike 1 ngày ở Sprint 3; chuyển khi khách chưa chốt thì hoãn D-05 | FE-1 + BE, Sprint 3 |
| Ma trận 許可/承認 diễn giải sai | {ref('Q-01', 'C-04', 'C-05')} | Sprint 2–3 | Q-01 đã xong trong mô phỏng; nếu khách đổi ý, C-04/C-05 làm lại (~16 SWP) | PM, theo dõi mỗi sprint |
"""
    pr = pr.replace("${S1}", status_table(1, {"prog": "B-06, B-07, R-11, C-03 dở dang", "done": "Hoàn thành trong sprint"})) \
           .replace("${ALL}", status_table(None, {"todo": "Sprint 2–7"})) \
           .replace("${BURN}", burndown_table()).replace("${LOAD}", person_load())
    write("progress-report.md", pr)
    print("ok")


main()
