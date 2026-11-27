"""Dựng GitHub Project (v2) từ backlog: trường, iteration, thêm issue, gán giá trị.
Dùng:  python -I skills/swp-score/gh_project.py create|items|values|close
Cache ID tạm lưu ở %TEMP%/product-a-project.json (không đưa vào repo)."""
import json
import os
import pathlib
import sys
import tempfile
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from backlog_data import EPICS, ITERATIONS  # noqa: E402
from gh_sync import REPO, gh  # noqa: E402
from swp import leaves, load  # noqa: E402

OWNER = REPO.split("/")[0]
CACHE = pathlib.Path(tempfile.gettempdir()) / "product-a-project.json"
STATUS = {"done": "Done", "prog": "In Progress", "todo": "Todo"}


def gql(q, **v):
    a = ["api", "graphql", "-f", f"query={q}"]
    for k, x in v.items():
        a += ["-F" if isinstance(x, (int, bool)) else "-f", f"{k}={x}"]
    return json.loads(gh(*a))


def cache(update=None):
    c = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    if update:
        c.update(update)
        CACHE.write_text(json.dumps(c))
    return c


def create():
    p = json.loads(gh("project", "create", "--owner", OWNER, "--title", "Product A – Backlog LAB-5 (giả lập)", "--format", "json"))
    num, pid = p["number"], p["id"]
    gh("project", "link", str(num), "--owner", OWNER, "--repo", REPO)
    gh("project", "edit", str(num), "--owner", OWNER, "--visibility", "PUBLIC",
       "--description", "Backlog Product A (bài tập huấn luyện, dữ liệu giả lập). Sprint 1 là mô phỏng.")
    def field(name, typ, opts=None):
        a = ["project", "field-create", str(num), "--owner", OWNER, "--name", name, "--data-type", typ]
        if opts:
            a += ["--single-select-options", ",".join(opts)]
        gh(*a)
    field("Epic", "SINGLE_SELECT", [f"{k}" for k in EPICS])
    field("Cấp", "SINGLE_SELECT", ["Epic", "Issue", "Sub-issue"])
    for n in ("SWP đã review", "Giờ ước lượng", "Scope", "Complexity"):
        field(n, "NUMBER")
    field("Người phụ trách giả định", "TEXT")
    r = gql("mutation($p:ID!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:\"Iteration\"}){projectV2Field{... on ProjectV2IterationField{id}}}}", p=pid)
    fid = r["data"]["createProjectV2Field"]["projectV2Field"]["id"]
    its = ",".join(f'{{title:"{t}",startDate:"{a}",duration:14}}' for t, a, _ in ITERATIONS)
    gql(f'mutation($f:ID!){{updateProjectV2Field(input:{{fieldId:$f,iterationConfiguration:{{startDate:"{ITERATIONS[0][1]}",duration:14,iterations:[{its}]}}}}){{projectV2Field{{... on ProjectV2IterationField{{id}}}}}}}}', f=fid)
    cache({"number": num, "id": pid})
    print("project", num, p["url"])


def fields():
    fl = json.loads(gh("project", "field-list", str(cache()["number"]), "--owner", OWNER, "--format", "json", "--limit", "50"))["fields"]
    return {f["name"]: f for f in fl}


def node_ids():
    ids, after = {}, ""
    while True:
        r = gql('query($o:String!,$n:String!,$a:String){repository(owner:$o,name:$n){issues(first:100,after:$a){pageInfo{hasNextPage endCursor} nodes{id number}}}}',
                o=OWNER, n=REPO.split("/")[1], a=after)["data"]["repository"]["issues"]
        ids.update({x["number"]: x["id"] for x in r["nodes"]})
        if not r["pageInfo"]["hasNextPage"]:
            return ids
        after = r["pageInfo"]["endCursor"]


def items():
    c, ids, out = cache(), node_ids(), {}
    nums = sorted(ids)
    for i in range(0, len(nums), 10):
        chunk = nums[i:i + 10]
        q = "mutation($p:ID!){" + "".join(
            f'a{n}:addProjectV2ItemById(input:{{projectId:$p,contentId:"{ids[n]}"}}){{item{{id}}}}' for n in chunk) + "}"
        r = gql(q, p=c["id"])["data"]
        out.update({n: r[f"a{n}"]["item"]["id"] for n in chunk})
        time.sleep(1)
    cache({"items": out})
    print(len(out), "items")


def set_values():
    c, f = cache(), fields()
    opt = lambda name, label: next(o["id"] for o in f[name]["options"] if o["name"] == label)  # noqa: E731
    r = gql("query($f:ID!){node(id:$f){... on ProjectV2IterationField{configuration{iterations{id title}}}}}", f=f["Iteration"]["id"])
    its = {i["title"]: i["id"] for i in r["data"]["node"]["configuration"]["iterations"]}
    rows = []  # (item_id, [(fieldId, valueLiteral)])
    allv = load()
    for n, e in enumerate(EPICS, 1):
        kids = [d for d in leaves(allv) if d["epic"] == e]
        st = "In Progress" if any(d["sim"] != "todo" for d in kids) else "Todo"
        rows.append((c["items"][str(n)], [(f["Status"]["id"], f'{{singleSelectOptionId:"{opt("Status", st)}"}}'),
                     (f["Epic"]["id"], f'{{singleSelectOptionId:"{opt("Epic", e)}"}}'), (f["Cấp"]["id"], f'{{singleSelectOptionId:"{opt("Cấp", "Epic")}"}}'),
                     (f["SWP đã review"]["id"], f"{{number:{sum(d['swp'] for d in kids)}}}"), (f["Giờ ước lượng"]["id"], f"{{number:{sum(d['hours'] for d in kids)}}}")]))
    for d in allv:
        cap = "Sub-issue" if d["parent"] else "Issue"
        v = [(f["Status"]["id"], f'{{singleSelectOptionId:"{opt("Status", STATUS[d["sim"]])}"}}'),
             (f["Epic"]["id"], f'{{singleSelectOptionId:"{opt("Epic", d["epic"])}"}}'), (f["Cấp"]["id"], f'{{singleSelectOptionId:"{opt("Cấp", cap)}"}}'),
             (f["Iteration"]["id"], f'{{iterationId:"{its[ITERATIONS[d["it"] - 1][0]]}"}}'),
             (f["SWP đã review"]["id"], f"{{number:{d['swp']}}}"), (f["Giờ ước lượng"]["id"], f"{{number:{d['hours']}}}"),
             (f["Người phụ trách giả định"]["id"], f'{{text:"{d["who"]}"}}')]
        if d["leaf"]:
            v += [(f["Scope"]["id"], f"{{number:{d['scope']}}}"), (f["Complexity"]["id"], f"{{number:{d['cx']}}}")]
        rows.append((c["items"][str(d["num"])], v))
    for i in range(0, len(rows), 4):
        muts = []
        for j, (item, vals) in enumerate(rows[i:i + 4]):
            for k, (fid, lit) in enumerate(vals):
                muts.append(f'm{j}_{k}:updateProjectV2ItemFieldValue(input:{{projectId:$p,itemId:"{item}",fieldId:"{fid}",value:{lit}}}){{projectV2Item{{id}}}}')
        gql("mutation($p:ID!){" + " ".join(muts) + "}", p=c["id"])
        print("values", i + 4, "/", len(rows), flush=True)
        time.sleep(1)


def close_done():
    for d in load():
        if d["sim"] == "done":
            gh("issue", "close", str(d["num"]), "--repo", REPO, "--reason", "completed",
               "--comment", "Hoàn thành trong Sprint 1 **giả lập** (không có công việc thực; trạng thái phục vụ báo cáo tiến độ mẫu).")
            time.sleep(0.8)


if __name__ == "__main__":
    {"create": create, "items": items, "values": set_values, "close": close_done}[sys.argv[1]]()
    sys.stdout.flush()
