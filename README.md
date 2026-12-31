<img width="100%" src="./assets/night/title.webp" alt="Tushar Joshi. A player in an 07 jersey and an orange cat watch the last train cross the city." />

**I’m Tushar Joshi. I build backend systems and developer tools.** I’m looking for a **Summer 2027 software engineering internship**. I’m a third-year B.Tech Computer Science and Engineering (Core) student at SRM Institute of Science and Technology, class of 2028.

[Email me](mailto:tusharrjoshi2007@gmail.com) · [LinkedIn](https://www.linkedin.com/in/tushar-joshi007/) · [LeetCode](https://leetcode.com/u/Tusharr_07/)

<div align="center">
<a href="./night-shift/01.md"><picture>
  <source media="(max-width: 650px) and (prefers-reduced-motion: no-preference)" srcset="./assets/night/start-small.svg" />
  <source media="(max-width: 650px)" srcset="./assets/night/start-small-still.svg" />
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/night/start.svg" />
  <img width="100%" src="./assets/night/start-still.svg" alt="Play Night Shift, a three-stop engineering game on GitHub." />
</picture></a>
</div>

[**Play Night Shift**](./night-shift/01.md) and make three engineering decisions before sunrise. Or jump straight to a project.

<p align="center"><a href="#heisenscope"><img width="32%" alt="Jump to Heisenscope" src="./assets/night/scope-stop.svg" /></a> <a href="#revora"><img width="32%" alt="Jump to REVORA" src="./assets/night/vault-stop.svg" /></a> <a href="#dailyflow"><img width="32%" alt="Jump to DailyFlow" src="./assets/night/room-stop.svg" /></a></p>

<div><a name="heisenscope"></a></div>

<a href="https://github.com/tushar-cr7/heisenscope"><img width="100%" src="./assets/night/scope.webp" alt="Heisenscope, open-source flaky-test detection for GitHub Actions. Open source repository." /></a>

### Heisenscope · Can I trust a green rerun?

One scheduling test failed on runs **7 and 12** of 20. Same code, same environment. I built [Heisenscope](https://github.com/tushar-cr7/heisenscope) to show the history behind a flaky label. Its GitHub Action uploads Jest and Vitest JUnit reports to an Express API. A Bayesian model compares stable, broken and intermittent behavior.

<details>
<summary><b>Replay all 20 runs</b> · See what changed at run 12</summary>

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/night/scope-flow.svg" />
  <img width="100%" src="./assets/night/scope-flow-still.svg" alt="A sweep over 20 test executions from one commit. Only runs 7 and 12 failed." />
</picture>

The first failure raised suspicion. With the second failure and ten passes, the test crossed the [model’s threshold](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/docs/adr/005-scoring.md). This is a recorded [Flaky Zoo](https://github.com/tushar-cr7/heisenscope-flaky-zoo) experiment, cohort `h00`, for “returns the primary response before the fallback.”

In a **separate synthetic benchmark** with ten runs per test and 1% injected noise, the model’s false-positive rate was **0.3%** versus **7.4%** for a fail-then-pass rule. The cost was lower recall, 91.1% versus 98.1%. [Read the results](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/eval/results.md) · [Reproduce them](https://github.com/tushar-cr7/heisenscope/tree/v0.1.0/eval)

</details>

<details>
<summary><b>Disconnect Redis</b> · What survives?</summary>

MongoDB holds the reports. Redis and BullMQ wake the worker, which can pick up pending work after an outage. The React dashboard shows executions by commit and environment.

Repository-scoped tokens separate upload, read and management access. Only a named operator can quarantine a test. It keeps running, and the [gate](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/docs/adr/007-quarantine.md) preserves a failure if the report is incomplete or the score is stale.

</details>

[Source](https://github.com/tushar-cr7/heisenscope) · [v0.1.0 release](https://github.com/tushar-cr7/heisenscope/releases/tag/v0.1.0) · [Local demo](https://github.com/tushar-cr7/heisenscope/tree/v0.1.0#try-the-demo) · [Passing CI run](https://github.com/tushar-cr7/heisenscope/actions/runs/52720667918)

<div><a name="revora"></a></div>

<a href="https://github.com/tushar-cr7/REVORA"><img width="100%" src="./assets/night/vault.webp" alt="Visit REVORA, a revenue recovery project with policy controls." /></a>

### REVORA · Should we retry a payment?

**AI for intelligence. Rules for control.** I trained XGBoost on synthetic data to estimate recovery probability. [REVORA](https://github.com/tushar-cr7/REVORA) ranks actions by expected value, then rechecks policy against the current attempt ledger. **Payment execution is simulated.**

<details>
<summary><b>Request a retry after two hours</b> · Follow the decision</summary>

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/night/vault-flow.svg" />
  <img width="100%" src="./assets/night/vault-flow-still.svg" alt="A retry request at two hours stops at the six-hour cooldown gate." />
</picture>

**Blocked.** Even if the retry ranks first, the default cooldown is six hours. The executor commits the denial to the audit trail before returning an error. Missing policy inputs also block execution. The Next.js dashboard exposes the audit history.

</details>

<details>
<summary><b>Send the same request twice</b> · Inspect the PostgreSQL boundary</summary>

FastAPI accepts normalized events. PostgreSQL deduplicates them before detection. A new event can open a case, but it can’t initiate a payment.

For an executable demo case, the service locks the case, checks a scoped idempotency key and request fingerprint, then reserves the attempt. The simulator runs outside the transaction. Replaying a completed request with the same key and payload returns its recorded result.

Merchant workspaces are recommendation-only. Authentication and a live payment-provider webhook remain future work. [Concurrency tests](https://github.com/tushar-cr7/REVORA/blob/main/backend/tests/integration/test_postgres_execution.py)

</details>

[Source](https://github.com/tushar-cr7/REVORA) · [Policy rules](https://github.com/tushar-cr7/REVORA/blob/main/backend/app/domain/policy.py) · [Execution service](https://github.com/tushar-cr7/REVORA/blob/main/backend/app/services/execution_service.py)

<div><a name="dailyflow"></a></div>

<a href="https://github.com/tushar-cr7/DailyFlow"><img width="100%" src="./assets/night/room.webp" alt="Visit DailyFlow, a local-first Windows planner." /></a>

### DailyFlow · Where does my day go?

I shipped [DailyFlow](https://github.com/tushar-cr7/DailyFlow) for Windows to plan around one priority, time a focus session and review the day. Tasks and session history stay on the device.

<details>
<summary><b>Save a task</b> · Trace it from React to SQLite</summary>

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/night/room-flow.svg" />
  <img width="100%" src="./assets/night/room-flow-still.svg" alt="A task travels from the sandboxed React renderer over a typed IPC bridge to the main process and SQLite." />
</picture>

The sandboxed renderer has no Node access. A typed preload bridge exposes specific operations. The Electron main process validates task inputs and owns the database. Backups are validated before a restore, and the replacement runs inside one SQLite transaction.

</details>

[Windows installer](https://github.com/tushar-cr7/DailyFlow/releases/tag/v.1.0.0) · [Product site](https://dailyflow-planner.vercel.app/) · [Restore tests](https://github.com/tushar-cr7/DailyFlow/blob/main/tests/productionReliability.test.ts)

## Under the hood

<picture>
  <source media="(max-width: 650px)" srcset="./assets/night/routes-small.svg" />
  <img width="100%" src="./assets/night/routes.svg" alt="Heisenscope uses TypeScript, Express, MongoDB and Vitest. REVORA uses Python, FastAPI, PostgreSQL and pytest. DailyFlow uses TypeScript, Electron, SQLite and Vitest." />
</picture>

<details>
<summary><b>Take a detour</b> · Football, pathfinding and graphics</summary>

- [StadiumPro](https://stadiumpro.netlify.app/home) brings teams, players and stadium maintenance together.
- [A* pathfinding](https://a-star-algo-aii.netlify.app/) lets you draw walls and watch the search. My [C++ collection](https://github.com/tushar-cr7/DSA-in-Cpp) includes breadth-first and depth-first traversal.
- [3D shearing](https://3d-shearing.netlify.app/) lets you change a matrix and see its effect on a cube.

</details>

## 84 days in the city

Each building represents one day. Taller buildings mean more activity within that row.

<picture>
  <source media="(max-width: 650px)" srcset="./assets/night/activity-small.svg" />
  <img width="100%" src="./assets/night/activity.svg" alt="GitHub project commits and LeetCode submissions over 84 days, with independent scales. Totals and refresh times follow." />
</picture>

<!-- telemetry:start -->
**[GitHub](https://github.com/tushar-cr7?tab=repositories)** · 14 public non-fork repositories · 17 commits on project default branches in 84 days.<br>
<sub>2026-12-31 16:40 UTC · Excludes profile updates from the commit count.</sub>

**[LeetCode](https://leetcode.com/u/Tusharr_07/)** · 223 solved (71 easy, 110 medium, 42 hard) · 93 submissions in 84 days.<br>
<sub>2026-12-31 16:40 UTC</sub>
<!-- telemetry:end -->

## Summer 2027

I’m looking for a software or backend engineering internship. I’d love to work on developer infrastructure, distributed systems or applied ML.

**[tusharrjoshi2007@gmail.com](mailto:tusharrjoshi2007@gmail.com)** · [LinkedIn](https://www.linkedin.com/in/tushar-joshi007/) · [Play Night Shift](./night-shift/01.md)

<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/night/dawn.svg" />
  <img width="100%" src="./assets/night/dawn-still.svg" alt="" />
</picture>
