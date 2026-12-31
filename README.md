<picture>
  <source media="(max-width: 650px) and (prefers-reduced-motion: no-preference)" srcset="./assets/sky/hero-small.svg" />
  <source media="(max-width: 650px)" srcset="./assets/sky/hero-small-still.svg" />
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/sky/hero.svg" />
  <img width="100%" src="./assets/sky/hero-still.svg" alt="Tushar Joshi. Backend engineering and developer tools. A radio telescope receives a signal above a mountain ridge at sunset." />
</picture>

I’m **Tushar Joshi**, looking for a **Summer 2027 software or backend engineering internship**. I’m a third-year B.Tech Computer Science and Engineering (Core) student at SRM Institute of Science and Technology, class of 2028.

I build tools that help people decide when to retry. [Heisenscope](https://github.com/tushar-cr7/heisenscope) looks for flaky tests in CI. [REVORA](https://github.com/tushar-cr7/REVORA) checks whether a payment retry should even happen.

[Email me](mailto:tusharrjoshi2007@gmail.com) · [LinkedIn](https://www.linkedin.com/in/tushar-joshi007/) · [LeetCode](https://leetcode.com/u/Tusharr_07/)

## Heisenscope · CI reliability

**Would you trust the next green build?** In this [Flaky Zoo](https://github.com/tushar-cr7/heisenscope-flaky-zoo) experiment, the same scheduling test failed on runs 7 and 12. The code never changed.

<picture>
  <source media="(max-width: 650px) and (prefers-reduced-motion: no-preference)" srcset="./assets/sky/trace-small.svg" />
  <source media="(max-width: 650px)" srcset="./assets/sky/trace-small-still.svg" />
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/sky/trace.svg" />
  <img width="100%" src="./assets/sky/trace-still.svg" alt="Twenty runs of the synthetic scheduling test. The first failure raised suspicion. The second met the Bayesian threshold for a flaky label." />
</picture>

I built an open-source GitHub Action that uploads Jest and Vitest reports to an API that parses JUnit XML. A Bayesian model compares passes and failures on the same commit, keeping different environments separate. The React dashboard shows the runs behind each label.

I measured the tradeoff in a [held-out benchmark](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/eval/results.md). With 10 runs per test and 1% injected noise, the model cut the false-positive rate from **7.4% to 0.3%** compared with a fail-then-pass rule. Recall fell from 98.1% to 91.1%.

<details>
<summary><b>What happens if the queue goes down or a score goes stale?</b></summary>

MongoDB stores the reports. Redis and BullMQ wake the scoring worker, which can recover pending work after an outage. The API separates upload, read and management tokens by repository.

Only a named operator can quarantine a test. It keeps running. If a score is stale or the report is incomplete, the [quarantine gate](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/docs/adr/007-quarantine.md) leaves the build failing.

The trace above replays “returns the primary response before the fallback” from cohort `h00`. The benchmark uses 40 synthetic Jest tests. [Reproduce the evaluation](https://github.com/tushar-cr7/heisenscope/tree/v0.1.0/eval) or [inspect the scoring model](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/docs/adr/005-scoring.md).

</details>

[Source](https://github.com/tushar-cr7/heisenscope) · [v0.1.0 release](https://github.com/tushar-cr7/heisenscope/releases/tag/v0.1.0) · [Local demo](https://github.com/tushar-cr7/heisenscope/tree/v0.1.0#try-the-demo) · [CI run](https://github.com/tushar-cr7/heisenscope/actions/runs/52720667918)

## REVORA · Revenue recovery

**AI for intelligence. Rules for control.** A payment retry can have the highest expected value and still be too early. Here’s what happens two hours after the last attempt.

<picture>
  <source media="(max-width: 650px) and (prefers-reduced-motion: no-preference)" srcset="./assets/sky/gate-small.svg" />
  <source media="(max-width: 650px)" srcset="./assets/sky/gate-small-still.svg" />
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/sky/gate.svg" />
  <img width="100%" src="./assets/sky/gate-still.svg" alt="A proposed retry hits the six-hour cooldown. REVORA blocks the request and logs the denial." />
</picture>

I trained an XGBoost model on synthetic data to estimate recovery probability. The decision engine ranks actions by expected value. Before execution, a separate policy engine checks the attempt ledger again. Missing inputs block the action.

**Payments are simulated.** FastAPI accepts normalized events and PostgreSQL deduplicates them. Those events can open cases but can’t trigger payments. The Next.js dashboard includes an audit log.

<details>
<summary><b>How does REVORA handle a duplicate request?</b></summary>

The executor locks the case and checks a scoped idempotency key and request fingerprint. It records the reservation before calling the simulator outside the transaction. A replay can return the stored result. A denied request commits its audit entry before the API returns the error.

[PostgreSQL execution tests](https://github.com/tushar-cr7/REVORA/blob/main/backend/tests/integration/test_postgres_execution.py) cover concurrent requests. Merchant workspaces are recommendation-only. Authentication and a live provider webhook remain open work.

</details>

[Source](https://github.com/tushar-cr7/REVORA) · [Policy rules](https://github.com/tushar-cr7/REVORA/blob/main/backend/app/domain/policy.py) · [Execution service](https://github.com/tushar-cr7/REVORA/blob/main/backend/app/services/execution_service.py)

## DailyFlow · A local-first Windows planner

Pick one task for the day, run a focus session and review where the time went. I shipped [DailyFlow](https://github.com/tushar-cr7/DailyFlow) as a Windows installer. Its sandboxed React renderer calls a typed Electron bridge. The main process validates task requests and owns the local SQLite database.

[Windows release](https://github.com/tushar-cr7/DailyFlow/releases/tag/v.1.0.0) · [Product site](https://dailyflow-planner.vercel.app/) · [Migration and restore tests](https://github.com/tushar-cr7/DailyFlow/blob/main/tests/productionReliability.test.ts)

## Tools behind the projects

<picture>
  <source media="(max-width: 650px)" srcset="./assets/sky/routes-small.svg" />
  <img width="100%" src="./assets/sky/routes.svg" alt="Heisenscope uses TypeScript, Express, MongoDB and Vitest. REVORA uses Python, FastAPI, PostgreSQL and pytest. DailyFlow uses TypeScript, Electron, SQLite and Vitest." />
</picture>

<details>
<summary><b>More work in databases, algorithms and graphics</b></summary>

- [StadiumPro](https://stadiumpro.netlify.app/home) brings football teams, players and stadium maintenance into one interface.
- [A* pathfinding](https://a-star-algo-aii.netlify.app/) lets you draw walls and follow the search. My [C++ implementations](https://github.com/tushar-cr7/DSA-in-Cpp) include breadth-first and depth-first traversal.
- [3D shearing](https://3d-shearing.netlify.app/) shows how changing a matrix changes a cube.

</details>

## Recent activity

<picture>
  <source media="(max-width: 650px)" srcset="./assets/sky/activity-small.svg" />
  <img width="100%" src="./assets/sky/activity.svg" alt="Daily counts across 12 weeks. Each row uses its own scale and ends on its last successful refresh. Totals and dates follow." />
</picture>

<!-- telemetry:start -->
**[GitHub](https://github.com/tushar-cr7?tab=repositories)** · 14 public non-fork repositories · 17 commits on project default branches in 84 days.<br>
<sub>2026-12-31 16:40 UTC · Excludes profile updates from the commit count.</sub>

**[LeetCode](https://leetcode.com/u/Tusharr_07/)** · 223 solved (71 easy, 110 medium, 42 hard) · 93 submissions in 84 days.<br>
<sub>2026-12-31 16:40 UTC</sub>
<!-- telemetry:end -->

## Summer 2027

I’m especially interested in developer infrastructure, distributed systems and applied ML. If your team is working on a tough reliability problem, I’d love to hear about it.

**[tusharrjoshi2007@gmail.com](mailto:tusharrjoshi2007@gmail.com)** · [LinkedIn](https://www.linkedin.com/in/tushar-joshi007/)

<img width="100%" src="./assets/sky/close.svg" alt="" />
