"""Đồng bộ backlog_data.py lên GitHub: nhãn, issue, sub-issue.  Dùng:  python -I skills/swp-score/gh_sync.py issues|link
Yêu cầu: gh đã đăng nhập, REPO đã tồn tại. Số issue phải khớp swp.load() (epic #1–#9, rồi theo thứ tự dữ liệu)."""
import json
import pathlib
import shutil
import subprocess
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from backlog_data import EPICS, ITERATIONS  # noqa: E402
from swp import leaves, load  # noqa: E402

GH = shutil.which("gh")
REPO = "dantlt-3684/product-a-backlog"
LABELS = {"epic": ("5319e7", "Epic"), "rule-heavy": ("d93f0b", "完納奨励金: business logic nhiều biến"),
          "jp-branch": ("fbca04", "Phân nhánh nghiệp vụ đặc thù Nhật (許可/承認, せり)"),
          "need-client": ("0e8a16", "Cần khách xác nhận"), "simulated": ("bfd4f2", "Trạng thái do sprint giả lập, không phải việc thật")}


def gh(*args, inp=None):
    for attempt in range(4):  # thử lại khi lỗi mạng/máy chủ tạm thời
        r = subprocess.run([GH, *args], capture_output=True, text=True, encoding="utf-8", input=inp)
        if not r.returncode:
            return r.stdout.strip()
        time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"gh {' '.join(args[:3])}: {r.stderr.strip()}")


def body(d):
    t = [f"**Spec (LAB-4):** {d['spec']}", f"**Epic:** {EPICS[d['epic']]}",
         f"**SWP:** {d['swp']} · **Giờ ước lượng:** {d['hours']}h · **Iteration:** {ITERATIONS[d['it'] - 1][0]}",
         f"**Người phụ trách giả định:** {d['who']}", "", f"**Tiêu chí nhận:** {d['ac']}"]
    if d["leaf"] and d["swp"] != d["swp_skill"]:
        t.append(f"\n_Skill chấm {d['swp_skill']} SWP, chốt {d['swp']} SWP: {d['why']}_")
    return "\n".join(t)


def existing():
    return len(json.loads(gh("issue", "list", "--repo", REPO, "--state", "all", "--limit", "500", "--json", "number")))


def issues():
    have = existing()  # chạy lại được sau khi lỗi mạng: bỏ qua issue đã tạo
    for k, (color, desc) in LABELS.items():
        subprocess.run([GH, "label", "create", k, "--color", color, "--description", desc, "--repo", REPO, "--force"], capture_output=True)
    for i, (e, title) in enumerate(EPICS.items(), 1):
        if i <= have:
            continue
        children = [d for d in load() if d["epic"] == e and not d["parent"]]
        b = f"Epic gồm {len(children)} issue (cấp 2). Tổng SWP các issue lá: {sum(d['swp'] for d in leaves(load()) if d['epic'] == e)}."
        n = int(gh("issue", "create", "--repo", REPO, "--title", f"[{e}] {title}", "--body", b, "--label", "epic").rsplit("/", 1)[1])
        assert n == i, (n, i)
        time.sleep(1.2)
    for d in load():
        if d["num"] <= have:
            continue
        lab = ["simulated"] if d["sim"] != "todo" else []
        lab += [x for x, t in (("rule-heavy", "RULE"), ("jp-branch", "JP"), ("need-client", "ASK")) if t in d["tags"]]
        a = ["issue", "create", "--repo", REPO, "--title", f"[{d['k']}] {d['title']}", "--body", body(d)]
        for x in lab:
            a += ["--label", x]
        n = int(gh(*a).rsplit("/", 1)[1])
        assert n == d["num"], (d["k"], n, d["num"])
        print(d["k"], "->", n, flush=True)
        time.sleep(1.2)


def node_id(n):
    return gh("api", f"repos/{REPO}/issues/{n}", "--jq", ".node_id")


def link():
    q = "mutation($p:ID!,$c:ID!){addSubIssue(input:{issueId:$p,subIssueId:$c}){issue{number}}}"
    for d in load():
        parent = d["parent_num"] or d["epic_num"]
        gh("api", "graphql", "-f", f"query={q}", "-f", f"p={node_id(parent)}", "-f", f"c={node_id(d['num'])}")
        print("link", d["k"], "->", parent, flush=True)
        time.sleep(0.6)


def refresh():
    """Cập nhật lại nội dung issue sau khi dữ liệu thay đổi (người phụ trách, iteration)."""
    for d in load():
        gh("issue", "edit", str(d["num"]), "--repo", REPO, "--body", body(d))
        print("refresh", d["k"], flush=True)
        time.sleep(0.8)


if __name__ == "__main__":
    {"issues": issues, "link": link, "refresh": refresh}[sys.argv[1]]()
