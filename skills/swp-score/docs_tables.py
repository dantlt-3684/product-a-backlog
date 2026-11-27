"""Bảng Markdown sinh từ backlog (dùng bởi docs_build.py và report_html.py)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from backlog_data import CAPACITY, EPICS, ITERATIONS, OVERRIDES  # noqa: E402
from swp import HOURS, PERSON_CAP, leaves, load  # noqa: E402

ISS = load()
LV = leaves(ISS)
BY = {d["k"]: d for d in ISS}
S1_DAYS = 10


def md(head, rows):
    out = "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n"
    return out + "".join("| " + " | ".join(str(c) for c in r) + " |\n" for r in rows)


def ref(*keys):
    return ", ".join(f"#{BY[k]['num']} {k}" for k in keys)


def epic_ref(e):
    return f"#{list(EPICS).index(e) + 1} — {EPICS[e]}"


def epic_totals():
    rows = []
    for e, name in EPICS.items():
        k = [d for d in LV if d["epic"] == e]
        note = {"E7": "Tách riêng, business logic nhiều biến", "E2": "Phân nhánh 許可/承認", "E4": "Phân nhánh 相対/せり"}.get(e, "")
        rows.append((epic_ref(e), len(k), sum(d["swp"] for d in k), sum(d["hours"] for d in k), note))
    rows.append(("**Tổng**", len(LV), sum(d["swp"] for d in LV), sum(d["hours"] for d in LV), "Chỉ tính issue lá, không tính rollup"))
    return md(["Epic", "Số issue lá", "Tổng SWP", "Tổng giờ", "Ghi chú"], rows)


def status_table(scope_filter=None, note=None):
    lab = {"done": "Done", "prog": "In Progress", "todo": "Todo"}
    rows = []
    for s in ("done", "prog", "todo"):
        k = [d for d in LV if d["sim"] == s and (scope_filter is None or d["it"] == scope_filter)]
        rows.append((lab[s], len(k), sum(d["swp"] for d in k), (note or {}).get(s, "")))
    return md(["Trạng thái", "Số issue", "Tổng SWP", "Ghi chú"], rows)


def burndown():
    plan = sum(d["swp"] for d in LV if d["it"] == 1)
    rem, done = [], 0
    rows = []
    for day in range(1, S1_DAYS + 1):
        done += sum(d["swp"] for d in LV if d["it"] == 1 and d["sim"] == "done" and d["day"] == day)
        ideal = round(plan * (1 - day / S1_DAYS), 1)
        rem.append(plan - done)
        rows.append((f"Ngày {day}", ideal, plan - done, plan - done - ideal))
    return plan, rem, rows


def burndown_table():
    plan, rem, rows = burndown()
    return md(["Ngày làm việc", "Lý tưởng (SWP còn lại)", "Thực tế giả lập", "Lệch"], rows)


def burndown_svg():
    plan, rem, _ = burndown()
    W, H, L, B = 560, 280, 50, 40
    x = lambda i: L + (W - L - 20) * i / S1_DAYS  # noqa: E731
    y = lambda v: 20 + (H - B - 20) * (1 - v / plan)  # noqa: E731
    ideal = " ".join(f"{x(i):.1f},{y(plan * (1 - i / S1_DAYS)):.1f}" for i in range(S1_DAYS + 1))
    act = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate([plan] + rem))
    grid = "".join(f'<line x1="{L}" x2="{W - 20}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#ddd"/><text x="{L - 8}" y="{y(v) + 4:.1f}" font-size="11" text-anchor="end">{v}</text>' for v in range(0, plan + 1, 10))
    ticks = "".join(f'<text x="{x(i):.1f}" y="{H - 20}" font-size="11" text-anchor="middle">{i}</text>' for i in range(0, S1_DAYS + 1))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif"><rect width="{W}" height="{H}" fill="#fff"/>{grid}{ticks}'
            f'<polyline points="{ideal}" fill="none" stroke="#999" stroke-dasharray="5 4" stroke-width="2"/>'
            f'<polyline points="{act}" fill="none" stroke="#0b5c8a" stroke-width="2.5"/>'
            f'<text x="{L}" y="14" font-size="12">Burndown Sprint 1 (giả lập): SWP còn lại theo ngày làm việc</text>'
            f'<text x="{W - 170}" y="{H - 4}" font-size="11"><tspan fill="#999">- - lý tưởng</tspan>  <tspan fill="#0b5c8a">— thực tế (giả lập)</tspan></text></svg>')


def person_load():
    people = ["BE-1", "BE-2", "BE-3", "FE-1", "QA-1", "PM"]
    rows = []
    for i, (n, _, _) in enumerate(ITERATIONS, 1):
        cells = []
        for p in people:
            v = sum(d["swp"] for d in LV if d["it"] == i and d["who"] == p)
            cap = 6 if p == "PM" else PERSON_CAP
            cells.append(f"{v}" + (" ⚠" if v > cap else ""))
        rows.append((n, sum(d["swp"] for d in LV if d["it"] == i), CAPACITY, *cells))
    return md(["Sprint", "SWP kế hoạch", "Capacity", *people], rows)


def sample_issues():
    keys = ["B-01", "C-04", "L-02", "K-04", "R-06", "R-09", "D-04", "B-07"]
    rows = []
    for k in keys:
        d = BY[k]
        keep = "giữ nguyên" if d["swp"] == d["swp_skill"] else f"{d['swp']} (đổi)"
        why = d["why"] or {"B-01": "Một util + thay vài chỗ gọi; đã có thiết kế rõ (D-02)", "C-04": "Sửa hàm SQL trung tâm, nhiều nhánh theo loại và điều kiện; cần test nhiều tổ hợp",
                           "R-06": "Ít logic nhưng nhạy cảm: sai một vector C.3 là sai tiền; kiểm tra kỹ", "D-04": "IndexedDB + UX mất mạng trên tablet ướt/găng tay; ẩn số kiểm thử thiết bị",
                           "B-07": "Quy tắc làm tròn nhỏ nhưng chặn bởi khách; ước lượng không gồm thời gian chờ"}.get(k, "")
        rows.append((f"#{d['num']} {k}", f"{d['scope']} × {d['cx']} = {d['scope'] * d['cx']} → {d['swp_skill']} SWP", keep, why))
    return md(["Issue", "Skill chấm (Scope × Complexity → SWP)", "Chốt", "Lý do"], rows)


def hours_table():
    return md(["SWP", "Giờ"], [(k, v) for k, v in HOURS.items()])


def overrides_count():
    return len(OVERRIDES)
