<!--
  Profile README for github.com/tushar-cr7.
  Every graphic in assets/ is drawn by tools/draw.py (standard-library Python) from live GitHub + LeetCode data
  and redrawn daily by .github/workflows/reissue.yml. The telemetry line below is rewritten by the same script.
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/hero.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/hero.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/hero.svg" alt="Terminal session introducing Tushar Joshi: B.Tech CSE 3rd year at SRM Institute of Science and Technology, class of 2028, seeking a backend / software engineering internship for summer 2027. Featured systems: REVORA (in progress), DailyFlow (shipped v0.1.0), A* visualizer and 3D shearing demo (live). Stack: Python, FastAPI, PostgreSQL, XGBoost, TypeScript, React, Electron, SQLite, C++, Java." />
</picture>

<p align="center">
  <a href="mailto:tusharrjoshi2007@gmail.com"><b>tusharrjoshi2007@gmail.com</b></a>
  &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/tushar-joshi007"><b>LinkedIn</b></a>
  &nbsp;·&nbsp; <a href="https://leetcode.com/u/Tusharr_07/"><b>LeetCode</b></a>
</p>

## ~/about

I'm a 3rd-year B.Tech CSE student at SRM Institute of Science and Technology who builds backend-heavy software with tests and an honest list of what isn't done yet. The graphics on this page are drawn by [`tools/draw.py`](https://github.com/tushar-cr7/tushar-cr7/blob/main/tools/draw.py) from my GitHub and LeetCode data and redrawn every day.

<table>
  <tr><td><b>Looking for</b></td><td>Backend / Software Engineering internships, <b>Summer 2027</b></td></tr>
  <tr><td><b>Strongest at</b></td><td>Python + FastAPI backends on PostgreSQL · TypeScript + React UIs · DSA in C++</td></tr>
  <tr><td><b>Exploring</b></td><td>ML predictions bounded by deterministic guardrails · local-first desktop apps</td></tr>
  <tr><td><b>Studying</b></td><td>Data Structures & Algorithms · OOP · DBMS · Operating Systems</td></tr>
  <tr><td><b>How I work</b></td><td>Tests written alongside the code, and READMEs that say what is not built yet</td></tr>
  <tr><td><b>Education</b></td><td>B.Tech CSE, SRM Institute of Science and Technology · 3rd year · Class of 2028</td></tr>
</table>

## ~/systems

<table>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/revora.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/revora.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/revora.svg" alt="REVORA decision pipeline: payment signals flow into an XGBoost model, then through a deterministic policy gate (at most 2 retries, 6-hour cooldown, 1 contact per day, auto-recovery up to 25,000 rupees, fail-closed) to a simulated action; allowed and blocked decisions both land in the audit log." />
</picture>
<p><a href="https://github.com/tushar-cr7/REVORA"><b>REVORA</b></a> · revenue recovery for merchants</p>
<p>Finds failed cards, abandoned checkouts, failed renewals and overdue invoices, then picks a retry, payment link, reminder, escalation, or deliberately nothing. <i>AI proposes, rules decide:</i> an XGBoost model ranks actions by expected value, and a deterministic policy engine has the final say.</p>
<p><code>Python</code> <code>FastAPI</code> <code>PostgreSQL</code> <code>XGBoost</code> <code>Next.js</code> <code>Tailwind</code> <code>pytest</code></p>
<p>✅ Decision and policy engines, idempotent execution, audit log of every action and non-action<br/>
✅ PostgreSQL with versioned migrations, deduplicated event ingestion, 577 passing pytest tests<br/>
🚧 Payments are simulated; auth, tenancy and a real provider webhook are not built yet</p>
<p><a href="https://github.com/tushar-cr7/REVORA">Repo</a> · <a href="https://github.com/tushar-cr7/REVORA/blob/main/docs/DURABLE_FOUNDATION.md">Design notes</a></p>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/dailyflow.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/dailyflow.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/dailyflow.svg" alt="DailyFlow Electron process model: the sandboxed React renderer calls a typed context-bridge API in preload, which forwards IPC calls such as task:create and daily:log-focus-session to handlers in the main process, backed by a local SQLite database in WAL mode." />
</picture>
<p><a href="https://github.com/tushar-cr7/DailyFlow"><b>DailyFlow</b></a> · local-first Windows planner</p>
<p>Built around one primary task per day, with scheduling, a 15/25/45/60-minute focus timer, a morning briefing and an end-of-day reflection. XP, streaks and 7-day / 30-day / monthly analytics live in local SQLite, reached only through validated IPC.</p>
<p><code>Electron</code> <code>React</code> <code>TypeScript</code> <code>Vite</code> <code>Tailwind</code> <code>SQLite</code> <code>Vitest</code></p>
<p>✅ Shipped v0.1.0 as a Windows installer (NSIS)<br/>
✅ 110 passing Vitest tests across 17 suites, sandboxed renderer<br/>
🚧 Next: tray quick-capture and keyboard navigation</p>
<p><a href="https://github.com/tushar-cr7/DailyFlow">Repo</a> · <a href="https://dailyflow-planner.vercel.app/">Website</a> · <a href="https://github.com/tushar-cr7/DailyFlow/releases/tag/v.1.0.0">Download</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/astar.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/astar.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/astar.svg" alt="A* search running on a grid with walls: explored cells spread from S toward G, then the shortest path is drawn; the same grid with Dijkstra expands more cells." />
</picture>
<p><a href="https://github.com/tushar-cr7/A_star"><b>A* Pathfinding Visualizer</b></a></p>
<p>Interactive grid where you place walls, pick a start and a goal, and watch A* (f = g + h) explore nodes and draw the shortest path.</p>
<p><code>JavaScript</code> <code>HTML</code> <code>CSS</code></p>
<p>✅ Live demo on Netlify<br/>
✅ Project poster (PDF) generated with Python and ReportLab</p>
<p><a href="https://github.com/tushar-cr7/A_star">Repo</a> · <a href="https://a-star-algo-aii.netlify.app/">Live demo</a></p>
</td>
<td width="50%" valign="top">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/shearing.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/shearing.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/shearing.svg" alt="A wireframe cube being sheared by a 3 by 3 shear matrix, one factor at a time, with the live matrix values shown beside it and a dashed outline of the original cube." />
</picture>
<p><a href="https://github.com/tushar-cr7/3D-Shearing"><b>3D Shearing</b></a></p>
<p>Computer-graphics coursework site that explains the 3D shear matrix and drives an interactive demo with six shear-factor sliders.</p>
<p><code>JavaScript</code> <code>HTML</code> <code>CSS</code> <code>Netlify</code></p>
<p>✅ Live demo on Netlify<br/>
✅ Covers all 5 units of the Computer Graphics & Animation syllabus</p>
<p><a href="https://github.com/tushar-cr7/3D-Shearing">Repo</a> · <a href="https://3d-shearing.netlify.app/">Live demo</a></p>
</td>
</tr>
</table>

<details>
<summary><b>More projects</b> (7 public repos, plus 2 in private)</summary>
<br/>

| Repo | What it is | Stack |
|---|---|---|
| [DSA-in-Cpp](https://github.com/tushar-cr7/DSA-in-Cpp) | 21 data structures and algorithms from scratch: searching, sorting, linked lists, stacks, queues, BSTs, BFS/DFS (ongoing) | C++ |
| [DailyFlow-Website](https://github.com/tushar-cr7/DailyFlow-Website) | Product website for DailyFlow | Next.js, TypeScript, Tailwind |
| [Java-Finance-Tracker](https://github.com/tushar-cr7/Java-Finance-Tracker) | Console app that tracks income, expenses and balance, built with OOP | Java |
| [campus-apex](https://github.com/tushar-cr7/campus-apex) | Student-records manager | Java |
| [Password-Manager-PY-](https://github.com/tushar-cr7/Password-Manager-PY-) | Password manager using file handling and basic encoding | Python |
| [DBMS-SQL-Practice](https://github.com/tushar-cr7/DBMS-SQL-Practice) | SQL queries and DBMS concepts (ongoing) | SQL |
| [PalindromeCheckerApp](https://github.com/tushar-cr7/PalindromeCheckerApp) | Palindrome number checker | Java |

</details>

## ~/stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/stack.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/stack.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/stack.svg" alt="Skills wired to the repositories that use them, highlighting one project at a time. The same mapping is listed in text below the image." />
</picture>

<sub><b>Languages</b> Python · TypeScript · JavaScript · HTML/CSS · C++ · Java · SQL &nbsp;|&nbsp; <b>Data & ML</b> PostgreSQL · SQLite · XGBoost &nbsp;|&nbsp; <b>Frameworks</b> FastAPI · React · Next.js · Tailwind · Vite · Electron &nbsp;|&nbsp; <b>Test & ship</b> pytest · Vitest · Vercel · Netlify &nbsp;|&nbsp; <b>Tools</b> Git · GitHub · VS Code</sub>

## ~/telemetry

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/telemetry.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/telemetry.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/telemetry.svg" alt="Telemetry panel: LeetCode problems solved by difficulty, a 90-day submission heatmap, streak and active-day counts, and the last push date of each GitHub repo over 12 months. The numbers are repeated in the line below the image." />
</picture>

<!-- telemetry:start -->
<sub>LeetCode: <b>205</b> solved (65 easy · 103 medium · 37 hard) · C++ 106, Python3 100 · best 2026 streak 27 days · data to 2026-12-08 &nbsp;|&nbsp; GitHub: 12 public repos · latest commit <code>0554b6e</code> in REVORA on 2026-10-31</sub>
<!-- telemetry:end -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake.svg" alt="Animated snake moving across tushar-cr7's GitHub contribution calendar and eating each day's contributions" />
</picture>

## ~/roadmap

- [x] Shipped DailyFlow v0.1.0 as a Windows installer
- [x] Moved REVORA's storage to PostgreSQL with versioned migrations and deduplicated event ingestion
- [x] Implemented 21 data structures and algorithms from scratch in C++
- [ ] REVORA: authentication and a real payment-provider webhook
- [ ] DailyFlow: tray quick-capture and keyboard navigation
- [ ] Land a Summer 2027 Backend / SWE internship

## ~/contact

Hiring Summer 2027 backend or software engineering interns? Email is the fastest way to reach me: **[tusharrjoshi2007@gmail.com](mailto:tusharrjoshi2007@gmail.com)** · [LinkedIn](https://www.linkedin.com/in/tushar-joshi007)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/footer.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/light/footer.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/main/assets/dark/footer.svg" alt="Terminal footer: exit, logout. Every graphic on this page is drawn by tools/draw.py from live data." />
</picture>
