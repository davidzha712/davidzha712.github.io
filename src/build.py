"""Builds en (root), de/ and zh/ pages from one template. Run: python3 build.py <template> <outdir>"""
import html, pathlib, re, sys
MAIL = "davidzha712@gmail.com"
SITE = "https://davidzha712.github.io/"
ADDRESS = []  # lines, optional
PHONE = ""  # optional
L = {
"en": dict(path="", name="English", short="EN",
  title="Yu Zha, Senior AI & Data Platform Architect", desc="Yu Zha is a Senior AI & Data Platform Architect in Germany. He designs AI platforms, data and BI platforms, and web applications, and builds them end to end.",
  skip="Skip to work", nav="Main", langs="Language", n1="Work", n2="Record", n3="Contact",
  role="Senior AI & Data Platform Architect", sub="AI platforms, data and BI, web applications. I design the whole system, then build it and keep it running.",
  f1="On-premise LLM platform on an NVIDIA DGX cluster", f2="Central data warehouse for sales, marketing and logistics", f3="Web applications from the API to the interface",
  sayl="How I work", say="Good architecture is what still works on Monday. I put language models on hardware the company owns, give every department one set of numbers, and build the interfaces people open every day.",
  w1="AI platforms that stay in the house", w1p="Kubernetes, GitOps and vLLM on a DGX cluster. One OpenAI-compatible gateway handles routing, budgets and failover. The company assistant uses single sign-on, role-based access and a knowledge base per department.",
  w2="One data model behind every decision", w2p="SQL Server, dbt and Airflow with a real-time layer. Advertising, web analytics, sales and logistics meet in one warehouse that feeds management dashboards and live operations screens.",
  w3="Web applications, front to back", w3p="React, Next.js and SvelteKit on the front, FastAPI, PostgreSQL and Redis behind it. Sign-in, permissions, model calls and failure states are part of the design from the first sketch.",
  a0="Yu Zha in a black leather jacket and white T-shirt", a1="Yu Zha in an oversized black T-shirt, hands in pockets", a2="Yu Zha adjusting the collar of a black technical jacket", a3="Yu Zha sitting on a black cube in a denim jacket",
  exp="Experience", now="2026 to now", to="to",
  e1="Company-wide AI and data architecture", c1="E-commerce group in Berlin, active in several countries",
  e2="Client architecture for AI and data platforms", c2="AI consultancy near Cologne, Google Cloud Premier Partner. Projects on Google Cloud, Azure and IBM Cloud",
  e3="Multimodal AI system, from research to internal product", c3="Construction group with a history of more than 140 years. Classification accuracy up by 20%",
  e4="Data centre and enterprise infrastructure", c4="International data integration software company, Beijing",
  pub="Research and degrees", p1="First author, CIB W78, Marrakesh", p2="IEEE ICCC, Chengdu", d1="M.Sc. Applied Computer Science", u1="Ruhr University Bochum", d2="B.Sc. Internet of Things Engineering", u2="Beijing University of Technology",
  n4='Writing', wr='Notes from the work', wrm='More on LinkedIn', t1='Fair queues are part of the platform', x1='One heavy user should never turn a shared LLM gateway into a waiting room for everyone else.', t2='Approve the action, not the wording', x2='If an AI agent can change its request after the review, the review protected nothing.', t3='Exact numbers and complete numbers', x3='Decimal precision and reconciliation catch different errors. A report needs to pass both.', t4='When real time is not worth it', x4='Streaming earns its place only if a decision cannot wait for the next batch.',
  end="Let’s talk systems.", leg="Legal notice and privacy"),
"de": dict(path="de/", name="Deutsch", short="DE",
  title="Yu Zha, Senior AI & Data Platform Architect", desc="Yu Zha ist Senior AI & Data Platform Architect in Deutschland. Er entwirft KI-Plattformen, Daten- und BI-Plattformen sowie Webanwendungen und setzt sie durchgängig um.",
  skip="Direkt zu den Projekten", nav="Hauptnavigation", langs="Sprache", n1="Projekte", n2="Werdegang", n3="Kontakt",
  role="Senior AI & Data Platform Architect", sub="KI-Plattformen, Daten und BI, Webanwendungen. Ich entwerfe das ganze System, baue es und halte es am Laufen.",
  f1="On-Premise-LLM-Plattform auf einem NVIDIA-DGX-Cluster", f2="Zentrales Data Warehouse für Vertrieb, Marketing und Logistik", f3="Webanwendungen von der API bis zur Oberfläche",
  sayl="Wie ich arbeite", say="Gute Architektur ist das, was am Montag noch läuft. Ich bringe Sprachmodelle auf Hardware, die dem Unternehmen gehört, gebe allen Abteilungen dieselben Zahlen und baue die Oberflächen, die täglich genutzt werden.",
  w1="KI-Plattformen, die im Haus bleiben", w1p="Kubernetes, GitOps und vLLM auf einem DGX-Cluster. Ein OpenAI-kompatibles Gateway regelt Routing, Budgets und Ausfallsicherheit. Der interne Assistent nutzt Single Sign-on, rollenbasierten Zugriff und eigene Wissensdatenbanken je Abteilung.",
  w2="Ein Datenmodell hinter jeder Entscheidung", w2p="SQL Server, dbt und Airflow mit Echtzeit-Layer. Werbung, Webanalyse, Vertrieb und Logistik laufen in einem Warehouse zusammen, das Management-Dashboards und operative Live-Ansichten speist.",
  w3="Webanwendungen, von vorn bis hinten", w3p="Vorn React, Next.js und SvelteKit, dahinter FastAPI, PostgreSQL und Redis. Anmeldung, Rechte, Modellaufrufe und Fehlerfälle gehören vom ersten Entwurf an dazu.",
  a0="Yu Zha in schwarzer Lederjacke und weißem T-Shirt", a1="Yu Zha in weitem schwarzem T-Shirt, Hände in den Taschen", a2="Yu Zha richtet den Kragen einer schwarzen Funktionsjacke", a3="Yu Zha sitzt in Jeansjacke auf einem schwarzen Würfel",
  exp="Berufserfahrung", now="seit 2026", to="bis",
  e1="Unternehmensweite KI- und Datenarchitektur", c1="E-Commerce-Gruppe in Berlin, in mehreren Ländern aktiv",
  e2="Kundenarchitekturen für KI- und Datenplattformen", c2="KI-Beratung bei Köln, Google Cloud Premier Partner. Projekte auf Google Cloud, Azure und IBM Cloud",
  e3="Multimodales KI-System, von der Forschung zum internen Produkt", c3="Baugruppe mit über 140 Jahren Geschichte. Klassifikationsgenauigkeit um 20 % gesteigert",
  e4="Rechenzentrum und Unternehmensinfrastruktur", c4="Internationaler Softwareanbieter für Datenintegration, Peking",
  pub="Forschung und Studium", p1="Erstautor, CIB W78, Marrakesch", p2="IEEE ICCC, Chengdu", d1="M.Sc. Angewandte Informatik", u1="Ruhr-Universität Bochum", d2="B.Sc. Internet of Things Engineering", u2="Beijing University of Technology",
  n4='Texte', wr='Notizen aus der Praxis', wrm='Mehr auf LinkedIn', t1='Faire Warteschlangen gehören zur Plattform', x1='Ein einzelner Vielnutzer darf ein gemeinsames LLM-Gateway nicht für alle anderen zum Wartezimmer machen.', t2='Die Aktion freigeben, nicht den Text', x2='Kann ein KI-Agent seine Anfrage nach der Prüfung noch ändern, hat die Prüfung nichts geschützt.', t3='Exakte Zahlen und vollständige Zahlen', x3='Dezimalgenauigkeit und Abgleich finden verschiedene Fehler. Ein Bericht muss beides bestehen.', t4='Wann sich Echtzeit nicht lohnt', x4='Streaming lohnt sich nur, wenn eine Entscheidung nicht auf den nächsten Batch warten kann.',
  end="Sprechen wir über Systeme.", leg="Impressum und Datenschutz"),
"zh": dict(path="zh/", name="中文", short="中文",
  title="Yu Zha，高级 AI 与数据平台架构师", desc="Yu Zha，常驻德国的高级 AI 与数据平台架构师，设计并落地 AI 平台、数据与 BI 平台和 Web 应用。",
  skip="跳到项目", nav="主导航", langs="语言", n1="项目", n2="经历", n3="联系",
  role="高级 AI 与数据平台架构师", sub="AI 平台、数据与 BI、Web 应用。我设计整套系统，亲手建成，并让它稳定运行。",
  f1="基于 NVIDIA DGX 集群的私有化大模型平台", f2="覆盖销售、市场和物流的中央数据仓库", f3="从 API 到界面的完整 Web 应用",
  sayl="我的工作方式", say="好的架构，周一早上依然在运行。我把大模型部署在企业自己的硬件上，让所有部门看同一套数字，也把每天要用的界面做好。",
  w1="留在企业内部的 AI 平台", w1p="在 DGX 集群上运行 Kubernetes、GitOps 和 vLLM。统一的 OpenAI 兼容网关负责路由、预算和故障切换。企业助手支持单点登录、按角色授权，每个部门有自己的知识库。",
  w2="所有决策，同一套数据模型", w2p="SQL Server、dbt 和 Airflow，加上实时层。广告、网站分析、销售和物流汇入同一个数据仓库，支撑管理驾驶舱和实时运营看板。",
  w3="从前端到后端的 Web 应用", w3p="前端用 React、Next.js 和 SvelteKit，后端用 FastAPI、PostgreSQL 和 Redis。登录、权限、模型调用和异常处理，从第一张草图就纳入设计。",
  a0="Yu Zha 身穿黑色皮夹克和白色 T 恤", a1="Yu Zha 身穿宽松黑色 T 恤，双手插袋", a2="Yu Zha 正在整理黑色机能外套的衣领", a3="Yu Zha 身穿牛仔外套，坐在黑色方块上",
  exp="工作经历", now="2026 年至今", to="至",
  e1="企业级 AI 与数据架构", c1="柏林一家跨国经营的电商集团",
  e2="面向客户的 AI 与数据平台架构", c2="科隆附近的 AI 咨询公司，Google Cloud Premier Partner。项目覆盖 Google Cloud、Azure 和 IBM Cloud",
  e3="多模态 AI 系统，从研究到内部产品", c3="拥有 140 多年历史的德国建筑集团。分类准确率提升 20%",
  e4="数据中心与企业基础设施", c4="国际数据集成软件公司，北京",
  pub="研究与学历", p1="第一作者，CIB W78，马拉喀什", p2="IEEE ICCC，成都", d1="应用计算机科学硕士", u1="波鸿鲁尔大学", d2="物联网工程学士", u2="北京工业大学",
  n4='文章', wr='实践笔记', wrm='在 LinkedIn 查看更多', t1='公平排队也是平台的一部分', x1='共用的大模型网关，不能因为一个重度用户就让其他人都排队等候。', t2='审批的是操作，不是文字', x2='如果 AI 智能体在审核之后还能改动请求，这次审核就形同虚设。', t3='数字要精确，也要完整', x3='小数精度和对账查的是两类错误，一份报表必须两关都过。', t4='什么时候不需要实时', x4='只有当决策等不到下一批数据时，流式处理才值得。',
  end="聊聊你的系统。", leg="网站经营者信息与隐私说明"),
}
def legal(tpl, out):
    v = dict(site=SITE, mail=MAIL, address="".join("<br>" + html.escape(x) for x in ADDRESS),
        phone_de=f"<br>Telefon: {html.escape(PHONE)}" if PHONE else "", phone_en=f"<br>Phone: {html.escape(PHONE)}" if PHONE else "")
    p = out / "impressum/index.html"; p.parent.mkdir(exist_ok=True, parents=True)
    p.write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: v[m.group(1)], tpl.with_name("legal.html").read_text()))
def main(tpl, out):
    t, out = pathlib.Path(tpl).read_text(), pathlib.Path(out)
    keys = [set(d) for d in L.values()]; assert all(k == keys[0] for k in keys), "translations differ in keys"
    for code, d in L.items():
        root = "../" if d["path"] else ""
        v = {k: html.escape(x) for k, x in d.items()} | dict(lang={"zh": "zh-Hans"}.get(code, code), root=root, mail=MAIL, site=SITE, url=SITE + d["path"],
            alts="\n".join(f'<link rel="alternate" hreflang="{ {"zh":"zh-Hans"}.get(c,c) }" href="{SITE}{x["path"]}">' for c, x in L.items()) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">',
            switch="".join(f'<a href="{root or "./"}{x["path"]}" lang="{c}" aria-label="{x["name"]}"' + (' aria-current="page"' if c == code else "") + f'>{x["short"]}</a>' for c, x in L.items()))
        page = re.sub(r"\{\{(\w+)\}\}", lambda m: v[m.group(1)], t)
        p = out / d["path"] / "index.html"; p.parent.mkdir(exist_ok=True, parents=True); p.write_text(page); print(code, len(page))
    legal(pathlib.Path(tpl), out)
main(*sys.argv[1:])
