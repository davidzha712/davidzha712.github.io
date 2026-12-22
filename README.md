# davidzha712.github.io

Personal website of Yu Zha, in English, German and Chinese. Static HTML, CSS and a little JavaScript, no trackers, no cookies, no external requests.

Texts live in `src/build.py`, the layout in `src/template.html`, the legal page in `src/legal.html`. Rebuild all three languages with:

    python3 src/build.py src/template.html .

`index.html`, `de/index.html`, `zh/index.html` and `impressum/index.html` are generated, so do not edit them by hand.

`fx.js` draws the particle stage with WebGL2. Without WebGL2 the text still reads normally.

Fonts: Archivo and Instrument Serif, SIL Open Font License 1.1. Background video `wave.mp4`: © MotionSites, used under the terms of their claude-skill repository.
