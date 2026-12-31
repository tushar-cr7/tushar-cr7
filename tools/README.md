# Maintaining Night Shift

Run these commands at the repository root with Python 3.12 or newer. The renderer uses only the standard library.

```sh
python -m unittest discover -s tools -v
python tools/draw.py --check
python tools/draw.py --offline
python tools/draw.py
```

The first command runs offline tests. The second checks that the committed snapshot reproduces the art and Markdown. The third redraws from that snapshot. Only the last command fetches data. Review the diff before committing. Edit the text outside the two telemetry comments by hand.

## Artwork

- Four original pixel art illustrations are checked in as WebP files under `assets/night/`. The generator does not rewrite them. No image API or paid service runs in CI.
- `night.py` draws the skyline, train, links, route map, scene indicators, animated examples and activity charts. The pixel font uses five-bit rows. Stars and windows use fixed seeds. The SVGs are self-contained, and each animation has a CSS-free still for reduced motion.
- The [game](../night-shift/01.md) is a branch of ordinary Markdown pages. A choice links to the next stop or a retry page with an explanation. The URL represents the current step. There is no script, score database, authentication or tracking. The stories are fictional and never send a payment, change a build or touch a backup.
- Both graphical and text choices must lead to the same destination. The tests check every answer, retry and local asset reference. To change a button label, update both the button in `night.py` and its alternative text and text link in `night-shift/`.
- The trace uses [the release's held-out JUnit records](https://github.com/tushar-cr7/heisenscope/tree/v0.1.0/eval/data/heldout). Filter history `h00` to the test named “returns the primary response before the fallback” and order by run index. Failures occur at 7 and 12. The percentages in the text refer to the [separate 1% noise experiment](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/eval/results.md), at ten runs.
- The policy drawing illustrates the [six-hour default](https://github.com/tushar-cr7/REVORA/blob/main/backend/app/domain/policy.py). The DailyFlow diagram follows a task through the [IPC handler](https://github.com/tushar-cr7/DailyFlow/blob/main/src/main/ipc/taskHandler.ts).
- The previous generator and contribution workflow are retained as inactive `.disabled` files. The old theme folders remain available for historical README links.

## Refresh

`reissue.yml` verifies pushes and pull requests with read-only access. After merging, the daily 02:23 UTC schedule and manual runs on main can write four files. The repository token goes only to the GitHub client. No extra credentials or paid services are needed.

Each row covers the latest 84 UTC dates including the refresh day. Bar heights use the maximum daily value for that row. Empty days are dots. Totals count activity, not performance.

- GitHub REST counts public, owned, non-fork repositories, including this profile. The activity series counts commits on the default branches of those projects except the profile. A commit on two repositories counts once in each. This measures repository history, including contributors and merges, not individual credit. Committer dates determine the day.
- LeetCode supplies all-time solved counts and a submission calendar. A submission can be unsuccessful or a repeat. The previous year's calendar keeps January continuous.
- Refreshes are independent. On an error the previous validated block keeps its timestamp and receives a cached label. Without a usable snapshot, rendering stops. The generator stores counts and dates only. Offline rebuilding never advances the clock.
