# Maintaining the observatory

Run these commands at the repository root with Python 3.12 or newer. The renderer uses only the standard library.

```sh
python -m unittest discover -s tools -v
python tools/draw.py --check
python tools/draw.py --offline
python tools/draw.py
```

The first command runs offline tests. The second checks that the committed snapshot reproduces the art and Markdown. The third redraws from that snapshot. Only the last command fetches data. Review the diff before committing. Edit the text outside the two telemetry comments by hand.

## Artwork

- `observatory.py` draws the custom lettering, mountain strata, telescope and closing landscape. Fixed seeds keep the ridges and stars reproducible.
- `plates.py` draws the two project examples, the technology routes and the daily activity. Narrow screens use separate artwork. The SVGs need no scripts, external fonts or images. Only browsers reporting no motion preference select animated files. Every moving illustration also has a static fallback without CSS.
- The trace uses [the release's held-out JUnit records](https://github.com/tushar-cr7/heisenscope/tree/v0.1.0/eval/data/heldout). Filter history `h00` to the test named “returns the primary response before the fallback” and order by run index. Failures occur at 7 and 12. The percentages in the text refer to the [separate 1% noise experiment](https://github.com/tushar-cr7/heisenscope/blob/v0.1.0/eval/results.md), at ten runs.
- The policy drawing illustrates the [six-hour default](https://github.com/tushar-cr7/REVORA/blob/main/backend/app/domain/policy.py). The two-hour example is illustrative. No payment event was observed.
- The previous generator and contribution workflow are retained as inactive `.disabled` files. The old theme folders remain available for historical README links.

## Refresh

`reissue.yml` verifies pushes and pull requests with read-only access. After merging, the daily 02:23 UTC schedule and manual runs on main can write four files. The repository token goes only to the GitHub client. No extra credentials or paid services are needed.

Each row covers the latest 84 UTC dates including the refresh day. Bar heights use the maximum daily value for that row. Empty days are dots. Totals count activity, not performance.

- GitHub REST counts public, owned, non-fork repositories, including this profile. The activity series counts commits on the default branches of those projects except the profile. A commit on two repositories counts once in each. This measures repository history, including contributors and merges, not individual credit. Committer dates determine the day.
- LeetCode supplies all-time solved counts and a submission calendar. A submission can be unsuccessful or a repeat. The previous year's calendar keeps January continuous.
- Refreshes are independent. On an error the previous validated block keeps its timestamp and receives a cached label. Without a usable snapshot, rendering stops. The generator stores counts and dates only. Offline rebuilding never advances the clock.
