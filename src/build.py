"""Builds the home page, case studies and articles in English (root), German (de/) and Chinese (zh/).
Run: python3 src/build.py [outdir]. After changing a Chinese heading: python3 src/build.py --font."""
import datetime, email.utils, html, json, pathlib, re, sys, urllib.parse, urllib.request
sys.dont_write_bytecode = True
from about import ABOUT
from content import PAGES, UI
from cv import CERTS, CHART, CV, EDU, END, INTERN, PAPERS, SCORES, START, THESIS, WORK
SRC = pathlib.Path(__file__).parent
MAIL = "davidzha712@gmail.com"
SITE = "https://davidzha712.github.io/"
ADDRESS = []  # lines, optional
PHONE = ""  # optional
L = {
"en": dict(path="", name="English", stop="Pause motion", short="EN",
  title="Yu Zha, Senior AI & Data Platform Architect", desc="Yu Zha is a Senior AI & Data Platform Architect in Germany. He designs AI platforms, data and BI platforms, and web applications, and builds them end to end.",
  skip="Skip to work", nav="Main", langs="Language", n1="Work", n2="About", start="Where to start", o1="Who I am and how I got here.", o2="Short notes on decisions and their price.", o3="Two products of my own, Dolmo and SellMate AI.", open="Menu", n3="Contact",
  h1a="Systems that", h1b="still work on Monday.", who="Yu Zha, Senior AI & Data Platform Architect.", sub="I design AI platforms, data warehouses and web applications, then build them and keep them running.",
  cta="See the work", cta2="Write to me",
  f1="LLM platform on company-owned hardware", f2="Central data warehouse for sales, marketing and logistics", f3="Web applications from the API to the interface",
  sayl="How I work", say="I put language models on hardware the company owns, give every department one set of numbers, and build the interfaces people open every day.",
  w1="AI platforms that stay in the house", w1p="Language models on company hardware, behind one gateway that handles access, routing and budgets. Applications get one stable interface, whichever model runs behind it.",
  w2="One data model behind every decision", w2p="Marketing, sales and logistics meet in one warehouse that feeds management dashboards and live operations screens. The goal is one definition per number.",
  w3="Web applications, front to back", w3p="React, Next.js and SvelteKit on the front, FastAPI, PostgreSQL and Redis behind it. Sign-in, permissions, model calls and failure states are part of the design from the first sketch.",
  a1="Yu Zha in an oversized black T-shirt, hands in pockets", a3="Yu Zha sitting on a black cube in a denim jacket",
  exp="Experience", now="2026 to now", to="to",
  e1="Company-wide AI and data architecture", c1="E-commerce group in Berlin, active in several countries",
  e2="Client architecture for AI and data platforms", c2="AI consultancy near Cologne, Google Cloud Premier Partner. Projects on Google Cloud, Azure and IBM Cloud",
  e3="Multimodal AI system, from research to internal product", c3="Construction group in Germany. 85.6% accuracy for subcategories, against 75.2% for the commercial product",
  e4="Data centre and enterprise infrastructure", c4="International data integration software company, Beijing",
  e5="First machine learning work, from image processing", c5="Beijing University of Technology. Gait recognition with a depth camera, published at an IEEE conference",
  pub="Research and degrees", p1="First author, CIB W78, Marrakesh", p2="IEEE ICCC, Chengdu", d1="M.Sc. Applied Computer Science", u1="Ruhr University Bochum", d2="B.Sc. Internet of Things Engineering", u2="Beijing University of Technology",
  n4='Writing', wr='Notes from the work', wrm='More on LinkedIn', 
  n5="Products", cs="Case studies", csp="What the problem was, what I decided and what I left out.", more="Read the case study", pr="My products", pd="Translated subtitles over any call, film or lecture. Publicly available for Macs with Apple silicon.", ps="Photos from the phone become a drafted marketplace listing, which a browser extension fills in. You check it before it goes live.", pa="Read more", pb="Visit sellmate.store", ad="Dolmo caption panel translating a German sentence into Chinese", asm="SellMate AI browser extension next to its product promise",
  end="Let’s talk systems.", leg="Legal notice and privacy"),
"de": dict(path="de/", name="Deutsch", stop="Animation anhalten", short="DE",
  title="Yu Zha, Senior AI & Data Platform Architect", desc="Yu Zha ist Senior AI & Data Platform Architect in Deutschland. Er entwirft KI-Plattformen, Daten- und BI-Plattformen sowie Webanwendungen und setzt sie durchgängig um.",
  skip="Direkt zu den Projekten", nav="Hauptnavigation", langs="Sprache", n1="Projekte", n2="Über mich", start="Einstieg", o1="Wer ich bin und wie ich hierher kam.", o2="Kurze Notizen über Entscheidungen und ihren Preis.", o3="Zwei eigene Produkte: Dolmo und SellMate AI.", open="Menü", n3="Kontakt",
  h1a="Systeme, die", h1b="montags noch laufen.", who="Yu Zha, Senior AI & Data Platform Architect.", sub="Ich entwerfe KI-Plattformen, Data Warehouses und Webanwendungen, baue sie und halte sie am Laufen.",
  cta="Projekte ansehen", cta2="Schreiben Sie mir",
  f1="LLM-Plattform auf eigener Hardware", f2="Zentrales Data Warehouse für Vertrieb, Marketing und Logistik", f3="Webanwendungen von der API bis zur Oberfläche",
  sayl="Wie ich arbeite", say="Ich bringe Sprachmodelle auf Hardware, die dem Unternehmen gehört, gebe allen Abteilungen dieselben Zahlen und baue die Oberflächen, die täglich genutzt werden.",
  w1="KI-Plattformen, die im Haus bleiben", w1p="Sprachmodelle auf eigener Hardware, hinter einem Gateway für Zugang, Routing und Budgets. Anwendungen bekommen eine stabile Schnittstelle, egal welches Modell dahinter läuft.",
  w2="Ein Datenmodell hinter jeder Entscheidung", w2p="Marketing, Vertrieb und Logistik laufen in einem Warehouse zusammen, das Management-Dashboards und operative Live-Ansichten speist. Das Ziel: eine Definition je Zahl.",
  w3="Webanwendungen, von vorn bis hinten", w3p="Vorn React, Next.js und SvelteKit, dahinter FastAPI, PostgreSQL und Redis. Anmeldung, Rechte, Modellaufrufe und Fehlerfälle gehören vom ersten Entwurf an dazu.",
  a1="Yu Zha in weitem schwarzem T-Shirt, Hände in den Taschen", a3="Yu Zha sitzt in Jeansjacke auf einem schwarzen Würfel",
  exp="Berufserfahrung", now="seit 2026", to="bis",
  e1="Unternehmensweite KI- und Datenarchitektur", c1="E-Commerce-Gruppe in Berlin, in mehreren Ländern aktiv",
  e2="Kundenarchitekturen für KI- und Datenplattformen", c2="KI-Beratung bei Köln, Google Cloud Premier Partner. Projekte auf Google Cloud, Azure und IBM Cloud",
  e3="Multimodales KI-System, von der Forschung zum internen Produkt", c3="Bauunternehmensgruppe in Deutschland. 85,6 % Genauigkeit bei den Unterklassen, gegenüber 75,2 % beim kommerziellen Produkt",
  e4="Rechenzentrum und Unternehmensinfrastruktur", c4="Internationaler Softwareanbieter für Datenintegration, Peking",
  e5="Einstieg ins maschinelle Lernen über die Bildverarbeitung", c5="Beijing University of Technology. Gangerkennung mit einer Tiefenkamera, veröffentlicht auf einer IEEE-Konferenz",
  pub="Forschung und Studium", p1="Erstautor, CIB W78, Marrakesch", p2="IEEE ICCC, Chengdu", d1="M.Sc. Angewandte Informatik", u1="Ruhr-Universität Bochum", d2="B.Sc. Internet of Things Engineering", u2="Beijing University of Technology",
  n4='Texte', wr='Notizen aus der Praxis', wrm='Mehr auf LinkedIn', 
  n5="Produkte", cs="Fallstudien", csp="Was das Problem war, wie ich entschieden und was ich weggelassen habe.", more="Fallstudie lesen", pr="Meine Produkte", pd="Übersetzte Untertitel über jedem Anruf, Film oder Vortrag. Öffentlich verfügbar für Macs mit Apple-Chip.", ps="Aus Handyfotos entsteht ein Entwurf für eine Marktplatz-Anzeige, den eine Browser-Erweiterung einträgt. Vor dem Veröffentlichen prüfen Sie ihn.", pa="Mehr dazu", pb="sellmate.store öffnen", ad="Untertitel-Fenster von Dolmo übersetzt einen deutschen Satz ins Chinesische", asm="Browser-Erweiterung von SellMate AI neben dem Produktversprechen",
  end="Sprechen wir über Systeme.", leg="Impressum und Datenschutz"),
"zh": dict(path="zh/", name="中文", stop="暂停动效", short="中文",
  title="Yu Zha，高级 AI 与数据平台架构师", desc="Yu Zha，常驻德国的高级 AI 与数据平台架构师，设计并落地 AI 平台、数据与 BI 平台和 Web 应用。",
  skip="跳到项目", nav="主导航", langs="语言", n1="项目", n2="关于我", start="从这里开始", o1="我是谁，怎么走到今天。", o2="短笔记：每个决定，和它的代价。", o3="我自己做的两个产品：Dolmo 和 SellMate AI。", open="菜单", n3="联系",
  h1a="到了周一早上，", h1b="系统依然在运行。", who="Yu Zha，高级 AI 与数据平台架构师。", sub="我设计 AI 平台、数据仓库和 Web 应用，亲手建成，并让它们稳定运行。",
  cta="看项目", cta2="给我写信",
  f1="跑在自有硬件上的企业大模型平台", f2="覆盖销售、市场和物流的中央数据仓库", f3="从 API 到界面的完整 Web 应用",
  sayl="我的工作方式", say="我把大模型部署在企业自己的硬件上，让所有部门看同一套数字，也把每天要用的界面做好。",
  w1="留在企业内部的 AI 平台", w1p="大模型跑在企业自己的硬件上，由统一网关管理准入、路由和预算。不管背后换成哪个模型，应用面对的都是同一个稳定接口。",
  w2="所有决策，同一套数据模型", w2p="市场、销售和物流汇入同一个数据仓库，支撑管理驾驶舱和实时运营看板。目标是每个数字只有一种定义。",
  w3="从前端到后端的 Web 应用", w3p="前端用 React、Next.js 和 SvelteKit，后端用 FastAPI、PostgreSQL 和 Redis。登录、权限、模型调用和异常处理，从第一张草图就纳入设计。",
  a1="Yu Zha 身穿宽松黑色 T 恤，双手插袋", a3="Yu Zha 身穿牛仔外套，坐在黑色方块上",
  exp="工作经历", now="2026 年至今", to="至",
  e1="企业级 AI 与数据架构", c1="柏林一家跨国经营的电商集团",
  e2="面向客户的 AI 与数据平台架构", c2="科隆附近的 AI 咨询公司，Google Cloud Premier Partner。项目覆盖 Google Cloud、Azure 和 IBM Cloud",
  e3="多模态 AI 系统，从研究到内部产品", c3="德国建筑集团。子类准确率 85.6%，市面商业产品为 75.2%",
  e4="数据中心与企业基础设施", c4="国际数据集成软件公司，北京",
  e5="从图像处理开始做机器学习", c5="北京工业大学。用深度相机识别人的步态，论文发表在 IEEE 会议上",
  pub="研究与学历", p1="第一作者，CIB W78，马拉喀什", p2="IEEE ICCC，成都", d1="应用计算机科学硕士", u1="波鸿鲁尔大学", d2="物联网工程学士", u2="北京工业大学",
  n4='文章', wr='实践笔记', wrm='在 LinkedIn 查看更多', 
  n5="产品", cs="架构案例", csp="当时的问题是什么，我怎么决定，又放弃了什么。", more="阅读案例", pr="我的产品", pd="给通话、电影或课程叠加翻译字幕。已公开发布 Apple 芯片 Mac 版。", ps="用手机拍照，AI 起草交易平台的商品信息，再由浏览器插件填好，发布前由你确认。", pa="了解更多", pb="访问 sellmate.store", ad="Dolmo 字幕面板把一句德语翻译成中文", asm="SellMate AI 浏览器插件与产品介绍",
  end="聊聊你的系统。", leg="网站经营者信息与隐私说明"),
}
e = html.escape
LANG = {"zh": "zh-Hans"}
fill = lambda name, v: re.sub(r"\{\{(\w+)\}\}", lambda m: v[m.group(1)], (SRC / name).read_text())
def write(p, text):
    p.parent.mkdir(exist_ok=True, parents=True); p.write_text(text); return text
def para(x):
    """Text to HTML, with `code` in backticks."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", e(x))
def sections(body):
    return "".join("<section>" + (f"<h2>{e(h)}</h2>" if h else "") + "<div>" + "".join(f"<p>{para(x)}</p>" for x in ps) + "</div></section>" for h, ps in body)
def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
PERSON = {"@type": "Person", "@id": SITE + "#me", "name": "Yu Zha", "url": SITE, "sameAs": ["https://www.linkedin.com/in/yuzha", "https://github.com/davidzha712"]}
def common(code, sub):
    """Links that depend on language and depth. sub is "" for the home page or e.g. "work/dolmo/"."""
    d = L[code]; root = "../" * (d["path"] + sub).count("/")
    top = "" if not sub else root + d["path"] or "./"; here = lambda s: ' aria-current="page"' if s == sub else ""
    links = [(top + "#cases", d["n1"], ""), (top + "#products", d["n5"], "")] + [(top + s, name, here(s)) for s, name in (("notes/", d["n4"]), ("about/", d["n2"]), ("cv/", CV[code]["nav"]))] + [(top + "#contact", d["n3"], "")]
    menu = f'<nav class="menu" aria-label="{e(d["nav"])}"><button class="pill" type="button" popovertarget="menu">{e(d["open"])}</button><div class="pill links" id="menu" popover onclick="event.target.closest(\'a\')&&this.hidePopover()">' + "".join(f'<a href="{u}"{cur}>{e(name)}</a>' for u, name, cur in links) + "</div></nav>"
    return {k: e(x) for k, x in d.items()} | dict(menu=menu, navcss=(SRC / "nav.css").read_text(), lang=LANG.get(code, code), root=root, home=(root + d["path"]) or "./", mail=MAIL, site=SITE, url=SITE + d["path"] + sub, ld="", feed=f'{SITE}{d["path"]}notes/feed.xml',
        alts="\n".join(f'<link rel="alternate" hreflang="{LANG.get(c, c)}" href="{SITE}{x["path"]}{sub}">' for c, x in L.items()) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{sub}">',
        switch="".join(f'<a href="{(root + x["path"] + sub) or "./"}" lang="{c}" aria-label="{x["name"]}"' + (' aria-current="page"' if c == code else "") + f'>{x["short"]}</a>' for c, x in L.items()))
def legal(out):
    write(out / "impressum/index.html", fill("legal.html", dict(site=SITE, mail=MAIL, address="".join("<br>" + e(x) for x in ADDRESS),
        phone_de=f"<br>Telefon: {e(PHONE)}" if PHONE else "", phone_en=f"<br>Phone: {e(PHONE)}" if PHONE else "")))
def home(code, out):
    v = common(code, "")
    v["ld"] = ld({"@context": "https://schema.org", "@type": "ProfilePage", "url": v["url"], "inLanguage": v["lang"], "mainEntity": PERSON | {
        "jobTitle": "Senior AI & Data Platform Architect", "description": L[code]["desc"], "image": SITE + "og.jpg", "knowsLanguage": ["zh", "en", "de"]}})
    v["cases"] = "".join(f'<li><a href="work/{p["slug"]}/"><h3>{e(p[code]["t"])}</h3><p>{e(p[code]["d"])}</p></a></li>' for p in PAGES if p["kind"] == "work")
    notes = [p for p in PAGES if p["kind"] == "notes"]
    v["cards"] = "".join(f'<li><a class="card" href="notes/{p["slug"]}/"><img src="{v["root"]}{p["img"]}" width="1200" height="800" loading="lazy" alt=""><h3>{e(p[code]["t"])}</h3><p>{e(p[code]["d"])}</p></a></li>' for p in notes if "img" in p)
    v["latest"] = rows(code, [p for p in notes if "img" not in p][:3], "notes/", "h3"); v["all"] = e(UI[code]["all"]); v["full"] = e(CV[code]["full"])
    return write(out / L[code]["path"] / "index.html", fill("template.html", v))
def rows(code, pages, base, tag):
    return "".join(f'<li><a href="{base}{p["slug"]}/"><time datetime="{p["date"]}">{p["date"]}</time><{tag}>{e(p[code]["t"])}</{tag}><p>{e(p[code]["d"])}</p></a></li>' for p in pages)
def index(code, out):
    u, sub = UI[code], "notes/"
    v = common(code, sub) | dict(t=e(u["all"]), d=e(u["alld"]), hometxt=e(u["home"]), facts="", pic="", wave=" wave", after="",
        main='<ol class="list">' + rows(code, [p for p in PAGES if p["kind"] == "notes"], "", "h2") + "</ol>")
    return write(out / L[code]["path"] / sub / "index.html", fill("page.html", v))
def feed(code, out):
    d = L[code]; base = f'{SITE}{d["path"]}notes/'
    items = "".join(f'\n<item><title>{e(p[code]["t"])}</title><link>{base}{p["slug"]}/</link><guid>{base}{p["slug"]}/</guid><pubDate>'
        + email.utils.format_datetime(datetime.datetime.fromisoformat(p["date"] + "T00:00:00+00:00")) + f'</pubDate><description>{e(p[code]["d"])}</description></item>' for p in PAGES if p["kind"] == "notes")
    write(out / d["path"] / "notes/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Yu Zha: {e(UI[code]["all"])}</title><link>{base}</link>'
        f'<description>{e(UI[code]["alld"])}</description><language>{LANG.get(code, code)}</language><atom:link href="{base}feed.xml" rel="self" type="application/rss+xml"/>{items}\n</channel></rss>\n')
def page(code, p, out):
    c, u, sub = p[code], {k: e(x) for k, x in UI[code].items()}, f'{p["kind"]}/{p["slug"]}/'
    same = [x for x in PAGES if x["kind"] == p["kind"]]; n = same[(same.index(p) + 1) % len(same)]
    v = common(code, sub) | dict(t=e(c["t"]), d=e(c["d"]), hometxt=u["home"], wave="" if "img" in p else " wave")
    v["ld"] = ld({"@context": "https://schema.org", "@type": "BlogPosting" if p["kind"] == "notes" else "Article", "headline": c["t"], "description": c["d"], "url": v["url"], "inLanguage": v["lang"],
        "image": SITE + p.get("img", "og.jpg"), "author": PERSON} | ({"datePublished": p["date"]} if "date" in p else {}))
    v["facts"] = '<ul class="facts">' + "".join(f"<li>{e(x)}</li>" for x in c.get("facts") or [p["date"]]) + "</ul>"
    v["pic"] = f'<img class="pic" src="{v["root"]}{p["img"]}" width="1200" height="800" alt="">' if "img" in p else ""
    lanes = "".join(f'<li style="--i:{i}">' + (f"<h3>{e(name)}</h3>" if name else "") + "<ul>" + "".join(f'<li class="hot">{e(x[1:])}</li>' if x[0] == "*" else f"<li>{e(x)}</li>" for x in nodes) + "</ul></li>" for i, (name, nodes) in enumerate(c["lanes"]))
    bare = "" if c["lanes"] and c["lanes"][0][0] else " bare"
    dia = f'<section class="dia"><h2>{u["flow"]}</h2><ol class="flow{bare}">{lanes}</ol></section>' if lanes else ""
    num = lambda x: (f"{x}".replace(".", ",") + " %") if code == "de" else f"{x}%"
    bars = "" if "bars" not in p else '<section class="bars"><figure>' + "".join(f'<div><h3>{e(c["barl"][i])}</h3><dl><dt>{e(c["barl"][2])}</dt><dd class="us" style="--v:{a}">{num(a)}</dd><dt>{e(c["barl"][3])}</dt><dd style="--v:{b}">{num(b)}</dd></dl></div>' for i, (a, b) in enumerate(p["bars"])) + f'<figcaption>{e(c["barl"][4])}</figcaption></figure></section>'
    body = sections(c["body"])
    plain = "" if c["body"][0][0] else " plain"
    link = f'<a class="btn a" href="{e(p["link"][0])}">{e(p["link"][1][code])}</a>' if "link" in p else ""
    allb = f'<a class="btn b" href="../">{u["all"]}</a>' if p["kind"] == "notes" else ""
    v["main"] = f'{dia}{bars}<article class="txt{plain}">{body}</article><div class="act"><div class="btns">{link}{allb}<a class="btn b" href="mailto:{MAIL}">{u["mailq"]}</a></div></div>'
    v["after"] = f'<a class="next" href="../{n["slug"]}/"><span>{u["next"]}</span><h2>{e(n[code]["t"])}</h2></a>'
    return write(out / L[code]["path"] / sub / "index.html", fill("page.html", v))
def about(code, out):
    a = ABOUT[code]; sub = "about/"
    v = common(code, sub) | dict(t=e(a["t"]), d=e(a["d"]), hometxt=e(UI[code]["home"]), facts="", pic="", wave=" wave", after="")
    v["main"] = '<article class="txt">' + sections(a["body"]) + f'</article><div class="act"><div class="btns"><a class="btn a" href="mailto:{MAIL}">{v["cta2"]}</a></div></div>'
    return write(out / L[code]["path"] / sub / "index.html", fill("page.html", v))
def marks(x):
    """Text to HTML, with [[skill]] or [[shown|skill]] marked for the skill buttons."""
    return re.sub(r"\[\[([^]|]+)(?:\|([^]]+))?\]\]", lambda m: f'<span data-k="{m[2] or m[1]}">{m[1]}</span>', e(x))
def number(code, x):
    return f"{x}".replace(".", ",") if code == "de" else f"{x}"
def chart(code):
    """Both results of the paper on one axis from 70 to 90 percent."""
    c = CV[code]; pct = lambda x: number(code, x) + ("\u00a0%" if code == "de" else "%"); at = lambda x: round((x - 70) * 5, 1); said = lambda x: f'<span class="vh">{e(x)}: </span>'
    rows = "".join(f'<div class="row"><span>{e(name)}</span><div class="track" style="--g:{round(at(us) - at(them), 1)}"><span class="diff" style="--p:{at(them)}"></span><span class="them" style="--p:{at(them)}"><em class="num">{said(c["them"])}{pct(them)}</em></span>'
        f'<span class="us" style="--p:{at(us)}"><em class="num">{said(c["us"])}{pct(us)}</em></span></div><strong class="num">+{number(code, round(us - them, 1))}<small> {e(c["points"])}</small></strong></div>' for name, (us, them) in zip(c["rows"], SCORES))
    return f'<figure class="gap"><figcaption>{e(c["chart"])}</figcaption><p class="key"><span><i class="on"></i>{e(c["us"])}</span><span><i></i>{e(c["them"])}</span></p>{rows}<div class="axis num" aria-hidden="true">' + "".join(f"<span>{pct(x)}</span>" for x in (70, 80, 90)) + "</div></figure>"
def cv(code, out):
    c, sub = CV[code], "cv/"; at = lambda x: round((x - START) / (END - START) * 100, 2); when = lambda d: at(int(d[:4]) + (int(d[5:]) - 1) / 12)
    v = common(code, sub) | {k: e(x) for k, x in c.items() if isinstance(x, str)} | dict(all=e(UI[code]["all"]), start=str(START), end=str(END))
    v["idle"], v["used"] = (json.dumps(c[k], ensure_ascii=False).replace("<", "\\u003c") for k in ("idle", "used"))
    v["ld"] = ld({"@context": "https://schema.org", "@type": "ProfilePage", "url": v["url"], "inLanguage": v["lang"], "mainEntity": PERSON | {"jobTitle": c["role"], "description": c["d"], "knowsLanguage": ["zh", "en", "de"]}})
    v["scale"] = "".join(f'<span class="tick num{"" if y % 3 == 0 else " odd"}" style="--a:{at(y)}">{y}</span>' for y in range(int(START) + 1, END))
    for name, items in (("work", WORK), ("intern", INTERN), ("edu", EDU)):
        assert len(items) == len(c[name]), "translations differ in structure: cv " + name
        jobs = []
        for (key, a, b, row), (label, date, title, org, points) in zip(items, c[name]):
            if row: v["scale"] += f'<a class="span {row}" href="#{key}" style="--a:{when(a)};--b:{when(b)}" aria-label="{e(title)}">{e(label)}</a>'
            body = [f'{e(c["thesis"])} <cite lang="en">{e(THESIS)}</cite>' if x == "THESIS" else marks(x) for x in points]
            body = ("<ul>" + "".join(f"<li>{x}</li>" for x in body) + "</ul>") if name == "work" else "".join(f"<p>{x}</p>" for x in body)
            jobs.append(f'<article class="job" id="{key}"' + (f' data-from="{a}" data-to="{b}" data-l="{e(label)}"' if a else "") + f'><time datetime="{a or date}">{e(date)}</time><h3>{e(title)}</h3>' + (f'<p class="org">{e(org)}</p>' if org else "") + body + (chart(code) if key == CHART else "") + "</article>")
        v[name] = "".join(jobs)
    v["papers"] = "".join(f'<li><a href="{u}" lang="en">{e(t)}</a><span>{e(by)}</span></li>' for u, t, by in PAPERS)
    v["certs"] = "".join(f"<li>{e(t)}<span>{e(by)}, {e(date)}</span></li>" for (t, by), date in zip(CERTS, c["dates"], strict=True))
    v["skills"], v["langlist"] = ("".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in c[k]) for k in ("skills", "langs"))
    return write(out / L[code]["path"] / sub / "index.html", fill("cv.html", v))
def main(out=".", font=False):
    out = pathlib.Path(out)
    for group in [list(L.values()), list(ABOUT.values()), list(CV.values()), *[[p[c] for c in L] for p in PAGES]]:
        assert len({frozenset(d) for d in group}) == 1, "translations differ in keys"
    for p in PAGES:
        assert len({(len(p[c]["lanes"]), tuple(len(x[1]) for x in p[c]["lanes"]), len(p[c]["body"])) for c in L}) == 1, "translations differ in structure: " + p["slug"]
    zh = ""
    for code in L:
        pages = [home(code, out), index(code, out), about(code, out), cv(code, out)] + [page(code, p, out) for p in PAGES]
        if code == "zh": zh = "".join(pages)
        feed(code, out)
    legal(out); write(out / "404.html", fill("404.html", dict(site=SITE)))
    urls = [x["path"] + s for x in L.values() for s in ["", "notes/", "about/", "cv/"] + [f'{p["kind"]}/{p["slug"]}/' for p in PAGES]]
    write(out / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"\n<url><loc>{SITE}{u}</loc></url>" for u in urls) + "\n</urlset>\n")
    write(out / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    # The Chinese heading font only contains the characters the headings use.
    need = set("".join(re.findall(r'<(?:h[123]|p class="say")[^>]*>(.*?)</(?:h[123]|p)>', zh, re.S))) | set("，。：？")
    need = "".join(sorted(ch for ch in need if ord(ch) > 0x2E7F)); have = out / "v/noto-sc.txt"
    if font:
        ask = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"}), timeout=30).read()
        css = ask("https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@700&text=" + urllib.parse.quote(need)).decode()
        (out / "v/noto-sc.woff2").write_bytes(ask(re.search(r"url\(([^)]+)\)", css)[1])); have.write_text(need)
    missing = set(need) - set(have.read_text()); assert not missing, f"heading font lacks {missing}, run --font"
    print(len(urls), "pages")
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; main(*a, font="--font" in sys.argv)
