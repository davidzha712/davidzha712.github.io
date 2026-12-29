# davidzha712.github.io

Personal website of Yu Zha, in English, German and Chinese. Static HTML, CSS and a little JavaScript, no trackers, no cookies, no external requests.

Home page texts live in `src/build.py`, case studies and articles in `src/content.py`, the about page in `src/about.py`, layouts in `src/template.html` (home), `src/page.html` (case studies and articles) and `src/legal.html`, the navigation styles in `src/nav.css`. Rebuild everything with:

    python3 src/build.py

`src/posts/` holds articles synced from LinkedIn. A server job commits them to `site`, so pull before you edit. To add one by hand, append an entry with `kind="notes"` to `PAGES` in `src/content.py`, in all three languages. After changing a Chinese heading run `python3 src/build.py --font`, which fetches the matching subset of the heading font.

All `index.html` and `feed.xml` files, `404.html`, `sitemap.xml` and `robots.txt` are generated, so do not edit them by hand.

Test with `python3 src/test_build.py`. One test makes sure that a new post only changes files the server job may commit, so keep generated files that depend on posts inside its paths (that is why the feeds are in `notes/`).

`fx.js` draws the particle stage with WebGL2. Without WebGL2 the text still reads normally.

`fest.js` gives the home page a holiday look on international, German and Chinese holidays, based on the visitor's date. Preview one with `?fest=christmas` (ids are in the file), check the dates with `node src/test_fest.mjs`.

Fonts: Mona Sans and Noto Sans SC (subset), SIL Open Font License 1.1. Background video `wave.mp4`: © MotionSites, used under the terms of their claude-skill repository.
