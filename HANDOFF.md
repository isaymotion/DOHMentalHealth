# MindPlan handoff (updated 23 Dec 2026)

## 1. Project and audience
- **MindPlan**: offline study web app for psychiatry residents at MMWGH, based on the Philippine National Mental Health Strategic Plan 2019–2023 and the Mental Health Act (RA 11036) IRR. Owner: Isabella Navarro, MD.
- Repo: `isaymotion/DOHMentalHealth` (the repo is NOT named MindPlan). Branch `main` is published by GitHub Pages. Tools: branch `dev-tools`.
- Live version: **v2.43.0**, commit `40e754e`. Previous: `e2aa8db` (v2.42.0).
- Full review notes: project doc `claude/MindPlan review - December 2026.md`.

## 2. Fixed rules
- Attribution, exact (site footer in `index.html`): `App created by Isabella Navarro, MD. Latest version <Month YYYY>. isaymotion@gmail.com` (email is a mailto link). Only the month changes.
- Do not change policy or clinical content without the source PDF. Flag it for her instead.
- Keep storage keys (`mindplan-*`) and the cache prefix `mindplan-`. All her apps share one origin.
- No accounts, servers or tracking. Progress stays in the browser.
- Look comes from the `isaymotion-app-design` skill. MindPlan is a one-off build, not on the shared shell; `check_design.py` file-layout failures are expected, `check_sw.py` must pass.
- Her preferences: use subagents for simpler tasks; Claude keeps design, content decisions and final review. Give a copy-pastable handoff every 2 messages.
- Pushing to `main` publishes to residents. She asked for the app to be updated directly.

## 3. Architecture
Plain HTML/CSS/JS, no build step.
- `index.html`: shell. Top bar (`#menuButton`, `#backButton`, `#forwardButton`, `#brandHome`, `#globalSearch`, `#searchToggle`, `#themeToggle` = Aa), sidebar `#sidenav` with static `button.nav-item[data-page]` groups, `nav.tabbar` (`data-tab`), site footer, SVG icon sprite (`#i-home`, `#i-book` …).
- `css/styles.css`: shared tokens first (`--night --paper --surface --tint --ink --rule --accent …`, light + two identical dark blocks), old names aliased (`--bg --panel --panel2 --text --muted --line`), then shell, then the older component rules, then overrides at the end.
- `js/app.js` (one IIFE, very long lines; use `grep -o` with context, never `cat`): `page` variable + `render()`; one function per screen (`home`, `studyGuidePage`, `caseLibrary`, `assessmentPage` …). `APP_VERSION` constant at the top.
- Routing (added v2.43.0): `nav(p)`, `pushRoute()`, `readRoute()`, `syncRoute()`, `goBack()`, `goForward()`, `afterRender()` (MutationObserver on `#main`: syncs address, active item, history buttons, badges, wraps tables, builds the phone topic drop-down, strips "Release N · Pass M" from eyebrows). Addresses: `#/cases`, `#/studyguide/<topicId>`, `#/case/<caseId>`.
- `js/display.js`: shared Aa sheet (do not fork). `js/offline.js`: shared Offline copy panel (do not fork); it mounts in `#offline-slot`.
- Data: `data/release2/cases.js` (`window.MINDPLAN_CASE_DATA.cases`, 10 cases), `data/assessment-data.js` (`MINDPLAN_ASSESSMENT.questions`, 19), `data/release14-question-bank.js` (`MINDPLAN_RELEASE14_BANK`, 30), `data/study-guide-*.js` + `data/irr-study-guide.js` (`MINDPLAN_STUDY_GUIDE.topics`, 11). Flashcards (16), oral prompts and quick-reference lists are constants inside `js/app.js`.
- Question example: `{id:'goal-1',type:'single',topic:'Goals and framework',prompt,choices:[4],correct:0,explanations:[4],printed,pdf,excerpt}`. Types: single, truefalse, multi (`correctIndices`), short (`model`, `checklist`). Exam mode shuffles the display order per run (`assessRun.order`); stored answers keep original indices.

## 4. Release recipe
1. Edit files. Keep every `data-page="…"` button, `id="backButton"`, `id="globalSearch"`, `id="searchResults"`, `Private by design` and the `vX.Y.Z · Month YYYY` line in `index.html`: `tests/validate.js` asserts them.
2. Bump the version in: `index.html` (sidebar footer), `APP_VERSION` in `js/app.js`, `CACHE` in `service-worker.js`, the version strings in `tests/validate.js` (sed the old version), README top line.
3. Add an entry at the top of `whatsNewPage()` in `js/app.js` (`.news__entry` markup).
4. `python3 <skill>/scripts/make_offline_list.py .` then `python3 <skill>/scripts/check_sw.py .` (skill = `isaymotion-app-design`).
5. Run tests (section 5), commit, `git push origin main`.

## 5. Commands
```
git clone --depth 1 https://github.com/isaymotion/DOHMentalHealth mindplan && cd mindplan
git fetch --depth 1 origin dev-tools && git worktree add ../mindplan-tools FETCH_HEAD
node tests/validate.js            # every line PASS
node tests/deployment-smoke.js    # PASS … version 2.43.0
python3 -m http.server 8802 &
python3 ../mindplan-tools/tools/crawl.py http://localhost:8802/          # 18 lines, 'ov': 0, new errors: [], no BTN lines
python3 ../mindplan-tools/tools/crawl.py http://localhost:8802/ 390 844
mkdir -p shots && python3 ../mindplan-tools/tools/func.py http://localhost:8802/   # ends: errors []
```

## 6. Status
| Item | State |
|---|---|
| Shared look, grouped menu, tab bar, hub Home, routes, back/forward | Done, v2.43.0 |
| Crash fixes (Review queue, 5 cases), exam shuffle, short-answer links, phone table overflow | Done, v2.43.0 |
| Her check on a real iPhone (fonts, status bar, tab bar) | Not done |
| 8 content points needing the Plan PDF | Open, listed in the review doc |
| Navigation merges (3 suggestions) | Not started, awaiting her decision |
| Shared-shell features (colour picker, full screen, English/Tagalog, Other apps, footer backup panel) | Not started |
| 10–15 IRR questions | Not started |

## 7. Next steps
1. Ask her how v2.43.0 looks on her phone; fix anything she reports as v2.43.1.
2. Content points: she must supply the Plan PDF (and an official IRR text). Then fix the ten citation page fields (r14-q10, 11, 12, 15, 17, 19, 20, 25, 28, 30), the budget-total sentence, the four/five outcomes wording, the old "no rule numbers" IRR text, and the pillar divisor in case `missing-data`.
3. If she agrees: merge Review queue into Study plan, and High-Yield Revision into the Study Guide; group Portfolio, Curriculum map and Educator mode.
4. Next version number: 2.44.0 for features, 2.43.1 for fixes.

## 8. Pitfalls
- `list_repos` finds nothing for "mindplan"; the repo is `DOHMentalHealth`.
- `rm -rf dir/*` after a `cd` is blocked in the sandbox; name the full path or overwrite files.
- Google Fonts are blocked in the sandbox, so screenshots show fallback fonts.
- In Playwright, click top-bar buttons with `page.mouse.click(x, y)`, not `locator.click()` (sticky bar scroll quirk).
- `footer{…}` in the old CSS also matches the site footer; overrides sit at the end of `css/styles.css`.
- Anchor links with `href="#/…"` would reset the history index; use buttons that call `nav()`.

## 9. Files to re-attach
- National Mental Health Strategic Plan 2019–2023 PDF and an official Mental Health Act IRR text: only for the content points in step 2.
