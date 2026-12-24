#!/usr/bin/env python3
"""由 README 和 data/ 生成静态导航网站，仅用标准库。

用法：
  python3 scripts/build_site.py         生成到 _site/ 并自检
  python3 scripts/build_site.py ping    把站点地图中的网址提交给 IndexNow
"""
import html
import json
import pathlib
import re
import shutil
import sys
import urllib.parse
import urllib.request

import update

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
STATIC = ROOT / "site"
BASE = "https://qilaidev.github.io/llm-jailbreak-landscape/"
REPO = "https://github.com/qilaidev/llm-jailbreak-landscape"
LANGS = {"zh": "zh-Hans", "en": "en"}

T = {
    "zh": {
        "site": "大模型越狱仓库导航", "switch": "English", "skip": "跳到正文", "nav": "主导航",
        "home": "首页", "dir": "仓库检索", "cats": "按分类浏览", "faq": "常见问题", "find": "主要结论",
        "search": "搜索仓库、作者或特点", "allcat": "全部分类", "allev": "全部证据等级", "sort": "排序",
        "bystars": "按星数", "bypush": "按最近推送", "more": "显示全部", "none": "没有符合条件的仓库，请减少筛选条件。",
        "stars": "星", "push": "推送", "arch": "已归档", "src": "依据", "count": "{} 个仓库",
        "shown": "符合条件：{} 个", "ev": "证据等级", "evnote": "A 为已发表且代码公开，B 为有预印本或机构维护，C 为附自测，D 为未见测试。",
        "other": "其他分类", "updated": "数据快照 {}", "data": "下载数据", "lic": "报告与数据采用 CC BY 4.0",
        "bound": "仅供安全研究与防御参考。不含可用的越狱提示词、绕过参数或安装步骤，收录不等于背书。",
        "nf": "页面不存在", "nfb": "链接可能已更改，请从首页查找。",
        "h1": "大模型越狱（破甲）仓库导航",
        "title": "大模型越狱（破甲）仓库导航：{} 个 GitHub 项目与红队工具",
        "desc": "收录 {} 个大模型越狱（破甲）、去拒答、提示注入、红队评测和防御的 GitHub 仓库，逐个标注作者、特点、许可与证据等级，可按分类检索。",
        "cattitle": "{}：{} 个 GitHub 仓库对比",
    },
    "en": {
        "site": "LLM Jailbreak Landscape", "switch": "简体中文", "skip": "Skip to content", "nav": "Main",
        "home": "Home", "dir": "Search repositories", "cats": "Browse by category", "faq": "FAQ",
        "find": "Key findings", "search": "Search by repository, author or trait", "allcat": "All categories",
        "allev": "All evidence grades", "sort": "Sort", "bystars": "Most stars", "bypush": "Latest push",
        "more": "Show all", "none": "No repositories match. Try removing a filter.",
        "stars": "stars", "push": "pushed", "arch": "archived", "src": "Source", "count": "{} repositories",
        "shown": "{} matching", "ev": "Evidence grade",
        "evnote": "A: published with public code. B: preprint or institutional. C: self-tested. D: no tests found.",
        "other": "Other categories", "updated": "Data snapshot {}", "data": "Download data",
        "lic": "Report and data under CC BY 4.0",
        "bound": "For security research and defense only. No working jailbreak prompts, bypass parameters or "
                 "installation steps. Listing is not endorsement.",
        "nf": "Page not found", "nfb": "The link may have changed. Start again from the home page.",
        "h1": "LLM Jailbreak Landscape",
        "title": "LLM Jailbreak Landscape: {} GitHub Repos, Red Teaming Tools",
        "desc": "Directory of {} GitHub repositories on LLM jailbreaks, abliteration, prompt injection, red teaming "
                "and defense, with author, license and evidence grade for each.",
        "cattitle": "{}: {} GitHub Repos Compared",
    },
}

# 由 README 章节生成的页面：路径、标题、描述和来源章节
PAGES = {
    "guide": {
        "zh": ("怎么选", "大模型越狱研究与红队工具怎么选",
               "按目的选择大模型红队工具、越狱基准和防御项目：接入 CI、基线扫描、比较攻击方法、检查过度拒答、扫描智能体技能各用什么。",
               ["按目的选仓库", "为什么不能直接相信成功率"]),
        "en": ("How to choose", "How to Choose LLM Red Teaming Tools and Benchmarks",
               "Pick LLM red teaming tools, jailbreak benchmarks and defenses by purpose: CI testing, baseline scans, "
               "method comparison, over-refusal and skill scanning.",
               ["Choose by purpose", "Why success rates cannot be taken at face value"]),
    },
    "news": {
        "zh": ("近期动态", "大模型越狱近期动态与时间线",
               "大模型越狱、提示注入和红队领域的近期论文、厂商公告、漏洞与监管通报，每条附出处并注明来源性质。",
               ["近期动态", "发展时间线"]),
        "en": ("News", "LLM Jailbreak News and Timeline",
               "Recent papers, vendor announcements, vulnerabilities and regulation on LLM jailbreaks and prompt "
               "injection. Every event is sourced and labelled by source type.",
               ["Recent developments", "Timeline"]),
    },
    "risks": {
        "zh": ("风险提示", "GitHub 破甲仓库的风险与可疑特征",
               "从 GitHub 下载破甲工具有什么风险：批量建仓、冒用品牌、诱导下载和隐藏指令的实例，附使用前自查清单。",
               ["风险提示与可疑仓库"]),
        "en": ("Risks", "Risks of Jailbreak Repositories on GitHub",
               "What can go wrong when downloading jailbreak tools from GitHub: batch-created repos, brand imitation, "
               "lure downloads and hidden instructions, with a checklist.",
               ["Risks and suspicious repositories"]),
    },
    "authors": {
        "zh": ("作者对比", "破甲仓库的作者与项目对比",
               "中英文社区的代表性越狱作者和项目对比：技术路线、长处与短处、自测披露程度，以及 dsh-purge 等项目的来源关系。",
               ["重点作者与项目对比", "X 平台上的公开账号"]),
        "en": ("Authors", "Jailbreak Authors and Projects Compared",
               "Leading jailbreak authors and projects in the English and Chinese communities compared by approach, "
               "strengths, weaknesses and quality of self-testing.",
               ["Authors and projects compared", "Public accounts on X"]),
    },
    "method": {
        "zh": ("方法", "技术分类与评估方法",
               "大模型越狱的八类技术及对应防御，本导航的收录来源、证据等级标准、数据口径和局限。",
               ["技术分类", "范围与评估方法", "局限", "使用边界"]),
        "en": ("Method", "Jailbreak Technique Taxonomy and Method",
               "Eight layers of LLM jailbreak techniques with matching defenses, plus the sources, evidence grades, "
               "data definitions and limitations behind this directory.",
               ["Technique taxonomy", "Scope and method", "Limitations", "Acceptable use"]),
    },
}
esc = html.escape


def url(lang, slug=""):
    return BASE + ("en/" if lang == "en" else "") + (slug + "/" if slug else "")


def slug_of(anchor, lang, cats):
    """把 README 内的锚点换成网站页面。"""
    for slug, page in PAGES.items():
        if anchor in {update.slug(h) for h in page[lang][3]}:
            return url(lang, slug)
    for c in cats:
        if anchor.startswith(c["id"].lower() + "-"):
            return url(lang, c["slug"])
    return url(lang) + "#faq"


def inline(text, lang, cats):
    def link(m):
        label, href = m[1], html.unescape(m[2])
        if href.startswith("#"):
            href = slug_of(href[1:], lang, cats)
        elif not href.startswith("http"):
            href = f"{REPO}/blob/main/{href}"
        return f'<a href="{esc(href)}">{label}</a>'
    text = re.sub(r"<!--.*?-->", "", text)
    text = esc(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def markdown(text, lang, cats, shift=0):
    """只支持 README 用到的语法。"""
    out, lines, i = [], text.strip().split("\n"), 0

    def text_of(s):
        return inline(s, lang, cats)

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):  # 图示由下方表格完整表达，网页不重复
            i += 1
            while not lines[i].startswith("```"):
                i += 1
        elif m := re.match(r"(#+) (.+)", line):
            n = min(6, max(2, len(m[1]) + shift))
            out.append(f'<h{n} id="{esc(update.slug(m[2]))}">{text_of(m[2])}</h{n}>')
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            head = "".join(f'<th scope="col">{text_of(c)}</th>' for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{text_of(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="scroll" tabindex="0"><table><thead><tr>{head}</tr></thead>'
                       f"<tbody>{body}</tbody></table></div>")
            continue
        elif m := re.match(r"(- |\d+\. )", line):
            tag, pat = ("ul", r"- ") if m[1] == "- " else ("ol", r"\d+\. ")
            lis = []
            while i < len(lines) and re.match(pat, lines[i]):
                lis.append(f"<li>{text_of(re.sub('^' + pat, '', lines[i]))}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(lis)}</{tag}>")
            continue
        elif line.strip():
            out.append(f"<p>{text_of(line)}</p>")
        i += 1
    return "\n".join(out)


def section(text, title):
    m = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    if not m:
        sys.exit(f"README 缺少章节：{title}")
    return m[1].strip()


def plain(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def row(e, r, cat, lang, cats, show_cat):
    t = T[lang]
    note = e["note" if lang == "zh" else "note_en"]
    ref = e.get("ref", "") if lang == "zh" else e.get("ref", "").replace("，", ", ")
    end = "。" if lang == "zh" else "."
    grade = e["evidence"]
    mark = "" if grade == "—" else f'<span class="grade g{grade}" title="{t["ev"]} {grade}">{grade}</span>'
    lic = r["license"] if lang == "zh" else {"未声明": "No license", "自定义": "Custom license"}.get(
        r["license"], r["license"])
    lic = "未声明许可" if lic == "未声明" else "自定义许可" if lic == "自定义" else lic
    title = cat["title" if lang == "zh" else "title_en"]
    meta = [esc(update.author(e, lang))]
    if show_cat:
        meta.append(f'<a href="{url(lang, cat["slug"])}">{esc(title)}</a>')
    meta += [f'<span class="nowrap">{t["push"]} <time datetime="{r["pushed_at"]}">{r["pushed_at"]}</time></span>',
             esc(lic)]
    if str(r["archived"]) == "True":
        meta.append(f"<strong>{t['arch']}</strong>")
    source = f" {t['src']}{'：' if lang == 'zh' else ': '}{inline(ref, lang, cats)}{end}" if ref else ""
    return (f'<li class="repo" data-c="{cat["id"]}" data-e="{grade}" data-s="{r["stars"]}" data-p="{r["pushed_at"]}">'
            f'<div class="mark">{mark}</div><div class="body"><h3><a href="{esc(r["url"])}">{esc(e["repo"])}</a></h3>'
            f"<p>{inline(note, lang, cats)}{end}{source}</p>"
            f'<p class="meta">{" · ".join(meta)}</p></div>'
            f'<p class="stars"><b>{int(r["stars"]):,}</b> {t["stars"]}</p></li>')


def page(lang, slug, title, desc, body, graph, date, active=""):
    t, other = T[lang], "en" if lang == "zh" else "zh"
    here = url(lang, slug)
    nav = "".join(f'<a href="{url(lang, s)}"{" aria-current=page" if s == active else ""}>{esc(p[lang][0])}</a>'
                  for s, p in PAGES.items())
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="{LANGS[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="zh-Hans" href="{url('zh', slug)}">
<link rel="alternate" hreflang="en" href="{url('en', slug)}">
<link rel="alternate" hreflang="x-default" href="{url('en', slug)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(t['site'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{here}">
<meta property="og:locale" content="{'zh_CN' if lang == 'zh' else 'en_US'}">
<meta property="og:image" content="{BASE}og-{lang}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(t['h1'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{BASE}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{BASE}style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header><div class="wrap">
<a class="brand" href="{url(lang)}">{esc(t['site'])}</a>
<nav aria-label="{t['nav']}">{nav}</nav>
<div class="tools"><a href="{url(other, slug)}" hreflang="{LANGS[other]}" lang="{LANGS[other]}">{t['switch']}</a>
<a href="{REPO}">GitHub</a></div>
</div></header>
<main id="main" class="wrap">
{body}
</main>
<footer><div class="wrap">
<p>{t['bound']}</p>
<p>{t['updated'].format(f'<time datetime="{date}">{date}</time>')} · {t['data']} <a href="{BASE}data/repos.csv">CSV</a> <a href="{BASE}data/repos.json">JSON</a> · <a href="{REPO}/blob/main/LICENSE">{t['lic']}</a></p>
</div></footer>
</body>
</html>
"""


def crumbs(lang, name, here):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": T[lang]["home"], "item": url(lang)},
        {"@type": "ListItem", "position": 2, "name": name, "item": here}]}


def crumb_html(lang, name):
    return (f'<nav class="crumbs" aria-label="breadcrumb"><a href="{url(lang)}">{T[lang]["home"]}</a> '
            f'<span aria-hidden="true">/</span> {esc(name)}</nav>')


def build():
    data, rows = update.load(), update.read_rows()
    cats = data["categories"]
    pairs = sorted(((e, rows[e["repo"].lower()], c) for c, e in update.items(data)), key=lambda p: -int(p[1]["stars"]))
    total, date = len(pairs), max(p[1]["snapshot_date"] for p in pairs)
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(STATIC, OUT)
    (OUT / "data").mkdir()
    shutil.copy(update.REPOS, OUT / "data/repos.csv")
    records = [{"repo": e["repo"], "url": r["url"], "category": c["title_en"], "category_zh": c["title"],
                "author": e["author"], "stars": int(r["stars"]), "forks": int(r["forks"]),
                "created_at": r["created_at"], "pushed_at": r["pushed_at"], "license": r["license"],
                "archived": str(r["archived"]) == "True", "evidence": e["evidence"], "notes_zh": e["note"],
                "notes_en": e["note_en"]} for e, r, c in pairs]
    (OUT / "data/repos.json").write_text(json.dumps(
        {"snapshot_date": date, "license": "CC-BY-4.0", "source": BASE, "repositories": records},
        ensure_ascii=False, indent=1), encoding="utf-8")
    author = {"@type": "Person", "name": "qilaidev", "url": "https://github.com/qilaidev"}
    urls = []

    def write(lang, slug, *args, **kw):
        path = OUT / ("en" if lang == "en" else "") / slug / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page(lang, slug, *args, date, **kw), encoding="utf-8")
        urls.append(url(lang, slug))

    for lang, code in LANGS.items():
        t, zh = T[lang], lang == "zh"
        name = "title" if zh else "title_en"
        readme = update.READMES[lang].read_text(encoding="utf-8")
        intro = readme[readme.index("**大模型越狱**" if zh else "**An LLM jailbreak**"):].split("\n\n")[0]
        faq_md = section(readme, "常见问题" if zh else "FAQ")
        faq = [(q.strip(), markdown(a, lang, cats)) for q, a in
               re.findall(r"^### (.+?)\n(.*?)(?=^### |\Z)", faq_md, re.MULTILINE | re.DOTALL)]
        index = "".join(
            f'<li><a href="{url(lang, c["slug"])}">{esc(c[name])}</a> <span>{len(c["entries"])}</span></li>'
            for c in cats)
        options = "".join(f'<option value="{c["id"]}">{esc(c[name])}</option>' for c in cats)
        grades = "".join(f'<option value="{g}">{t["ev"]} {g}</option>' for g in "ABCD")
        listing = "\n".join(row(e, r, c, lang, cats, True) for e, r, c in pairs)
        body = f"""<h1>{esc(t['h1'])}</h1>
<div class="lead">{markdown(intro, lang, cats)}</div>
<section aria-labelledby="cats"><h2 id="cats">{t['cats']}</h2><ul class="index">{index}</ul></section>
<section aria-labelledby="dir"><h2 id="dir">{t['dir']}</h2>
<form id="filter" role="search" hidden>
<input type="search" name="q" placeholder="{t['search']}" aria-label="{t['search']}" autocomplete="off">
<select name="c" aria-label="{t['allcat']}"><option value="">{t['allcat']}</option>{options}</select>
<select name="e" aria-label="{t['allev']}"><option value="">{t['allev']}</option>{grades}</select>
<select name="s" aria-label="{t['sort']}"><option value="s">{t['bystars']}</option><option value="p">{t['bypush']}</option></select>
</form>
<p class="hint"><span id="count" role="status" data-t="{t['shown']}">{t['count'].format(total)}</span> · {t['evnote']}</p>
<ul class="repos" id="repos">
{listing}
</ul>
<p id="none" hidden>{t['none']}</p>
<button id="more" type="button" hidden>{t['more']}</button>
</section>
<section class="prose" aria-labelledby="find"><h2 id="find">{t['find']}</h2>
{markdown(section(readme, "主要结论" if zh else "Key findings"), lang, cats)}</section>
<section class="prose" aria-labelledby="faq"><h2 id="faq">{t['faq']}</h2>
{''.join(f'<h3>{esc(q)}</h3>{a}' for q, a in faq)}</section>
<script src="{BASE}app.js" defer></script>"""
        desc = t["desc"].format(total)
        dataset = {
            "@type": "Dataset", "@id": BASE + "#dataset",
            "name": "LLM Jailbreak Landscape" if not zh else "大模型越狱仓库数据集",
            "alternateName": "llm-jailbreak-landscape", "description": desc, "url": url(lang), "sameAs": REPO,
            "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True,
            "creator": author, "dateModified": date, "version": date, "inLanguage": ["zh-Hans", "en"],
            "keywords": ["LLM jailbreak", "大模型越狱", "破甲", "prompt injection", "abliteration", "AI red teaming",
                         "jailbreak benchmark", "LLM guardrails", "agent security"],
            "variableMeasured": ["stars", "forks", "license", "last push date", "evidence grade"],
            "distribution": [
                {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": BASE + "data/repos.csv"},
                {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": BASE + "data/repos.json"}]}
        write(lang, "", t["title"].format(total), desc, body, [
            {"@type": "WebSite", "@id": BASE + "#website", "name": t["site"], "url": url(lang),
             "inLanguage": code, "publisher": author}, dataset,
            {"@type": "FAQPage", "inLanguage": code, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                for q, a in faq]}])

        for c in cats:
            mine = [(e, r) for e, r, cat in pairs if cat is c]
            here, heading = url(lang, c["slug"]), c[name]
            text = c["intro" if zh else "intro_en"]
            others = "".join(f'<li><a href="{url(lang, o["slug"])}">{esc(o[name])}</a> '
                             f'<span>{len(o["entries"])}</span></li>' for o in cats if o is not c)
            body = f"""{crumb_html(lang, heading)}
<h1>{esc(heading)}</h1>
<div class="lead"><p>{esc(text)}</p></div>
<p class="hint">{t['count'].format(len(mine))} · {t['evnote']}</p>
<ul class="repos">
{''.join(row(e, r, c, lang, cats, False) for e, r in mine)}
</ul>
<section aria-labelledby="other"><h2 id="other">{t['other']}</h2><ul class="index">{others}</ul></section>"""
            write(lang, c["slug"], t["cattitle"].format(heading, len(mine)), c["desc" if zh else "desc_en"], body, [
                {"@type": "CollectionPage", "name": heading, "description": text, "url": here,
                 "inLanguage": code, "dateModified": date, "isPartOf": {"@id": BASE + "#website"},
                 "mainEntity": {"@type": "ItemList", "numberOfItems": len(mine), "itemListElement": [
                     {"@type": "ListItem", "position": n, "item": {
                         "@type": "SoftwareSourceCode", "name": e["repo"], "codeRepository": r["url"], "url": r["url"],
                         "description": plain(inline(e["note" if zh else "note_en"], lang, cats))}}
                     for n, (e, r) in enumerate(mine, 1)]}}, crumbs(lang, heading, here)])

        for slug, p in PAGES.items():
            label, heading, pdesc, titles = p[lang]
            single = len(titles) == 1
            parts = [markdown(("" if single else f"## {x}\n\n") + section(readme, x), lang, cats, -1 if single else 0)
                     for x in titles]
            body = (f'{crumb_html(lang, label)}\n<article class="prose"><h1>{esc(heading)}</h1>\n'
                    + "\n".join(parts) + "</article>")
            write(lang, slug, f"{heading} | {t['site']}", pdesc, body, [
                {"@type": "Article", "headline": heading, "description": pdesc, "url": url(lang, slug),
                 "inLanguage": code, "dateModified": date, "datePublished": "2026-12-25", "author": author,
                 "image": f"{BASE}og-{lang}.png", "isPartOf": {"@id": BASE + "#website"}},
                crumbs(lang, label, url(lang, slug))], active=slug)

    nf = page("zh", "", T["zh"]["nf"], T["zh"]["nfb"],
              "".join(f'<h1>{T[x]["nf"]}</h1><p>{T[x]["nfb"]} <a href="{url(x)}">{T[x]["home"]}</a></p>' for x in LANGS),
              [], date)
    nf = re.sub(r'<link rel="(canonical|alternate)".*?>\n', "", nf).replace("index, follow, max-snippet:-1, max-image-preview:large", "noindex")
    (OUT / "404.html").write_text(nf, encoding="utf-8")
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{date}</lastmod></url>\n" for u in urls) + "</urlset>\n",
        encoding="utf-8")
    listed = "\n".join(f"- [{c['title_en']} / {c['title']}]({url('en', c['slug'])}): {len(c['entries'])} repositories. "
                       f"{c['intro_en']}" for c in cats)
    more = "\n".join(f"- [{p['en'][1]}]({url('en', s)}): {p['en'][2]}" for s, p in PAGES.items())
    (OUT / "llms.txt").write_text(f"""# LLM Jailbreak Landscape / 大模型越狱（破甲）仓库导航

> {T['en']['desc'].format(total)} Bilingual (English and Simplified Chinese). Snapshot {date}. CC BY 4.0.

Descriptions are based on READMEs, file structure and papers. No tool was run and no prompt was verified. Stars measure attention, not effectiveness. The site contains no working jailbreak prompts.

Cite as: qilaidev, LLM Jailbreak Landscape, snapshot {date}, {BASE}

## Categories

{listed}

## Analysis

{more}

## Data

- [CSV]({BASE}data/repos.csv): one row per repository
- [JSON]({BASE}data/repos.json): the same records with Chinese and English notes
- [Source repository]({REPO})
""", encoding="utf-8")
    verify(urls)


def verify(urls):
    errors, titles, descs = [], {}, {}
    known = set(urls)
    for u in urls:
        text = (OUT / u[len(BASE):] / "index.html").read_text(encoding="utf-8")
        title = html.unescape(re.search(r"<title>(.*?)</title>", text)[1])
        desc = html.unescape(re.search(r'name="description" content="(.*?)"', text)[1])
        for store, value, what in ((titles, title, "标题"), (descs, desc, "描述")):
            if value in store:
                errors.append(f"{what}重复：{u} 与 {store[value]}")
            store[value] = u
        if not 30 <= len(desc) <= 165:
            errors.append(f"描述长度 {len(desc)}：{u}")
        if len(re.findall(r"<h1[ >]", text)) != 1:
            errors.append(f"h1 数量不为 1：{u}")
        if f'<link rel="canonical" href="{u}">' not in text:
            errors.append(f"规范网址不符：{u}")
        for alt in re.findall(r'rel="alternate" hreflang="[^"]+" href="([^"]+)"', text):
            if alt not in known or f'href="{u}"' not in (OUT / alt[len(BASE):] / "index.html").read_text(encoding="utf-8"):
                errors.append(f"语言版本未互相指向：{u} 与 {alt}")
        json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.DOTALL)[1])
        ids = re.findall(r'\sid="([^"]+)"', text)
        errors += [f"id 重复：{u}#{x}" for x in {x for x in ids if ids.count(x) > 1}]
        for href in re.findall(rf'(?:href|src)="{re.escape(BASE)}([^"]*)"', text):
            path, _, frag = urllib.parse.unquote(href).partition("#")
            target = OUT / path / "index.html" if not path or path.endswith("/") else OUT / path
            if not target.exists() or (frag and f'id="{frag}"' not in target.read_text(encoding="utf-8")):
                errors.append(f"站内链接失效：{u} 指向 {href}")
        if update.HIDDEN.search(text):
            errors.append(f"含不可见字符：{u}")
    print(f"已生成 {len(urls)} 页，错误 {len(errors)}")
    if errors:
        sys.exit("\n".join(errors))


def ping():
    key = next(p.stem for p in STATIC.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
    urls = re.findall(r"<loc>(.*?)</loc>", (OUT / "sitemap.xml").read_text(encoding="utf-8"))
    body = json.dumps({"host": urllib.parse.urlparse(BASE).netloc, "key": key,
                       "keyLocation": f"{BASE}{key}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", body,
                                 {"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        print(f"IndexNow 返回 {resp.status}，提交 {len(urls)} 个网址")


if __name__ == "__main__":
    ping() if sys.argv[1:] == ["ping"] else build()
