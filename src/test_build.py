"""python3 src/test_build.py"""
import json, pathlib, re, shutil, subprocess, sys, tempfile, unittest
import xml.etree.ElementTree as ET
sys.dont_write_bytecode = True
SRC = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
import build
LANGS = {"en": "", "de": "de/", "zh": "zh/"}
# What the LinkedIn sync job on the server may commit. A post must never change anything else, or the job stops.
SYNC = ("src/posts/", "notes/", "work/", "impressum/", "de/", "zh/")
SYNC_FILES = ("index.html", "sitemap.xml", "robots.txt", "v/noto-sc.txt", "v/noto-sc.woff2")

def run(root):
    return subprocess.run([sys.executable, "-B", "src/build.py"], cwd=root, capture_output=True, text=True)

def files(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*") if p.is_file()}

def data(text):
    return json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)[1])

class Build(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(); cls.root = pathlib.Path(cls.tmp.name)
        shutil.copytree(SRC, cls.root / "src"); shutil.copytree(SRC.parent / "v", cls.root / "v")
        r = run(cls.root); assert r.returncode == 0, r.stderr

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def read(self, p):
        return (self.root / p).read_text()

    def test_code_spans(self):
        self.assertEqual(build.para("a `b<c` d"), "a <code>b&lt;c</code> d")
        self.assertEqual(build.para("a ` b & c"), "a ` b &amp; c")

    def test_json_ld_cannot_close_its_script(self):
        s = build.ld({"x": "</script><b>"})
        self.assertEqual(s.count("</script>"), 1); self.assertEqual(data(s), {"x": "</script><b>"})

    def test_feeds(self):
        n = len([p for p in build.PAGES if p["kind"] == "notes"])
        for path in LANGS.values():
            items = ET.fromstring(self.read(path + "notes/feed.xml")).findall("channel/item")
            self.assertEqual(len(items), n)
            links = [i.findtext("link") for i in items]
            self.assertEqual(len(set(links)), n)
            for u in links:
                self.assertTrue(u.startswith(build.SITE + path + "notes/")); self.assertTrue((self.root / u[len(build.SITE):] / "index.html").is_file())
            from email.utils import parsedate_to_datetime as when
            dates = [when(i.findtext("pubDate")) for i in items]
            self.assertEqual(dates, sorted(dates, reverse=True))
            self.assertIn(f'type="application/rss+xml"', self.read(path + "index.html"))

    def test_structured_data(self):
        for path in LANGS.values():
            d = data(self.read(path + "index.html"))
            self.assertEqual((d["@type"], d["mainEntity"]["@type"], d["mainEntity"]["name"]), ("ProfilePage", "Person", "Yu Zha"))
        for p in build.PAGES:
            t = self.read(f'{p["kind"]}/{p["slug"]}/index.html')
            if p["kind"] == "notes":
                d = data(t); self.assertEqual((d["@type"], d["datePublished"], d["headline"]), ("BlogPosting", p["date"], p["en"]["t"]))

    def test_404_works_at_any_depth(self):
        t = self.read("404.html")
        for u in re.findall(r'(?:href|src)="([^"]+)"|url\(([^)]+)\)', t):
            self.assertRegex("".join(u), r"^(/|https:|mailto:)")
        self.assertIn("noindex", t); self.assertNotIn("404", self.read("sitemap.xml"))

    def test_about(self):
        for path in LANGS.values():
            t = self.read(path + "about/index.html")
            self.assertEqual(t.count("<section>"), self.read("about/index.html").count("<section>"))
            self.assertIn(f"{build.SITE}{path}about/<", self.read("sitemap.xml"))

    def test_cv(self):
        """Same facts in every language: the ruler points at real entries, and each skill is used in the same jobs."""
        seen = set()
        for path in LANGS.values():
            t = self.read(path + "cv/index.html")
            spans = re.findall(r'class="span \w+" href="#(\w+)" style="--a:([\d.]+);--b:([\d.]+)"', t)
            for key, a, b in spans:
                self.assertIn(f'<article class="job" id="{key}" data-from=', t); self.assertTrue(0 <= float(a) < float(b) <= 100, key)
            jobs = {}
            for key, body in re.findall(r'<article class="job" id="(\w+)"(.*?)</article>', t, re.S):
                for k in re.findall(r'data-k="([^"]+)"', body): jobs.setdefault(k, []).append(key)
            seen.add((tuple(spans), tuple(sorted(map(tuple, jobs.values()))), t.count("<li>")))
            said = [re.sub("<[^>]+>", "", x) for x in re.findall(r'<em class="num">(.*?)</em>', t)]
            self.assertEqual(len(said), 4); self.assertEqual(len({x.split(":")[0] for x in said}), 2)
            self.assertNotIn("[[", t); self.assertNotIn("noindex", t); self.assertIn(f"{build.SITE}{path}cv/<", self.read("sitemap.xml"))
        self.assertEqual(len(seen), 1)

    def test_every_page_reaches_every_section(self):
        for path in LANGS.values():
            for page in ("", "notes/", "about/", "cv/", "work/email-classification/"):
                nav = re.search(r'<nav class="menu".*?</nav>', self.read(path + page + "index.html"), re.S)[0]
                self.assertIn('popovertarget="menu"', nav)
                links = re.findall(r'href="([^"]*)"', nav); self.assertEqual(len(links), 5)
                for u in links:
                    file, _, anchor = u.partition("#"); target = (self.root / path / page / file).resolve()
                    text = (target / "index.html").read_text(); self.assertTrue(not anchor or f'id="{anchor}"' in text, u)
            doors = re.search(r'<nav class="doors".*?</nav>', self.read(path + "index.html"), re.S)[0]
            self.assertEqual(re.findall(r'href="([^"]*)"', doors), ["about/", "notes/", "cv/"])

    def test_no_link_leads_to_a_missing_page(self):
        for f in self.root.rglob("*.html"):
            if "src" in f.relative_to(self.root).parts: continue
            for u in re.findall(r'<a [^>]*href="([^"#:]+)["#]', f.read_text()):
                target = self.root / u.lstrip("/") if u.startswith("/") else f.parent / u
                self.assertTrue((target / "index.html").is_file() or target.is_file(), f"{f}: {u}")

    def test_phone_menu_needs_popover_support(self):
        css = (SRC / "nav.css").read_text()
        self.assertLess(css.index("@supports selector(:popover-open)"), css.index(".links[popover]{display:none}"))

    def test_company_cases_name_what_was_not_chosen(self):
        for code, title in (("en", "What I did not choose"), ("de", "Was ich nicht gewählt habe"), ("zh", "没有选的方案")):
            for slug in ("llm-platform", "data-warehouse"):
                self.assertIn(f"<h2>{title}</h2>", self.read(f"{LANGS[code]}work/{slug}/index.html"))

    def test_new_post_stays_inside_the_sync_paths(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d) / "site"; shutil.copytree(self.root, root); before = files(root)
            f = sorted((root / "src/posts").glob("*.json"))[0]; post = json.loads(f.read_text())
            post |= {"slug": "test-post-0000", "date": "2030-01-01"}
            (root / "src/posts/test-post-0000.json").write_text(json.dumps(post))
            r = run(root); self.assertEqual(r.returncode, 0, r.stderr)
            after = files(root); changed = {k for k in before.keys() | after.keys() if before.get(k) != after.get(k)}
            self.assertIn("notes/feed.xml", changed)
            self.assertEqual([k for k in changed if not k.startswith(SYNC) and k not in SYNC_FILES], [])

if __name__ == "__main__":
    unittest.main()
