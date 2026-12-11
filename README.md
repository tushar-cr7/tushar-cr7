<!-- Profile README for github.com/tushar-cr7. See CHECKLIST.md before publishing. -->

<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=190&section=header&text=Tushar%20Joshi&fontSize=52&fontColor=ffffff&fontAlignY=36&desc=Backend%20%26%20Software%20Engineering%20%C2%B7%20B.Tech%20CSE%20%C2%B7%20Class%20of%202028&descSize=17&descAlignY=58&descColor=4FC3F7&animation=fadeIn" alt="Tushar Joshi: Backend and Software Engineering, B.Tech CSE, Class of 2028" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=3000&pause=1000&color=4FC3F7&center=true&vCenter=true&width=640&height=40&lines=Building+backend+systems+and+local-first+desktop+apps;Python+%C2%B7+FastAPI+%C2%B7+PostgreSQL+%C2%B7+TypeScript+%C2%B7+React+%C2%B7+C%2B%2B;Open+to+Summer+2027+SWE+%2F+Backend+internships" />
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=3000&pause=1000&color=2C5364&center=true&vCenter=true&width=640&height=40&lines=Building+backend+systems+and+local-first+desktop+apps;Python+%C2%B7+FastAPI+%C2%B7+PostgreSQL+%C2%B7+TypeScript+%C2%B7+React+%C2%B7+C%2B%2B;Open+to+Summer+2027+SWE+%2F+Backend+internships" alt="Building backend systems and local-first desktop apps. Python, FastAPI, PostgreSQL, TypeScript, React, C++. Open to Summer 2027 SWE / Backend internships." />
</picture>

<a href="mailto:tusharrjoshi2007@gmail.com"><img src="https://img.shields.io/badge/Email-2c5364?style=for-the-badge" alt="Email" /></a>
<a href="https://www.linkedin.com/in/tushar-joshi007"><img src="https://img.shields.io/badge/LinkedIn-2c5364?style=for-the-badge" alt="LinkedIn" /></a>
<a href="https://leetcode.com/u/Tusharr_07/"><img src="https://img.shields.io/badge/LeetCode-2c5364?style=for-the-badge" alt="LeetCode" /></a>

</div>

## 👋 About me

I'm a 3rd-year B.Tech CSE student at SRM Institute of Science and Technology, and I build backend-heavy software with tests and an honest list of what isn't done yet. My two main projects are **REVORA**, a payment-recovery system where fixed rules overrule the model, and **DailyFlow**, a desktop planner I shipped as a Windows installer.

<table>
  <tr><td><b>Looking for</b></td><td>Backend / Software Engineering internships, <b>Summer 2027</b></td></tr>
  <tr><td><b>Strongest at</b></td><td>Python + FastAPI backends on PostgreSQL · TypeScript + React UIs · DSA in C++</td></tr>
  <tr><td><b>Exploring</b></td><td>ML predictions bounded by deterministic guardrails · local-first desktop apps</td></tr>
  <tr><td><b>Studying</b></td><td>Data Structures & Algorithms · OOP · DBMS · Operating Systems</td></tr>
  <tr><td><b>How I work</b></td><td>Tests written alongside the code, and READMEs that say what is not built yet</td></tr>
</table>

## 🧰 Tech stack

<div align="center">

<b>Languages</b><br/>
<img height="40" src="https://skillicons.dev/icons?i=python,cpp,java,typescript,javascript,html,css&perline=7" alt="Languages: Python, C++, Java, TypeScript, JavaScript, HTML, CSS" />

<b>Frontend & Desktop</b><br/>
<img height="40" src="https://skillicons.dev/icons?i=react,nextjs,tailwindcss,vite,electron&perline=5" alt="Frontend and desktop: React, Next.js, Tailwind CSS, Vite, Electron" />

<b>Backend & Data</b><br/>
<img height="40" src="https://skillicons.dev/icons?i=fastapi,postgresql,sqlite&perline=3" alt="Backend and data: FastAPI, PostgreSQL, SQLite" />

<b>Tools</b><br/>
<img height="40" src="https://skillicons.dev/icons?i=git,github,vscode,vercel,vitest&perline=5" alt="Tools: Git, GitHub, VS Code, Vercel, Vitest" />

<sub>Also: XGBoost (ML) · pytest (testing)</sub>

</div>

## 🚀 Featured projects

<table>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/tushar-cr7/REVORA">REVORA</a></h3>
<p><b>Revenue recovery for merchants.</b> Finds failed cards, abandoned checkouts, failed renewals and overdue invoices, then picks a retry, payment link, reminder, escalation, or deliberately nothing.</p>
<p><i>AI proposes, rules decide:</i> an XGBoost model ranks actions by expected value, and a deterministic policy engine (retry caps, cooldowns, contact limits, value ceiling) has the final say.</p>
<p><code>Python</code> <code>FastAPI</code> <code>PostgreSQL</code> <code>XGBoost</code> <code>Next.js</code> <code>Tailwind</code> <code>pytest</code></p>
<p>✅ Decision and policy engines, idempotent execution, audit log of every action and non-action<br/>
✅ PostgreSQL with versioned migrations, deduplicated event ingestion, 500+ pytest tests<br/>
🚧 Payments are simulated; auth, tenancy and a real provider webhook are not built yet</p>
<p><a href="https://github.com/tushar-cr7/REVORA">Repo</a> · <a href="https://github.com/tushar-cr7/REVORA/blob/main/docs/DURABLE_FOUNDATION.md">Design notes</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/tushar-cr7/DailyFlow">DailyFlow</a></h3>
<p><b>Local-first Windows planner.</b> Built around one primary task per day, with scheduling, a 15/25/45/60-minute focus timer, a morning briefing and an end-of-day reflection.</p>
<p>XP, levels, streaks and 7-day / 30-day / monthly analytics live in a local SQLite database, which the sandboxed UI reaches only through validated IPC.</p>
<p><code>Electron</code> <code>React</code> <code>TypeScript</code> <code>Vite</code> <code>Tailwind</code> <code>SQLite</code> <code>Vitest</code></p>
<p>✅ Shipped v0.1.0 as a Windows installer (NSIS)<br/>
✅ 110 Vitest tests across 17 suites, themed glass UI<br/>
🚧 Next: tray quick-capture and keyboard navigation</p>
<p><a href="https://github.com/tushar-cr7/DailyFlow">Repo</a> · <a href="https://dailyflow-planner.vercel.app/">Website</a> · <a href="https://github.com/tushar-cr7/DailyFlow/releases/tag/v.1.0.0">Download</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/tushar-cr7/A_star">A* Pathfinding Visualizer</a></h3>
<p><b>Interactive grid</b> where you place walls, pick a start and a goal, and watch A* (f = g + h) explore nodes and draw the shortest path.</p>
<p><code>JavaScript</code> <code>HTML</code> <code>CSS</code></p>
<p>✅ Live demo on Netlify<br/>
✅ Project poster (PDF) generated with Python and ReportLab</p>
<p><a href="https://github.com/tushar-cr7/A_star">Repo</a> · <a href="https://a-star-algo-aii.netlify.app/">Live demo</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/tushar-cr7/3D-Shearing">3D Shearing</a></h3>
<p><b>Computer-graphics coursework site</b> that explains the 3D shear matrix and drives an interactive demo with six shear-factor sliders.</p>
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

## 📊 GitHub activity

<div align="center">

<!-- If a github-readme-stats card goes blank: fork github.com/anuraghazra/github-readme-stats, import the fork at vercel.com/new, add env var PAT_1 = a GitHub personal access token, deploy, then replace "github-readme-stats.vercel.app" below with your own *.vercel.app domain. -->
<img height="165" src="https://github-readme-stats.vercel.app/api?username=tushar-cr7&show_icons=true&include_all_commits=true&theme=tokyonight&bg_color=0d1117&hide_border=true" alt="GitHub stats for tushar-cr7: stars, commits, pull requests, issues and contributions" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=tushar-cr7&layout=compact&langs_count=8&exclude_repo=tushar-cr7&theme=tokyonight&bg_color=0d1117&hide_border=true" alt="Most used languages across tushar-cr7's public repositories" />

<img height="165" src="https://streak-stats.demolab.com?user=tushar-cr7&theme=tokyonight&background=0d1117&hide_border=true" alt="GitHub contribution streak for tushar-cr7: total contributions, current streak and longest streak" />

<img width="100%" src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=tushar-cr7&theme=tokyo-night&bg_color=0d1117&hide_border=true" alt="Line graph of tushar-cr7's daily GitHub contributions over the last month" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake.svg" />
  <img width="100%" src="https://raw.githubusercontent.com/tushar-cr7/tushar-cr7/output/github-snake.svg" alt="Animated snake moving across tushar-cr7's contribution calendar and eating each day's contributions" />
</picture>

</div>

## 🧩 Problem solving

<div align="center">
<a href="https://leetcode.com/u/Tusharr_07/"><img width="500" src="https://leetcard.jacoblin.cool/Tusharr_07?theme=dark&font=Fira_Code&ext=heatmap&border=0&radius=10" alt="LeetCode card for Tusharr_07: problems solved by difficulty, ranking and a submission heatmap" /></a>
</div>

I practise DSA in C++, on LeetCode and by implementing the core structures from scratch in [DSA-in-Cpp](https://github.com/tushar-cr7/DSA-in-Cpp).

## 🗺️ Roadmap

- [x] Shipped DailyFlow v0.1.0 as a Windows installer
- [x] Moved REVORA's storage to PostgreSQL with versioned migrations and deduplicated event ingestion
- [x] Implemented 21 data structures and algorithms from scratch in C++
- [ ] REVORA: authentication and a real payment-provider webhook
- [ ] DailyFlow: tray quick-capture and keyboard navigation
- [ ] Land a Summer 2027 Backend / SWE internship

## 🎓 Education

**B.Tech, Computer Science & Engineering**, SRM Institute of Science and Technology · 3rd year · Class of 2028

## 📫 Contact

Hiring Summer 2027 backend or software engineering interns? Email is the fastest way to reach me.

<div align="center">

<a href="mailto:tusharrjoshi2007@gmail.com"><img src="https://img.shields.io/badge/Email-2c5364?style=for-the-badge" alt="Email" /></a>
<a href="https://www.linkedin.com/in/tushar-joshi007"><img src="https://img.shields.io/badge/LinkedIn-2c5364?style=for-the-badge" alt="LinkedIn" /></a>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,50:203a43,100:0f2027&height=110&section=footer" alt="End of profile" />

</div>
