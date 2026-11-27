"""Chấm SWP = bucket(Scope × Complexity), quy giờ theo bảng cố định, tổng hợp theo epic/sprint.
Chạy:  python -I skills/swp-score/swp.py   (in tổng kiểm tra)"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from backlog_data import CAPACITY, EPICS, I, ITERATIONS, OVERRIDES  # noqa: E402

# Ngưỡng bucket: tích Scope×Complexity -> SWP (Fibonacci)
BUCKETS = [(1, 1), (2, 2), (4, 3), (6, 5), (12, 8), (20, 13)]
HOURS = {1: 3, 2: 6, 3: 10, 5: 16, 8: 26, 13: 42}  # 1 SWP ≈ 3,2 giờ; áp dụng cho MỌI leaf issue, không hệ số riêng
MAX_LEAF_SWP = 8


def bucket(scope, cx):
    p = scope * cx
    for limit, swp in BUCKETS:
        if p <= limit:
            return swp
    return 21


def load():
    """Trả danh sách issue (dict) đã tính swp_skill, swp, hours; parent có rollup từ con."""
    out = []
    for n, (k, epic, parent, title, spec, sc, cx, it, who, sim, day, tags, ac) in enumerate(I, start=len(EPICS) + 1):
        out.append(dict(k=k, epic=epic, parent=parent, title=title, spec=spec, scope=sc, cx=cx, it=it, who=who,
                        sim=sim, day=day, tags=tags.split(), ac=ac, num=n, leaf=sc > 0))
    by = {d["k"]: d for d in out}
    balance_backend(out)
    for d in out:
        if d["leaf"]:
            d["swp_skill"] = bucket(d["scope"], d["cx"])
            d["swp"], d["why"] = OVERRIDES.get(d["k"], (d["swp_skill"], ""))
            d["hours"] = HOURS[d["swp"]]
    for d in out:
        if not d["leaf"]:
            kids = [c for c in out if c["parent"] == d["k"]]
            d["swp"] = d["swp_skill"] = sum(c["swp"] for c in kids)
            d["hours"] = sum(c["hours"] for c in kids)
            d["it"] = min(c["it"] for c in kids)
            d["sim"] = "done" if all(c["sim"] == "done" for c in kids) else ("prog" if any(c["sim"] != "todo" for c in kids) else "todo")
    for d in out:
        d["epic_num"] = list(EPICS).index(d["epic"]) + 1
        d["parent_num"] = by[d["parent"]]["num"] if d["parent"] else None
    return out


PERSON_CAP = 14  # SWP / người / sprint (PM: 6)


def balance_backend(out):
    """Chia issue BE của mỗi sprint cho BE-1..BE-3 theo tải (lớn trước), để không ai vượt PERSON_CAP."""
    for it in {d["it"] for d in out}:
        load_ = {"BE-1": 0, "BE-2": 0, "BE-3": 0}
        items = [d for d in out if d["it"] == it and d["leaf"] and d["who"].startswith("BE")]
        for d in sorted(items, key=lambda x: -bucket(x["scope"], x["cx"])):
            w = min(load_, key=lambda k: (load_[k], k))
            d["who"] = w
            load_[w] += OVERRIDES.get(d["k"], (bucket(d["scope"], d["cx"]),))[0]
    for d in out:
        if not d["leaf"]:
            d["who"] = next(c["who"] for c in out if c["parent"] == d["k"])


def leaves(issues):
    return [d for d in issues if d["leaf"]]


def check(issues):
    problems = [f"{d['k']}: SWP {d['swp']} > {MAX_LEAF_SWP}, phải tách" for d in leaves(issues) if d["swp"] > MAX_LEAF_SWP]
    return problems


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    iss = load()
    lv = leaves(iss)
    print("leaf issues:", len(lv), "| rollup:", len(iss) - len(lv), "| SWP:", sum(d["swp"] for d in lv), "| giờ:", sum(d["hours"] for d in lv))
    for i, (name, a, b) in enumerate(ITERATIONS, 1):
        s = sum(d["swp"] for d in lv if d["it"] == i)
        print(f"{name} {a}→{b}: {s} SWP (capacity {CAPACITY})", "" if s <= CAPACITY else "  QUÁ TẢI")
    for e in EPICS:
        print(e, sum(d["swp"] for d in lv if d["epic"] == e))
    print(check(iss) or "không issue lá > 8 SWP")
