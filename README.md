<!--
  This profile is a drawing set. Every sheet is an SVG drawn by tools/draw.py
  from live GitHub + LeetCode data, re-issued daily by .github/workflows/reissue.yml.
-->

<a name="top"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/g-001-cover.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/g-001-cover.svg">
  <img width="100%" alt="Sheet G-001, cover. Tushar Joshi, engineer under construction. B.Tech CSE at SRM Institute of Science and Technology, class of 2028. Currently on site: REVORA, revenue recovery infrastructure where AI proposes and deterministic rules decide." src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/g-001-cover.svg">
</picture><!-- ============================================================
  PROFILE README: tushar-cr7/tushar-cr7
  Before publishing, search for "YOUR_" and "VERIFY" and fix each one.
  ============================================================ -->

<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=210&section=header&text=Tushar%20Joshi&fontSize=54&fontColor=ffffff&fontAlignY=38&animation=fadeIn&desc=B.Tech%20CSE%20%C2%B7%20Backend%20%26%20Software%20Engineering&descSize=18&descAlignY=60&descColor=9fd3ff" alt="Tushar Joshi - B.Tech CSE, Backend and Software Engineering" />

<a href="https://github.com/tushar-cr7">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=21&duration=3200&pause=900&color=4FC3F7&center=true&vCenter=true&width=720&height=44&lines=Building+backend+systems+that+explain+their+decisions;Python+%C2%B7+FastAPI+%C2%B7+TypeScript+%C2%B7+React+%C2%B7+Java+%C2%B7+C%2B%2B;Open+to+Summer+2027+SWE+%2F+Backend+internships" alt="Typing animation of my focus areas" />
</a>

<br/>

<a href="mailto:YOUR_EMAIL"><img src="https://img.shields.io/badge/Email-Contact%20me-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
<a href="https://www.linkedin.com/in/YOUR_LINKEDIN"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
<a href="https://leetcode.com/u/YOUR_LEETCODE"><img src="https://img.shields.io/badge/LeetCode-Profile-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode"/></a>
<a href="YOUR_RESUME_LINK"><img src="https://img.shields.io/badge/R%C3%A9sum%C3%A9-Download-2C5364?style=for-the-badge&logo=readme&logoColor=white" alt="Resume"/></a>

</div>

<br/>

## 👋 About me

I'm a **3rd-year B.Tech CSE student at SRM Institute of Science and Technology (Class of 2028)**. I like building backend-heavy products where the logic is testable and every decision can be explained.

| | |
|---|---|
| 🎯 **Looking for** | Backend / Software Engineering internships, **Summer 2027** |
| 🧱 **Strongest at** | Python APIs, data-backed backends, clean TypeScript UIs, DSA in C++ |
| 🔬 **Exploring** | ML-assisted decision systems, system design, testing and observability |
| 📚 **Studying** | Data Structures & Algorithms, OOP, DBMS, Operating Systems |
| 🛠️ **How I work** | Small commits, tests first where it counts, and READMEs that say what is *not* built yet |

<br/>

## 🧰 Tech stack

<div align="center">

**Languages**<br/>
<img src="https://skillicons.dev/icons?i=py,cpp,java,ts,js,html,css&perline=7" alt="Languages: Python, C++, Java, TypeScript, JavaScript, HTML, CSS"/>

**Frontend & Desktop**<br/>
<img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,vite,electron&perline=5" alt="Frontend: React, Next.js, Tailwind, Vite, Electron"/>

**Backend & Data**<br/>
<img src="https://skillicons.dev/icons?i=fastapi,postgres,sqlite&perline=3" alt="Backend and data: FastAPI, PostgreSQL, SQLite"/>

**Tools**<br/>
<img src="https://skillicons.dev/icons?i=git,github,vscode,vercel,linux&perline=5" alt="Tools: Git, GitHub, VS Code, Vercel, Linux"/>

</div>

<br/>

## 🚀 Featured projects

<table>
<tr>
<td width="50%" valign="top">

### 💸 [REVORA](https://github.com/tushar-cr7/REVORA)
**Revenue-recovery system for merchants.** It finds failed, abandoned and overdue payments, then decides whether to retry, send a payment link, send a reminder, escalate, or deliberately do nothing.

**Design idea:** *AI proposes, rules decide.* An ML layer (XGBoost) scores recovery odds and compares actions by expected value. A deterministic policy engine has the final say on retry caps, cooldowns, contact limits and value ceilings. Every action, including inaction, is audit-logged.

`Python` `FastAPI` `PostgreSQL` `XGBoost` `Next.js` `Tailwind` `pytest`

✅ Decision + policy engines, idempotency, audit log, event ingestion with dedupe, dashboard UI<br/>
✅ 462 pytest tests <!-- VERIFY: the old profile said 22, the REVORA README says 462 -->
🚧 Payments are simulated, and auth/multi-tenancy are not built yet

</td>
<td width="50%" valign="top">

### ⏱️ [DailyFlow](https://github.com/tushar-cr7/DailyFlow) · [Website](https://daily-flow-website-three.vercel.app)
**Local-first Windows desktop planner.** Pick one primary task a day, schedule the rest, run Pomodoro-style focus sessions, and track streaks, XP and analytics. All data stays on the device.

**Highlights:** daily briefing and reflection, 7-day / 30-day / monthly analytics, glass-style themed UI, and a self-contained Windows installer (no Node.js needed).

`Electron` `React 19` `TypeScript` `Vite` `Tailwind` `SQLite` `Vitest`

✅ Shipped as a Windows installer<br/>
✅ Companion marketing site deployed on Vercel

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🧭 [A* Search Visualizer](https://github.com/tushar-cr7/A_star)
**Interactive pathfinding demo.** Place walls, pick start and goal, and watch A* find the lowest-cost path.

`Python` `Algorithms` `Heuristic search`

</td>
<td width="50%" valign="top">

### 🧊 [3D-Shearing](https://github.com/tushar-cr7/3D-Shearing)
**Computer-graphics coursework published as a website.** A practical, visual demo of 3D shearing transformations.

`Computer Graphics` `Web`

</td>
</tr>
</table>

<details>
<summary><b>📂 More projects (DSA, OOP, DBMS)</b></summary>
<br/>

| Project | What it is | Stack |
|---|---|---|
| [DSA-in-Cpp](https://github.com/tushar-cr7/DSA-in-Cpp) | 21 data structures and algorithms implemented from scratch | `C++` |
| [Java-Finance-Tracker](https://github.com/tushar-cr7/Java-Finance-Tracker) | Console app to track income, expenses and balance using OOP concepts | `Java` |
| [campus-apex](https://github.com/tushar-cr7/campus-apex) | Student-records manager | `Java` |
| [Password-Manager-PY-](https://github.com/tushar-cr7/Password-Manager-PY-) | Simple password manager with file handling and basic encoding | `Python` |
| [DBMS-SQL-Practice](https://github.com/tushar-cr7/DBMS-SQL-Practice) | SQL queries and core DBMS concepts | `SQL` |
| [PalindromeCheckerApp](https://github.com/tushar-cr7/PalindromeCheckerApp) | Small app to check whether a number is a palindrome | `Java` |

</details>

<br/>

## 📊 GitHub activity

<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=tushar-cr7&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117" alt="GitHub stats"/>
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=tushar-cr7&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d1117" alt="Top languages"/>

<img src="https://streak-stats.demolab.com?user=tushar-cr7&theme=tokyonight&hide_border=true&background=0d1117" alt="Contribution streak"/>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=tushar-cr7&theme=tokyo-night&hide_border=true&bg_color=0d1117" alt="Contribution activity graph"/>

<!-- Snake animation: needs the workflow in the master prompt, which writes to the "output" branch -->
<img src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake-dark.svg" alt="Contribution snake animation"/>

</div>

<br/>

## 🧠 Problem solving

<div align="center">

<img src="https://leetcard.jacoblin.cool/YOUR_LEETCODE?theme=dark&font=Fira%20Code&ext=heatmap" alt="LeetCode stats"/>

</div>

I practise DSA in **C++** (21 structures and algorithms in [DSA-in-Cpp](https://github.com/tushar-cr7/DSA-in-Cpp)) and use LeetCode to keep arrays, graphs, DP and trees sharp.

<br/>

## 🧭 Roadmap

- [x] Ship a desktop app with an installer (**DailyFlow**)
- [x] Build a backend with a decision engine, policy gate and audit trail (**REVORA**)
- [ ] Add authentication and multi-tenancy to REVORA
- [ ] Connect a real payment provider in test mode
- [ ] Add CI, containerisation and basic observability to my main projects
- [ ] Contribute to an open-source project

<br/>

## 🎓 Education

**B.Tech, Computer Science & Engineering**, SRM Institute of Science and Technology · 2028

<br/>

## 📫 Let's connect

I'm actively looking for **Summer 2027 internships** in backend and software engineering. The fastest way to reach me is email.

<div align="center">

<a href="mailto:YOUR_EMAIL"><img src="https://img.shields.io/badge/Email-YOUR_EMAIL-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
<a href="https://www.linkedin.com/in/YOUR_LINKEDIN"><img src="https://img.shields.io/badge/LinkedIn-YOUR_LINKEDIN-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,50:203a43,100:0f2027&height=110&section=footer" alt=""/>

</div>


<p align="center">
  <b>Tushar Joshi</b> · B.Tech CSE, SRM IST · class of 2028 · open to backend / SWE internships, summer 2027 → <a href="#x-900">X-900</a><br>
  Building <a href="https://github.com/tushar-cr7/REVORA"><b>REVORA</b></a> — revenue recovery infrastructure where AI proposes and rules decide. <b>Under construction.</b><br>
  <sub>Every sheet below is drawn by code in this repo from live GitHub and LeetCode data — <a href="#how">how</a>.</sub>
</p>

<a name="g-000"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/g-000-index.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/g-000-index.svg">
  <img width="100%" alt="Sheet G-000: drawing index" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/g-000-index.svg">
</picture>

| SHEET | TITLE | STATUS |
|:--|:--|:--|
| [`G‑002`](#g-002) | General notes — how I build | Issued |
| [`A‑101`](#a-101) | **REVORA** — section through the whole stack | **Under construction** |
| [`A‑102`](#a-102) | **REVORA** — one decision, end to end | **Under construction** |
| [`A‑103`](#a-103) | **REVORA** — punch list | 8 open items |
| [`S‑201`](#s-201) | Foundation plan — DSA, redrawn from LeetCode daily | Live |
| [`R‑301`](#r-301) | Stair section — how I got here | As-built |
| [`R‑302`](#r-302) | As-built register — every public project | As-built |
| [`X‑900`](#x-900) | Requests for information | Open |

<a name="g-002"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/g-002-notes.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/g-002-notes.svg">
  <img width="100%" alt="Sheet G-002: general notes" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/g-002-notes.svg">
</picture>

| NO. | NOTE |
|:-:|:--|
| **1** | **AI MAY PROPOSE. ONLY RULES MAY APPROVE.**<br><sub>In REVORA a model ranks the options and one 113-line, ML-free file decides. It can downgrade what the AI asked for. It cannot expand it.</sub> |
| **2** | **A BLOCKED ACTION IS A RESULT. SHOW IT.**<br><sub>Blocked, escalated and suppressed outcomes get the same screen time as successes. Nothing is hardcoded to look like it worked.</sub> |
| **3** | **DOING NOTHING IS A DECISION. LOG IT.**<br><sub><code>suppress</code> is a first-class action with its own audit event. Sometimes the highest-value move is not messaging the customer at all.</sub> |
| **4** | **IF IT CAN'T BE COMPUTED, IT DOESN'T GET DRAWN.**<br><sub>Every number on these sheets comes from a repo, an API or a test run. The ones that can change redraw themselves.</sub> |
| **5** | **SHIP THE BORING PARTS.**<br><sub>Idempotency keys. Audit trails. Test suites. Installers. That's where software earns trust.</sub> |
| **6** | **READ THE FIELD. TAKE THE HIGHEST-VALUE OPTION. COMMIT.**<br><sub>I play striker / right winger. It's also, roughly, what a decision engine does.</sub> |

<a name="a-101"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/a-101-revora-section.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/a-101-revora-section.svg">
  <img width="100%" alt="Sheet A-101: REVORA drawn as a building section under construction. Built floors: product surfaces (Next.js 14, 12 app routes, 5 site pages), API (FastAPI, 17 endpoints), services, intelligence (XGBoost and an expected-value engine), on a foundation of six deterministic policy rules. Scaffolding: AI copilot. Not built: database, authentication, live payment connection. 22 backend tests passing." src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/a-101-revora-section.svg">
</picture>

<p align="center">
  <kbd>DETECT</kbd> → <kbd>DIAGNOSE</kbd> → <kbd>PREDICT</kbd> → <kbd>DECIDE</kbd> → <kbd>ACT</kbd> → <kbd>MEASURE</kbd> → <kbd>LEARN</kbd>
</p>

<p align="center">
  <b>REVORA</b> watches a merchant's payments for revenue that quietly leaks — a failed card, an abandoned checkout,<br>
  a failed renewal, an overdue invoice. It predicts what's recoverable, proposes the highest-value action,<br>
  and lets a deterministic policy layer have the final word. Every decision is audited.<br>
  <sub>Not launched: execution is simulated and every transaction is synthetic demo data.</sub><br><br>
  <a href="https://github.com/tushar-cr7/REVORA"><b>→ tushar-cr7/REVORA</b></a>
</p>

<a name="a-102"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/a-102-decision-path.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/a-102-decision-path.svg">
  <img width="100%" alt="Sheet A-102: one REVORA decision end to end. Detect the leak type, take a fixed subset of five candidate actions, score each by expected value using an XGBoost recovery probability, propose the highest. A deterministic policy gate with six rules either allows execution or downgrades to escalate or suppress. Every step is written to the audit log." src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/a-102-decision-path.svg">
</picture>

<p align="center"><sub>Violet is the model's proposal. The gate is <code>policy.py</code> — no ML, six rules, and the only code in the system allowed to say yes.</sub></p>

<a name="a-103"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/a-103-punch.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/a-103-punch.svg">
  <img width="100%" alt="Sheet A-103: REVORA punch list, eight open items" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/a-103-punch.svg">
</picture>

| ITEM | OPEN ITEM | WHERE |
|:--|:--|:--|
| `P01` | **No database.** `InMemoryRepository` is the only store; every restart wipes state. A `PostgresRepository` behind the same interface isn't built yet. | `repositories/` |
| `P02` | **Payments are simulated.** `SimulationProvider` draws each outcome weighted by the action's scored probability. No live provider is connected. | `integrations/` |
| `P03` | **No authentication.** Single-tenant demo mode. | — |
| `P04` | **The copilot isn't an LLM.** Keyword routing and templates over pipeline data. | `recovery_service.py` |
| `P05` | **No server-side execution queue.** "Executing" only exists in the browser. | `interventionSignals.ts` |
| `P06` | `/api/opportunities` still returns already-executed transactions; the frontend dedupes them. | `routes.py` |
| `P07` | **Frontend has no automated tests.** The backend has 22. | `frontend/` |
| `P08` | The Revenue Command hero logs a console warning — an SVG `r` animated without an initial value. One-line fix, never in scope. | `RevenueFlowSystem.tsx` |

<p align="right"><sub><i>Renders hide their punch lists. Drawings don't.</i></sub></p>

<a name="s-201"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/s-201-foundation.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/s-201-foundation.svg">
  <img width="100%" alt="Sheet S-201: DSA foundation plan. One pile per accepted LeetCode problem, pile depth by difficulty, with a 90-day log of submissions per day. Redrawn daily from LeetCode's public API." src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/s-201-foundation.svg">
</picture>

<p align="center"><sub>Redrawn every day from LeetCode's public API. The count isn't the point — the pour log is.</sub></p>

<a name="r-301"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/r-301-stair.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/r-301-stair.svg">
  <img width="100%" alt="Sheet R-301: stair section of public work. Fundamentals, October to December 2025. Visualizers, February to May 2026. Shipped product DailyFlow, August 2026. Infrastructure: REVORA, September 2026 to now." src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/r-301-stair.svg">
</picture>

<a name="r-302"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/r-302-register.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/r-302-register.svg">
  <img width="100%" alt="Sheet R-302: as-built register" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/r-302-register.svg">
</picture>

<details>
<summary><b>DailyFlow</b> &nbsp;<code>IN SERVICE</code>&nbsp; local-first desktop workspace, shipped with a Windows installer</summary>
<br>

```text
PURPOSE   plan · focus · finish · reflect — one workspace for the day
STACK     Electron 37 · React 19 · TypeScript · Vite · Tailwind · better-sqlite3
EVIDENCE  17 Vitest files · v.1.0.0 Windows installer (NSIS) · live site

renderer (React) ──► preload bridge ──► IPC handlers ×8 ──► repositories ×6 ──► SQLite
                                               └─► services: notification scheduler · data management
```

[repository](https://github.com/tushar-cr7/DailyFlow) · [live site](https://dailyflow-planner.vercel.app/) · [release](https://github.com/tushar-cr7/DailyFlow/releases)

</details>

<details>
<summary><b>A* Search Visualizer</b> &nbsp;<code>AS-BUILT</code>&nbsp; heuristic search you can watch</summary>
<br>

```text
PURPOSE   make f(n) = g(n) + h(n) visible, one node expansion at a time
BUILT     interactive grid · wall placement · step-by-step expansion · shortest path
REPO      README + an A3 explainer poster generated in Python (reportlab)
```

[live demo](https://a-star-algo-aii.netlify.app/) · [repository](https://github.com/tushar-cr7/A_star)

</details>

<details>
<summary><b>3D-Shearing</b> &nbsp;<code>AS-BUILT</code>&nbsp; computer graphics coursework as a website</summary>
<br>

```text
PURPOSE   Computer Graphics & Animation, taught as a site instead of a PDF
BUILT     interactive 3D shearing demo · syllabus organised by unit
REPO      documentation only — the site's source isn't in the repository
```

[live site](https://3d-shearing.netlify.app/) · [repository](https://github.com/tushar-cr7/3D-Shearing)

</details>

<details>
<summary><b>DSA-in-Cpp</b> &nbsp;<code>AS-BUILT</code>&nbsp; 21 data structures and algorithms, from scratch</summary>
<br>

```text
CONTENTS  arrays · singly / doubly / circular linked lists · stacks & queues (array + list)
          BST search / delete / traversals · BFS · DFS · bubble & selection sort
```

[repository](https://github.com/tushar-cr7/DSA-in-Cpp)

</details>

<details>
<summary><b>campus-apex</b> &nbsp;<code>AS-BUILT</code>&nbsp; Java student-records manager</summary>
<br>

```text
SYSTEM    console CRUD — add · view · search · update · delete, with GPA
DESIGN    Student · StudentManager · Main — an in-memory ArrayList as the store
```

[repository](https://github.com/tushar-cr7/campus-apex)

</details>

<sub><b>PRACTICE PIECES</b> &nbsp;·&nbsp; [Java-Finance-Tracker](https://github.com/tushar-cr7/Java-Finance-Tracker) · [PalindromeCheckerApp](https://github.com/tushar-cr7/PalindromeCheckerApp) · [Password-Manager-PY-](https://github.com/tushar-cr7/Password-Manager-PY-) · [DBMS-SQL-Practice](https://github.com/tushar-cr7/DBMS-SQL-Practice)</sub><br>
<sub><b>OFF THE PUBLIC RECORD</b> &nbsp;·&nbsp; FootballIQ (match analytics & prediction) and StadiumPro (stadium-management database) aren't public yet, so they don't get drawings. This set only draws what you can inspect.</sub>

<a name="x-900"></a><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/x-900-rfi.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/x-900-rfi.svg">
  <img width="100%" alt="Sheet X-900: requests for information" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/x-900-rfi.svg">
</picture>

| RFI | SUBJECT | ROUTE |
|:--|:--|:--|
| `001` | Backend / SWE internship — Summer 2027 | [tusharrjoshi2007@gmail.com](mailto:tusharrjoshi2007@gmail.com) |
| `002` | Work, collaboration, REVORA | [linkedin.com/in/tushar-joshi007](https://www.linkedin.com/in/tushar-joshi007/) |
| `003` | Problem solving | [leetcode.com/u/Tusharr_07](https://leetcode.com/u/Tusharr_07/) |
| `004` | Code — issues, ideas, review | [github.com/tushar-cr7](https://github.com/tushar-cr7) |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/zz-end-of-set.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/light/zz-end-of-set.svg">
  <img width="100%" alt="End of set. This revision is superseded by REVORA's next commit." src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/drawings/dark/zz-end-of-set.svg">
</picture>

<a name="how"></a>
<details>
<summary><sub>how this set is drawn</sub></summary>
<br>

- Every sheet is an SVG drawn by [`tools/draw.py`](https://github.com/tushar-cr7/tushar-cr7/blob/main/tools/draw.py) — standard-library Python, no templates, no image services.
- [`reissue.yml`](https://github.com/tushar-cr7/tushar-cr7/blob/main/.github/workflows/reissue.yml) redraws the set daily from the GitHub REST API and LeetCode's public GraphQL endpoint, and commits only when the data changed.
- The **REV** in every title block is REVORA's public commit count. The profile revs when the product does.
- Dark theme prints blueprint. Light theme prints whiteprint. Switch your GitHub appearance.
- If a source is unreachable, the last verified data stays on the sheet. Nothing is estimated.

<p align="right"><a href="#top"><sub>↑ back to cover</sub></a></p>
</details>
