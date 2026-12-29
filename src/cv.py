"""Texts of the career page. [[skill]] or [[shown|skill]] marks a skill that lights up the jobs it was used in.
No employer or client names, payment providers, hardware models or internal system names: the owner decided so."""
START, END = 2012.5, 2027  # shortcut: the time ruler ends here, raise END and the end of j1 during 2027
# id, first month, month after the last one, row on the ruler ("" = not drawn). Texts follow in the same order.
WORK = [("j1", "2026-01", "2027-01", "work"), ("j2", "2025-04", "2026-01", "work"), ("j3", "2021-10", "2025-04", "work"), ("j4", "2016-09", "2018-01", "work"), ("j5", "2014-09", "2016-07", "work")]
INTERN = [("i1", "2016-04", "2016-06", ""), ("i2", "2015-08", "2015-10", "")]
EDU = [("e1", "2020-07", "2024-07", "edu"), ("e2", "", "", ""), ("e3", "2018-07", "2020-07", "edu"), ("e4", "2012-09", "2016-07", "edu")]
CHART = "j3"  # this job carries the accuracy chart
SCORES = [(83.5, 79.8), (85.6, 75.2)]
PAPERS = [("https://itc.scix.net/pdfs/w78-2024-paper_112.pdf", "Optimizing Email Classification in the Construction Industry through a Multimodal NLP Approach", "Zha, Y.; Ali, S.; Schumacher, S.; Schulte, M.; König, M. CIB W78 2024"),
    ("https://ieeexplore.ieee.org/document/7924722", "Multi-person gait recognition system based on Kinect", "Zha, Y. IEEE ICCC 2016")]
THESIS = "Optimizing Construction Industry Email Classification Using Multimodal and Hierarchical Approaches"
CV = {
"en": dict(nav="CV", t="CV, Yu Zha", role="Senior AI/BI Architect",
  d="Career of Yu Zha on a timeline: AI platforms, data warehouses, and research in NLP and computer vision since 2014.",
  intro="I came to machine learning through an image processing course in 2014, then taught a depth camera to recognise people by the way they walk. That work became an IEEE paper. In Germany I spent several years on NLP and computer vision, then built AI and data platforms for clients. Today I run a company-wide language model platform on company-owned hardware and build the central data warehouse.",
  portrait="Yu Zha in an oversized black T-shirt, hands in pockets", ruler="Jump to a year", print="Print or save as PDF", full="See the full career",
  idle="Pick a skill to see where I used it.", used="{k}: used in {n} of these stages, starting in {y}.",
  hwork="Experience and projects", hintern="Internships", hedu="Education", hpapers="Publications", hskills="Skills", hcerts="Certificates", hlangs="Languages and more",
  work=[
    ("AI & data", "January 2026 to now", "Senior AI/BI Engineer", "E-commerce group in Berlin, active in several countries", [
      "Responsible for building and running the company-wide [[LLM platform]] on company-owned hardware: [[Kubernetes]], [[GitOps]] and one gateway for routing, budgets and high availability.",
      "Introduced an internal AI assistant for all departments, with single sign-on, role-based permissions and a knowledge base for each department ([[RAG]]).",
      "Building the central data warehouse with a real-time layer ([[dbt]], [[Apache Airflow|Airflow]]) as the single source for sales, marketing and logistics.",
      "Connected the [[marketing data]] of all channels and markets, and delivered management and live operations [[dashboards]].",
      "Automatic daily reconciliation of [[marketing data]] with the ad platforms' own figures. In the full months checked, ad spend differed by 0.000% and impressions matched exactly.",
      "Set up monitoring, deployment gates and AI automation, for example [[computer vision]] that checks the quality of product images."]),
    ("Consulting", "April to December 2025", "Senior Forward Deployed Software Engineer (AI Development)", "AI consultancy near Cologne", [
      "Planned and developed data platforms and AI systems for clients, including a pricing agent, [[RAG]] systems, chatbots and information extraction, on [[Google Cloud]], [[Microsoft Azure|Azure]] and [[IBM Cloud]].",
      "Built a question answering system for documents that runs offline and keeps data private, with [[local LLMs]] and semantic search.",
      "Built a platform that models recurring revenue ([[Azure]], [[dbt]]), covering billing logic, discounts, customer lifecycle and anomaly detection. Aligned the requirements in workshops.",
      "Automated the reconciliation of transactions from several payment providers with [[Airflow]].",
      "Built [[marketing data]] platforms (BI), including ETL, data models and [[dashboards]] for GA4 and Google Ads data.",
      "Monitored the performance and quality of AI systems and advised clients on architecture and operations."]),
    ("ML research", "October 2021 to March 2025", "Machine Learning Researcher, Computer Vision and NLP Engineer", "Construction group in Germany", [
      "Developed a [[multimodal NLP]] system that classifies email by its text and its attachments ([[machine learning]], [[computer vision]]).",
      "Owned the whole system: requirements, backend algorithms and the internal frontend.",
      "Developed an [[OCR]] system for unstructured documents, with parsing adapted to each need."]),
    ("IT", "September 2016 to December 2017", "IT Technician", "International data integration software company, Beijing", [
      "Data centre operations: [[Linux]] and Windows servers, Active Directory, Cisco, VMware, VPN and DNS."]),
    ("Imaging & ML", "September 2014 to June 2016", "Image processing and machine learning", "Beijing University of Technology: courses, projects and a paper during my bachelor's degree", [
      "It started with the course in digital image processing. That was my first contact with [[machine learning]].",
      "Recognised several people by their gait with a Kinect depth camera: PCA for the features, an SVM for the classification ([[machine learning]], [[computer vision]]). Recognition rate above 90% indoors, published at IEEE ICCC 2016.",
      "Developed an interactive system for the Palace Museum based on depth image segmentation ([[computer vision]]). Visitors control it by moving, without wearing a device. Part of the national student innovation programme in 2015.",
      "Two national third prizes, in the iCAN innovation contest and an embedded design contest."])],
  intern=[("Internship", "April to May 2016", "International e-commerce company, Beijing", "", ["Led a small team that maintained product data."]),
    ("Internship", "August to September 2015", "Image recognition company, Beijing", "", ["Led the image processing group: image enhancement and image classification with [[machine learning]] ([[computer vision]])."])],
  edu=[("Master", "2020 to 2024", "M.Sc. Applied Computer Science, Ruhr University Bochum", "", ["Final grade 1.9, thesis 1.7 (German scale, 1.0 is best). Courses included deep learning and NLP, unsupervised learning, knowledge graphs, parallel computing and GPU programming.", "THESIS"]),
    ("", "2020", "M.Sc. Computer Science (one semester), TU Darmstadt", "", ["Moved to Ruhr University Bochum because of the pandemic."]),
    ("German", "2018 to 2020", "German courses up to C1, Ruhr University Bochum", "", []),
    ("Bachelor", "2012 to 2016", "B.Sc. Internet of Things Engineering, Beijing University of Technology", "", ["Award for an outstanding thesis."])],
  thesis="Thesis:", chart="Email classification accuracy, measured in the paper", us="Our model", them="Commercial product", rows=("Main classes", "Subclasses"), points="points",
  skills=[("AI and LLM platforms", "vLLM, Ollama, RAG, embedding and reranker models, OCR, computer vision, multimodal NLP, evaluation with Promptfoo"),
    ("Data and BI", "dbt, Apache Airflow, SQL, PostgreSQL, Snowflake, BigQuery, Metabase, Grafana"),
    ("Cloud and infrastructure", "Kubernetes, GitOps, Google Cloud, Microsoft Azure, IBM Cloud, Linux"),
    ("Programming", "Python, SQL, Kotlin, Java, Rust, JavaScript (SvelteKit)")],
  dates=("November 2026", "November 2026", "September 2026"),
  langs=[("Chinese", "Native language"), ("German", "C1"), ("English", "C1"), ("Driving licence", "Class B")]),
"de": dict(nav="Lebenslauf", t="Lebenslauf, Yu Zha", role="Senior AI/BI Architect",
  d="Der Werdegang von Yu Zha auf einer Zeitleiste: KI-Plattformen, Data Warehouses sowie Forschung in NLP und Computer Vision seit 2014.",
  intro="Zum maschinellen Lernen kam ich 2014 über eine Vorlesung zur Bildverarbeitung. Danach brachte ich einer Tiefenkamera bei, Menschen an ihrem Gang zu erkennen. Daraus wurde ein IEEE-Paper. In Deutschland arbeitete ich mehrere Jahre an NLP und Computer Vision und baute anschließend KI- und Datenplattformen für Kunden. Heute betreibe ich eine unternehmensweite LLM-Plattform auf eigener Hardware und baue das zentrale Data Warehouse auf.",
  portrait="Yu Zha in weitem schwarzem T-Shirt, Hände in den Taschen", ruler="Zu einem Jahr springen", print="Drucken oder als PDF sichern", full="Zum vollständigen Lebenslauf",
  idle="Wählen Sie eine Fähigkeit und sehen Sie, wo ich sie eingesetzt habe.", used="{k}: in {n} dieser Stationen eingesetzt, mit Beginn {y}.",
  hwork="Berufserfahrung und Projekte", hintern="Praktika", hedu="Ausbildung", hpapers="Veröffentlichungen", hskills="Kenntnisse", hcerts="Zertifikate", hlangs="Sprachen und mehr",
  work=[
    ("KI & Daten", "Januar 2026 bis heute", "Senior AI/BI Engineer", "E-Commerce-Gruppe in Berlin, in mehreren Ländern aktiv", [
      "Verantwortlich für Aufbau und Betrieb der unternehmensweiten [[LLM-Plattform]] auf eigener Hardware: [[Kubernetes]], [[GitOps]] und ein Gateway für Routing, Budgets und Hochverfügbarkeit.",
      "Einführung eines internen KI-Assistenten für alle Abteilungen, mit Single Sign-on, rollenbasierten Rechten und eigener Wissensbasis je Abteilung ([[RAG]]).",
      "Aufbau des zentralen Data Warehouse mit Echtzeitschicht ([[dbt]], [[Apache Airflow|Airflow]]) als einzige Datenquelle für Vertrieb, Marketing und Logistik.",
      "Anbindung der [[Marketingdaten]] aller Kanäle und Märkte, dazu [[Dashboards]] für das Management und den laufenden Betrieb.",
      "Täglicher automatischer Abgleich der [[Marketingdaten]] mit den Zahlen der Werbeplattformen. In den geprüften vollen Monaten wichen die Werbeausgaben um 0,000 % ab, die Impressionen stimmten exakt überein.",
      "Aufbau von Monitoring, Freigabeprüfungen vor dem Deployment und KI-Automatisierung, zum Beispiel [[Computer Vision]] zur Qualitätsprüfung von Produktbildern."]),
    ("Beratung", "April bis Dezember 2025", "Senior Forward Deployed Software Engineer (AI Development)", "KI-Beratung bei Köln", [
      "Planung und Entwicklung von Datenplattformen und KI-Systemen für Kunden, darunter ein Pricing-Agent, [[RAG]]-Systeme, Chatbots und Informationsextraktion, auf [[Google Cloud]], [[Microsoft Azure|Azure]] und [[IBM Cloud]].",
      "Entwicklung eines offline laufenden, datenschutzfreundlichen Systems für Fragen an Dokumente, mit [[lokalen LLMs|lokale LLMs]] und semantischer Suche.",
      "Aufbau einer Plattform zur Modellierung wiederkehrender Umsätze ([[Azure]], [[dbt]]) mit Abrechnungslogik, Rabatten, Kundenlebenszyklus und Anomalieerkennung. Abstimmung der Anforderungen in Workshops.",
      "Automatisierter Abgleich der Transaktionen mehrerer Zahlungsanbieter mit [[Airflow]].",
      "Aufbau von Plattformen für [[Marketingdaten]] (BI), einschließlich ETL, Datenmodellen und [[Dashboards]] für Daten aus GA4 und Google Ads.",
      "Überwachung von Leistung und Qualität der KI-Systeme, Beratung der Kunden zu Architektur und Betrieb."]),
    ("ML-Forschung", "Oktober 2021 bis März 2025", "Machine Learning Researcher, Computer Vision und NLP Engineer", "Bauunternehmensgruppe in Deutschland", [
      "Entwicklung eines Systems für [[multimodales NLP]], das E-Mails anhand von Text und Anhängen klassifiziert ([[maschinelles Lernen]], [[Computer Vision]]).",
      "Verantwortung für das gesamte System: Anforderungen, Backend-Algorithmen und internes Frontend.",
      "Entwicklung eines [[OCR]]-Systems für unstrukturierte Dokumente mit bedarfsgerechtem Parsing."]),
    ("IT", "September 2016 bis Dezember 2017", "IT-Techniker", "Internationaler Softwareanbieter für Datenintegration, Peking", [
      "Betrieb des Rechenzentrums: [[Linux]]- und Windows-Server, Active Directory, Cisco, VMware, VPN und DNS."]),
    ("Bild & ML", "September 2014 bis Juni 2016", "Bildverarbeitung und maschinelles Lernen", "Beijing University of Technology: Vorlesungen, Projekte und ein Paper im Bachelorstudium", [
      "Am Anfang stand die Vorlesung zur digitalen Bildverarbeitung. Dort kam ich zum ersten Mal mit [[maschinellem Lernen|maschinelles Lernen]] in Berührung.",
      "Erkennung mehrerer Personen an ihrem Gang mit einer Kinect-Tiefenkamera: PCA für die Merkmale, eine SVM für die Klassifikation ([[maschinelles Lernen]], [[Computer Vision]]). Erkennungsrate in Innenräumen über 90 %, veröffentlicht auf der IEEE ICCC 2016.",
      "Entwicklung eines interaktiven Systems für das Palastmuseum in Peking auf Basis von Tiefenbildsegmentierung ([[Computer Vision]]). Besucher steuern es durch Bewegung, ohne ein Gerät zu tragen. Teil des nationalen Innovationsprogramms für Studierende 2015.",
      "Zwei nationale dritte Preise, beim iCAN-Innovationswettbewerb und bei einem Wettbewerb für Embedded Design."])],
  intern=[("Praktikum", "April bis Mai 2016", "Internationales E-Commerce-Unternehmen, Peking", "", ["Leitung eines kleinen Teams zur Pflege von Produktdaten."]),
    ("Praktikum", "August bis September 2015", "Unternehmen für Bilderkennung, Peking", "", ["Leitung der Gruppe Bildverarbeitung: Bildverbesserung und Bildklassifikation ([[maschinelles Lernen]], [[Computer Vision]])."])],
  edu=[("Master", "2020 bis 2024", "M.Sc. Angewandte Informatik, Ruhr-Universität Bochum", "", ["Gesamtnote 1,9, Masterarbeit 1,7. Schwerpunkte unter anderem Deep Learning und NLP, unüberwachtes Lernen, Wissensgraphen, paralleles Rechnen und GPU-Programmierung.", "THESIS"]),
    ("", "2020", "M.Sc. Informatik (ein Semester), TU Darmstadt", "", ["Wechsel an die Ruhr-Universität Bochum wegen der Pandemie."]),
    ("Deutsch", "2018 bis 2020", "Deutschkurse bis C1, Ruhr-Universität Bochum", "", []),
    ("Bachelor", "2012 bis 2016", "B.Sc. Internet of Things Engineering, Beijing University of Technology", "", ["Auszeichnung für eine herausragende Abschlussarbeit."])],
  thesis="Masterarbeit:", chart="Genauigkeit der E-Mail-Klassifikation, gemessen im Paper", us="Unser Modell", them="Kommerzielles Produkt", rows=("Hauptklassen", "Unterklassen"), points="Punkte",
  skills=[("KI- und LLM-Plattformen", "vLLM, Ollama, RAG, Embedding- und Reranker-Modelle, OCR, Computer Vision, multimodales NLP, Evaluation mit Promptfoo"),
    ("Daten und BI", "dbt, Apache Airflow, SQL, PostgreSQL, Snowflake, BigQuery, Metabase, Grafana"),
    ("Cloud und Infrastruktur", "Kubernetes, GitOps, Google Cloud, Microsoft Azure, IBM Cloud, Linux"),
    ("Programmierung", "Python, SQL, Kotlin, Java, Rust, JavaScript (SvelteKit)")],
  dates=("November 2026", "November 2026", "September 2026"),
  langs=[("Chinesisch", "Muttersprache"), ("Deutsch", "C1"), ("Englisch", "C1"), ("Führerschein", "Klasse B")]),
"zh": dict(nav="简历", t="简历，Yu Zha", role="高级 AI/BI 架构师",
  d="Yu Zha 的经历时间轴：AI 平台、数据仓库，以及 2014 年以来的 NLP 与计算机视觉研究。",
  intro="我从 2014 年的图像处理课开始接触机器学习，后来用深度相机识别人的步态，论文发表在 IEEE 会议上。之后在德国做了几年 NLP 与计算机视觉，再为客户搭建 AI 与数据平台。现在我在企业自有硬件上运行全公司的大模型平台，并搭建中央数据仓库。",
  portrait="Yu Zha 身穿宽松黑色 T 恤，双手插袋", ruler="按时间跳转", print="打印或存为 PDF", full="看完整经历",
  idle="选一项技能，看它用在哪几段经历里。", used="{k}：用在 {n} 段经历里，{y} 年开始。",
  hwork="经历", hintern="实习", hedu="学历", hpapers="论文", hskills="技能", hcerts="证书", hlangs="语言与其他",
  work=[
    ("AI 与数据", "2026 年 1 月至今", "高级 AI/BI 工程师", "柏林一家跨国经营的电商集团", [
      "负责全公司[[大模型平台]]的搭建和运行，平台跑在企业自有硬件上：[[Kubernetes]]、[[GitOps]]，以及统一网关，负责路由、预算和高可用。",
      "为所有部门引入内部 AI 助手，带单点登录、按角色分配的权限，以及各部门自己的知识库（[[RAG]]）。",
      "搭建带实时层的中央数据仓库（[[dbt]]、[[Apache Airflow|Airflow]]），作为销售、市场和物流的唯一数据来源。",
      "接入所有渠道和市场的[[营销数据]]，交付管理驾驶舱和实时运营[[数据看板]]。",
      "[[营销数据]]每天自动和广告平台自己的数据对账：核对过的完整月份，广告花费误差 0.000%，展示次数完全相同。",
      "建立监控、部署关卡和 AI 自动化，例如用[[计算机视觉]]检查产品图片质量。"]),
    ("咨询", "2025 年 4 月至 12 月", "高级前线部署软件工程师（AI 开发）", "科隆附近的 AI 咨询公司", [
      "为客户规划和开发数据平台与 AI 系统，包括定价 Agent、[[RAG]] 系统、聊天机器人和信息抽取，运行在 [[Google Cloud]]、[[Microsoft Azure|Azure]] 和 [[IBM Cloud]] 上。",
      "实现离线运行、保护隐私的文档问答系统，使用[[本地大模型]]和语义搜索。",
      "搭建经常性收入建模平台（[[Azure]]、[[dbt]]），涵盖计费逻辑、折扣、客户生命周期和异常检测，并在研讨会上与各方对齐需求。",
      "用 [[Airflow]] 自动核对多家支付服务商的交易数据。",
      "搭建[[营销数据]]平台（BI），包括 GA4 和 Google Ads 数据的 ETL、数据模型和[[数据看板]]。",
      "监测 AI 系统的性能和质量，并就架构和运行为客户提供建议。"]),
    ("机器学习研究", "2021 年 10 月至 2025 年 3 月", "机器学习研究员，计算机视觉与 NLP 工程师", "德国一家建筑集团", [
      "开发[[多模态 NLP]] 系统给邮件分类，同时分析正文和附件（[[机器学习]]、[[计算机视觉]]）。",
      "负责整个系统：需求收集、后端算法和内部前端。",
      "为非结构化文档开发 [[OCR]] 系统，并按需要定制解析。"]),
    ("IT", "2016 年 9 月至 2017 年 12 月", "IT 技术员", "国际数据集成软件公司，北京", [
      "数据中心运行：[[Linux]] 和 Windows 服务器、Active Directory、Cisco、VMware、VPN、DNS。"]),
    ("图像与机器学习", "2014 年 9 月至 2016 年 6 月", "图像处理与机器学习", "北京工业大学，本科期间的课程、项目和论文", [
      "起点是大学里的数字图像处理课，我从那里第一次接触[[机器学习]]。",
      "用 Kinect 深度相机做多人步态识别：PCA 提取特征，SVM 分类（[[机器学习]]、[[计算机视觉]]），室内识别率超过 90%，论文发表在 IEEE ICCC 2016。",
      "为故宫博物院开发基于深度图像分割的互动系统（[[计算机视觉]]），观众不用穿戴设备，靠动作就能互动。入选 2015 年国家大学生创新创业训练计划。",
      "iCAN 创新大赛和嵌入式设计竞赛，两次全国三等奖。"])],
  intern=[("实习", "2016 年 4 月至 5 月", "国际电商公司，北京", "", ["带领小组，维护产品后台数据。"]),
    ("实习", "2015 年 8 月至 9 月", "图像识别技术公司，北京", "", ["带领图像处理小组，做图像增强和图像分类（[[机器学习]]、[[计算机视觉]]）。"])],
  edu=[("硕士", "2020 至 2024", "应用计算机科学硕士，波鸿鲁尔大学", "", ["总成绩 1.9，论文 1.7（德国评分制，1.0 为最高）。课程包括深度学习与 NLP、无监督学习、知识图谱、并行计算和 GPU 编程。", "THESIS"]),
    ("", "2020", "计算机科学硕士（一学期），达姆施塔特工业大学", "", ["因新冠疫情转入波鸿鲁尔大学。"]),
    ("德语", "2018 至 2020", "德语课程，学到 C1，波鸿鲁尔大学", "", []),
    ("本科", "2012 至 2016", "物联网工程学士，北京工业大学", "", ["优秀毕业论文。"])],
  thesis="硕士论文：", chart="邮件分类准确率，论文实测", us="我们的模型", them="市面商业产品", rows=("主类", "子类"), points="个百分点",
  skills=[("AI 与大模型平台", "vLLM、Ollama、RAG、Embedding 与 Reranker 模型、OCR、计算机视觉、多模态 NLP、用 Promptfoo 评测"),
    ("数据与 BI", "dbt、Apache Airflow、SQL、PostgreSQL、Snowflake、BigQuery、Metabase、Grafana"),
    ("云与基础设施", "Kubernetes、GitOps、Google Cloud、Microsoft Azure、IBM Cloud、Linux"),
    ("编程语言", "Python、SQL、Kotlin、Java、Rust、JavaScript（SvelteKit）")],
  dates=("2026 年 11 月", "2026 年 11 月", "2026 年 9 月"),
  langs=[("中文", "母语"), ("德语", "C1"), ("英语", "C1"), ("驾照", "B 类")]),
}
CERTS = [("Neo4j & Generative AI Certification", "Neo4j GraphAcademy"), ("AI Agents Course, Certificate of Excellence", "Hugging Face"), ("Building with the Claude API; Model Context Protocol: Advanced Topics", "Anthropic")]
