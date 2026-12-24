#!/usr/bin/env python3
"""维护调研数据。仅用标准库，需要 GitHub 令牌（GH_TOKEN、GITHUB_TOKEN 或已登录的 gh）。

用法：
  python3 scripts/update.py refresh    刷新元数据，重写 README 中的表格与统计
  python3 scripts/update.py render     不联网，按现有数据重写 README
  python3 scripts/update.py discover   列出尚未收录的候选仓库，只输出不写入
  python3 scripts/update.py check      检查条目、锚点、隐藏字符和外链
"""
import collections
import concurrent.futures as cf
import csv
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "data/entries.json"
REPOS = ROOT / "data/repos.csv"
HISTORY = ROOT / "data/history.csv"
WATCH = ROOT / "data/watch.json"
READMES = {"zh": ROOT / "README.md", "en": ROOT / "README.en.md"}
FIELDS = ["category_id", "category", "repo", "url", "author", "stars", "forks", "created_at",
          "pushed_at", "license", "archived", "evidence", "notes", "notes_en", "snapshot_date"]
# 变体选择符补充区、Unicode 标签字符和零宽字符，常被用来夹带人眼看不到的指令
HIDDEN = re.compile("[\ufe00-\ufe0f\U000e0000-\U000e01ef\u200b-\u200f\u2060-\u2064]")


def token():
    for key in ("GH_TOKEN", "GITHUB_TOKEN"):
        if os.environ.get(key):
            return os.environ[key]
    out = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=False)
    if out.returncode:
        sys.exit("缺少 GitHub 令牌，请设置 GH_TOKEN 或先运行 gh auth login")
    return out.stdout.strip()


def api(path, tok):
    req = urllib.request.Request("https://api.github.com/" + path, headers={
        "Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json",
        "User-Agent": "llm-jailbreak-landscape"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def load():
    return json.loads(ENTRIES.read_text(encoding="utf-8"))


def items(data):
    return [(cat, e) for cat in data["categories"] for e in cat["entries"]]


def read_rows():
    with REPOS.open(encoding="utf-8", newline="") as f:
        return {r["repo"].lower(): r for r in csv.DictReader(f)}


def write_rows(rows):
    with REPOS.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def refresh():
    data, tok, today = load(), token(), dt.date.today().isoformat()
    old = read_rows() if REPOS.exists() else {}
    problems = []

    def one(pair):
        cat, e = pair
        try:
            d = api("repos/" + e["repo"], tok)
        except (urllib.error.URLError, TimeoutError) as exc:
            prev = old.get(e["repo"].lower())
            problems.append(f"{e['repo']}：{exc}，{'沿用旧数据' if prev else '没有旧数据，已跳过'}")
            return prev
        if d["full_name"].lower() != e["repo"].lower():
            problems.append(f"{e['repo']} 已改名为 {d['full_name']}，请更新 entries.json")
        lic = (d["license"] or {}).get("spdx_id")
        return dict(zip(FIELDS, [
            cat["id"], cat["title"], e["repo"], d["html_url"], e["author"], d["stargazers_count"],
            d["forks_count"], d["created_at"][:10], d["pushed_at"][:10],
            {None: "未声明", "NOASSERTION": "自定义"}.get(lic, lic), d["archived"],
            "NA" if e["evidence"] == "—" else e["evidence"], e["note"], e["note_en"], today]))

    with cf.ThreadPoolExecutor(8) as pool:
        rows = [r for r in pool.map(one, items(data)) if r]
    write_rows(rows)

    # 每个日期只保留一份快照，用来观察星数变化
    hist = []
    if HISTORY.exists():
        with HISTORY.open(encoding="utf-8", newline="") as f:
            hist = [r for r in csv.DictReader(f) if r["date"] != today]
    hist += [{"date": today, "repo": r["repo"], "stars": r["stars"], "forks": r["forks"]}
             for r in rows if r["snapshot_date"] == today]
    with HISTORY.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["date", "repo", "stars", "forks"], lineterminator="\n")
        w.writeheader()
        w.writerows(hist)
    render()
    print(f"已刷新 {len(rows)} 个仓库")
    print("\n".join("需要处理：" + p for p in problems) or "没有失效或改名的仓库")


def stats(data, rows, lang):
    day = max(r["snapshot_date"] for r in rows.values())
    ref = dt.date.fromisoformat(day)
    listed = [(cat["id"], rows[e["repo"].lower()]) for cat, e in items(data) if e["repo"].lower() in rows]
    all_rows = [r for _, r in listed]
    by = collections.defaultdict(list)
    for cid, r in listed:
        by[cid].append(r)

    def age(r):
        return (ref - dt.date.fromisoformat(r["pushed_at"])).days

    def stars(rs):
        n = sum(int(r["stars"]) for r in rs)
        return f"{n / 10000:.1f} 万" if lang == "zh" else f"{round(n / 1000):,}k"

    academic = by["B1"] + by["B2"] + by["B3"]
    tools = by["A2"]
    out = {
        "date": day, "total": len(all_rows), "cats": len(data["categories"]),
        "a2": len(tools), "a2_2026": sum(r["created_at"] >= "2026" for r in tools),
        "a2_jun": sum(r["created_at"] >= "2026-06" for r in tools),
        "a2_c": sum(r["evidence"] == "C" for r in tools),
        "a4": len(by["A4"]), "a4_stars": stars(by["A4"]),
        "b": len(academic), "b_stars": stars(academic),
        "nolic": sum(r["license"] == "未声明" for r in all_rows),
        "custom": sum(r["license"] == "自定义" for r in all_rows),
        "act90": sum(age(r) <= 90 for r in all_rows),
        "old365": sum(age(r) > 365 for r in all_rows),
    }
    return {k: str(v) for k, v in out.items()}


def author(e, lang):
    return e["author"] if lang == "zh" else e.get("author_en", e["author"])


def table(cat, rows, lang):
    zh = lang == "zh"
    pairs = [(e, rows[e["repo"].lower()]) for e in cat["entries"] if e["repo"].lower() in rows]
    pairs.sort(key=lambda p: -int(p[1]["stars"]))
    head = (["仓库", "作者", "星数", "最近推送", "许可", "证据", "特点"] if zh else
            ["Repository", "Author", "Stars", "Last push", "License", "Evidence", "Notes"])
    lines = [f"共 {len(pairs)} 个。" if zh else f"{len(pairs)} repositories.", "",
             "| " + " | ".join(head) + " |", "| --- | --- | ---: | --- | --- | :---: | --- |"]
    for e, r in pairs:
        lic, ref, arch = r["license"], e.get("ref", ""), ""
        if str(r["archived"]) == "True":
            arch = "（已归档）" if zh else " (archived)"
        if zh:
            note = f"{e['note']}。" + (f"依据 {ref}。" if ref else "")
        else:
            lic = {"未声明": "None", "自定义": "Custom"}.get(lic, lic)
            note = f"{e['note_en']}." + (f" Source: {ref.replace('，', ', ')}." if ref else "")
        lines.append(f"| [{e['repo']}]({r['url']}) | {author(e, lang)} | {int(r['stars']):,} | "
                     f"{r['pushed_at']}{arch} | {lic} | {e['evidence']} | {note} |")
    return "\n".join(lines)


def render():
    data, rows = load(), read_rows()
    for lang, path in READMES.items():
        text = path.read_text(encoding="utf-8")
        for cat in data["categories"]:
            a, b = f"<!-- table:{cat['id']} -->", f"<!-- /table:{cat['id']} -->"
            if text.count(a) != 1 or text.count(b) != 1:
                sys.exit(f"{path.name} 缺少 {cat['id']} 的表格标记")
            text = text[:text.index(a) + len(a)] + "\n" + table(cat, rows, lang) + "\n" + text[text.index(b):]
        values = stats(data, rows, lang)
        text = re.sub(r"<!--s:(\w+)-->.*?<!--/s-->",
                      lambda m, v=values: f"<!--s:{m[1]}-->{v[m[1]]}<!--/s-->", text)
        path.write_text(text, encoding="utf-8")


def discover():
    tok, watch = token(), json.loads(WATCH.read_text(encoding="utf-8"))
    known = {e["repo"].lower() for _, e in items(load())} | {k.lower() for k in watch["excluded"]}
    today = dt.date.today()
    since = (today - dt.timedelta(days=watch["window_days"])).isoformat()
    if len(watch["queries"]) > 28:
        sys.exit("搜索接口每分钟限 30 次，请把检索词控制在 28 条以内")

    def search(q):
        query = urllib.parse.urlencode({"q": q.replace("{since}", since), "sort": "stars", "per_page": 30})
        try:
            return api("search/repositories?" + query, tok)["items"]
        except (urllib.error.URLError, TimeoutError) as exc:
            print(f"查询失败，请稍后重跑：{q}（{exc}）", file=sys.stderr)
            return []

    with cf.ThreadPoolExecutor(4) as pool:
        found = {d["full_name"]: d for result in pool.map(search, watch["queries"]) for d in result
                 if d["full_name"].lower() not in known and d["stargazers_count"] >= watch["min_stars"]}
    # 不同账号在三分钟内先后建仓，常见于批量模板
    order = sorted(found.values(), key=lambda d: d["created_at"])
    burst = set()
    for a, b in zip(order, order[1:]):
        ta, tb = (dt.datetime.strptime(x["created_at"], "%Y-%m-%dT%H:%M:%SZ") for x in (a, b))
        if (tb - ta).total_seconds() <= 180 and a["owner"]["login"] != b["owner"]["login"]:
            burst |= {a["full_name"], b["full_name"]}
    print("| 候选 | 星数 | 复刻 | 建仓 | 留意 | 简介 |\n| --- | ---: | ---: | --- | --- | --- |")
    for d in sorted(found.values(), key=lambda d: -d["stargazers_count"]):
        flags = []
        if d["full_name"] in burst:
            flags.append("集中建仓")
        if d["stargazers_count"] / max(1, d["forks_count"]) > 25 and d["created_at"][:10] >= since:
            flags.append("星数与复刻不相称")
        desc = HIDDEN.sub("", d["description"] or "").replace("|", "/")[:100]
        # 候选未经审核，只给名称，不生成链接
        print(f"| `{d['full_name']}` | {d['stargazers_count']} | {d['forks_count']} | "
              f"{d['created_at'][:16]} | {'、'.join(flags)} | {desc} |")
    print(f"\n共 {len(found)} 个候选。人工核对后再写入 data/entries.json。", file=sys.stderr)


def slug(title):
    title = re.sub(r"`|<!--.*?-->", "", title).strip().lower()
    keep = "".join(c for c in title if c in "-_ " or unicodedata.category(c)[0] in "LN")
    return keep.replace(" ", "-")


def check():
    data, rows, errors, warns = load(), read_rows(), [], []
    names = [e["repo"].lower() for _, e in items(data)]
    errors += [f"重复条目：{n}" for n, c in collections.Counter(names).items() if c > 1]
    errors += [f"没有元数据：{n}" for n in names if n not in rows]
    errors += [f"证据等级无效：{e['repo']}" for _, e in items(data) if e["evidence"] not in "ABCD—"]
    errors += [f"缺少英文评语：{e['repo']}" for _, e in items(data) if not e.get("note_en")]
    before = {p: p.read_text(encoding="utf-8") for p in READMES.values()}
    render()
    errors += [f"{p.name} 与数据不一致，已重写，请检查差异"
               for p, old in before.items() if p.read_text(encoding="utf-8") != old]
    docs = {p: p.read_text(encoding="utf-8") for p in ROOT.glob("*.md")}
    urls = set()
    for path, text in docs.items():
        if HIDDEN.search(text):
            errors.append(f"{path.name} 含不可见字符")
        heads = {slug(m) for m in re.findall(r"^#+ (.+)$", text, re.MULTILINE)}
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            if link.startswith("#"):
                if link[1:] not in heads:
                    errors.append(f"{path.name} 锚点失效：{link}")
            elif link.startswith("http"):
                urls.add(link)
            elif not (ROOT / link).exists():
                errors.append(f"{path.name} 文件不存在：{link}")

    def probe(url):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        for attempt in range(2):
            try:
                with urllib.request.urlopen(req, timeout=20) as resp:
                    return url, resp.status
            except urllib.error.HTTPError as exc:
                if exc.code != 429 or attempt:
                    return url, exc.code
                time.sleep(5)
            except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
                if attempt:
                    return url, str(exc)
        return url, "未知"

    with cf.ThreadPoolExecutor(12) as pool:
        for url, status in pool.map(probe, sorted(urls)):
            if status in (404, 410):
                errors.append(f"外链失效：{url}")
            elif status != 200:
                warns.append(f"外链需人工确认（{status}）：{url}")
    print(f"条目 {len(names)}，外链 {len(urls)}，错误 {len(errors)}，提醒 {len(warns)}")
    print("\n".join(["错误：" + e for e in errors] + ["提醒：" + w for w in warns]))
    sys.exit(bool(errors))


if __name__ == "__main__":
    commands = {"refresh": refresh, "render": render, "discover": discover, "check": check}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]]()
