# MindPlan dev tools (not published with the site)

Browser checks used for v2.43.0. They need Python Playwright and Chrome at /usr/bin/google-chrome (edit `executable_path` if it lives elsewhere).

Run from a clone of `main`:

    python3 -m http.server 8802 &                      # in the repo root
    mkdir -p shots
    python3 tools/crawl.py http://localhost:8802/            # every screen and button at 1440x900; prints errors, sideways overflow
    python3 tools/crawl.py http://localhost:8802/ 390 844    # same at phone size
    python3 tools/func.py  http://localhost:8802/            # menu, back/forward, deep links, search, Aa theme, exam shuffle and scoring
    python3 tools/shot.py  http://localhost:8802/ shots ,/cases,/studyguide phone,tablet,desk light   # screenshots (last arg: light or dark)

A clean run: crawl prints 18 screen lines with `'ov': 0` and `new errors: []`, and no `BTN` lines; func ends with `errors []` and `15 of 15 formative points`.

Also run on main: `node tests/validate.js` and `node tests/deployment-smoke.js` (all PASS).

See HANDOFF.md for project status.
