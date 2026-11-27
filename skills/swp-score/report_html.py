"""Sinh báo cáo HTML chấm SWP: swp-report/index.html (+ burndown.svg). Chạy: python -I -X utf8 skills/swp-score/report_html.py"""
import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from backlog_data import CAPACITY, EPICS, ITERATIONS  # noqa: E402
from docs_tables import BY, ISS, LV, burndown_svg  # noqa: E402
from swp import BUCKETS, HOURS, MAX_LEAF_SWP  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parents[2] / "swp-report"
e = html.escape


def bars():
    rows = ""
    for i, (n, a, b) in enumerate(ITERATIONS, 1):
        v = sum(d["swp"] for d in LV if d["it"] == i)
        rows += f'<tr><td>{n}</td><td>{a} → {b}</td><td><div class="bar" style="width:{v / CAPACITY * 100:.0f}%">{v}</div></td><td>{CAPACITY}</td></tr>'
    return rows


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "burndown.svg").write_text(burndown_svg(), encoding="utf-8")
    rows = ""
    for d in ISS:
        if not d["leaf"]:
            rows += f'<tr class="roll"><td>#{d["num"]} {d["k"]}</td><td colspan="4">{e(d["title"])} (rollup)</td><td>{d["swp"]}</td><td>{d["swp"]}</td><td>{d["hours"]}</td><td></td></tr>'
            continue
        flag = "" if d["swp"] == d["swp_skill"] else f'<b>đổi</b>: {e(d["why"])}'
        tags = " ".join(f'<span class="t">{t}</span>' for t in d["tags"])
        rows += (f'<tr><td>#{d["num"]} {d["k"]}</td><td>{e(d["title"])} {tags}</td><td>{d["scope"]}</td><td>{d["cx"]}</td>'
                 f'<td>{d["scope"] * d["cx"]}</td><td>{d["swp_skill"]}</td><td>{d["swp"]}</td><td>{d["hours"]}</td><td>{flag}</td></tr>')
    ep = "".join(f'<tr><td>{k}</td><td>{e(v)}</td><td>{sum(d["swp"] for d in LV if d["epic"] == k)}</td><td>{sum(d["hours"] for d in LV if d["epic"] == k)}</td></tr>' for k, v in EPICS.items())
    buckets = ", ".join(f"≤{l} → {s}" for l, s in BUCKETS) + ", >20 → 21"
    hours = ", ".join(f"{k} SWP = {v}h" for k, v in HOURS.items())
    page = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Báo cáo chấm SWP – Product A backlog</title><style>
body{{font:14px system-ui,sans-serif;margin:24px auto;max-width:1100px;padding:0 16px;color:#1a2530}}h1{{margin-bottom:0}}.m{{color:#5d6b78}}
table{{border-collapse:collapse;width:100%;margin:8px 0 24px}}th,td{{border:1px solid #dde3e9;padding:6px 8px;text-align:left;vertical-align:top}}th{{background:#f1f4f7}}
.roll td{{background:#f7f9fb;color:#5d6b78}}.t{{background:#fde8e6;border-radius:8px;padding:0 6px;font-size:11px}}.bar{{background:#0b5c8a;color:#fff;padding:2px 6px;border-radius:3px;white-space:nowrap}}
.box{{background:#fff8e6;border-left:4px solid #a15c00;padding:8px 12px;margin:12px 0}}</style></head><body>
<h1>Báo cáo chấm SWP – Product A</h1><p class="m">Sinh bởi skills/swp-score (tự viết). Dữ liệu giả lập, phục vụ bài tập huấn luyện.</p>
<div class="box"><b>Giới hạn:</b> đây là <b>skill tự viết</b> (Scope × Complexity → SWP). Điểm Scope/Complexity là phán đoán của người/AI soạn từ spec LAB-4, chưa được đội dev hiệu chỉnh bằng dữ liệu thực.</div>
<h2>1. Cách chấm</h2><p>SWP = bucket(Scope × Complexity). Scope 1–5 (độ rộng thay đổi), Complexity 1–5 (độ khó logic/rủi ro). Bucket: {buckets}.
Issue lá tối đa {MAX_LEAF_SWP} SWP; lớn hơn phải tách. Quy giờ: {hours} (áp dụng cho mọi issue lá, không hệ số riêng).</p>
<h2>2. Tổng theo epic</h2><table><tr><th>Epic</th><th>Tên</th><th>SWP</th><th>Giờ</th></tr>{ep}<tr><th></th><th>Tổng</th><th>{sum(d["swp"] for d in LV)}</th><th>{sum(d["hours"] for d in LV)}</th></tr></table>
<h2>3. Tải theo sprint (SWP / capacity)</h2><table><tr><th>Sprint</th><th>Thời gian</th><th>SWP kế hoạch</th><th>Capacity</th></tr>{bars()}</table>
<h2>4. Burndown Sprint 1 (giả lập)</h2><img src="burndown.svg" alt="Burndown Sprint 1" style="max-width:100%">
<h2>5. Chi tiết từng issue</h2><table><tr><th>Issue</th><th>Tên</th><th>Scope</th><th>Cx</th><th>S×C</th><th>Skill</th><th>Chốt</th><th>Giờ</th><th>Chỉnh</th></tr>{rows}</table>
</body></html>"""
    (OUT / "index.html").write_text(page, encoding="utf-8")
    print("ok", len(ISS), "issue")


main()
