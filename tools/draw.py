"""Refresh Tushar Joshi's profile. Standard library only. See tools/README.md."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import sys
import urllib.request
from xml.etree import ElementTree

import night

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / 'data/state.json'
README = ROOT / 'README.md'
OUT = ROOT / 'assets/night'
GH_USER, LC_USER = 'tushar-cr7', 'Tusharr_07'
START, END = '<!-- telemetry:start -->', '<!-- telemetry:end -->'


def request_json(url, payload=None, headers=None):
    req = urllib.request.Request(url, data=payload, headers={'User-Agent': 'tushar-cr7-profile', **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as res:
        data = res.read(8_000_001)
        if len(data) > 8_000_000:
            raise ValueError('unexpected response size')
        return json.loads(data)


def github_pages(endpoint):
    headers = {'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'}
    if os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    for page in range(1, 11):
        rows = request_json(f'https://api.github.com{endpoint}&per_page=100&page={page}', headers=headers)
        if not isinstance(rows, list):
            raise ValueError('expected a list')
        yield from rows
        if len(rows) < 100:
            return
    raise ValueError('refusing to publish a partial count')


def fetch_github(today):
    start = (today - timedelta(days=83)).isoformat()
    repos = [r for r in github_pages(f'/users/{GH_USER}/repos?type=owner')
             if not r['private'] and not r['fork'] and r['owner']['login'].lower() == GH_USER]
    names = {r['name'] for r in repos}
    if GH_USER not in names or len(names) != len(repos):
        raise ValueError('incomplete or duplicate repositories')
    commits = Counter()
    for repo in repos:
        name = repo['name']
        if name == GH_USER or not repo['pushed_at'] or repo['pushed_at'][:10] < start or not repo['size']:
            continue
        if not re.fullmatch(r'[a-zA-Z0-9_.-]+', name) or name in ('.','..'):
            raise ValueError('invalid repository name')
        # Default branches only. Count commit records, not individual contribution credit.
        seen = set()
        for item in github_pages(f'/repos/{GH_USER}/{name}/commits?since={start}T00:00:00Z'):
            day = item['commit']['committer']['date'][:10]
            if start <= day <= today.isoformat() and item['sha'] not in seen:
                commits[day] += 1
                seen.add(item['sha'])
    return {'public_repos': len(repos), 'commits': dict(commits)}


def fetch_leetcode(today):
    query = """query($u:String!,$y:Int,$p:Int){matchedUser(username:$u){
      submitStatsGlobal{acSubmissionNum{difficulty count}}
      cur:userCalendar(year:$y){submissionCalendar}
      prev:userCalendar(year:$p){submissionCalendar}}}"""
    payload = json.dumps({'query': query, 'variables': {'u': LC_USER, 'y': today.year, 'p': today.year-1}}).encode()
    response = request_json('https://leetcode.com/graphql', payload,
                            {'Content-Type': 'application/json', 'Referer': f'https://leetcode.com/u/{LC_USER}/'})
    if response.get('errors'):
        raise ValueError('partial GraphQL result')
    u = response['data']['matchedUser']
    solved = {x['difficulty'].lower(): x['count'] for x in u['submitStatsGlobal']['acSubmissionNum']}
    calendar = {}
    for part in (u['prev'], u['cur']):
        for ts, n in json.loads(part['submissionCalendar']).items():
            day = datetime.fromtimestamp(int(ts),timezone.utc).date()
            if 0 <= (today-day).days < 84:
                calendar[day.isoformat()] = n
    return {'total': solved['all'], 'easy': solved['easy'], 'medium': solved['medium'],
            'hard': solved['hard'], 'calendar': calendar}


def validate(key, data):
    stamp = datetime.strptime(data['updated'], '%Y-%m-%d %H:%M UTC').date()
    if stamp.isoformat() != data['as_of']:
        raise ValueError('inconsistent date')
    if key == 'github':
        numbers = [data['public_repos']]
        points = data['commits']
    else:
        numbers = [data[k] for k in ('total','easy','medium','hard')]
        if sum(numbers[1:]) != numbers[0]:
            raise ValueError('inconsistent difficulty counts')
        points = data['calendar']
    if any(type(n) is not int or n < 0 for n in numbers+list(points.values())):
        raise ValueError('invalid count')
    if any(not 0 <= (stamp-date.fromisoformat(day)).days < 84 for day in points):
        raise ValueError('out of range')
    if type(data.get('cached',False)) is not bool:
        raise ValueError('invalid cache status')


def refresh(previous, now):
    result = {}
    for key, fetch in (('github',fetch_github), ('leetcode',fetch_leetcode)):
        try:
            record = dict(fetch(now.date()), as_of=now.date().isoformat(),
                          updated=now.strftime('%Y-%m-%d %H:%M UTC'))
            validate(key,record)
        except Exception as exc:
            # Avoid logging third-party responses or HTTP headers.
            print(f'::warning::{key} refresh failed ({type(exc).__name__}), retaining last verified sample',
                  file=sys.stderr)
            record = dict(previous[key], cached=True)
            validate(key,record)
        result[key] = record
    return result


def summary(s):
    g, lc = s['github'], s['leetcode']
    def stamp(data):
        return data['updated'] + (' · cached' if data.get('cached') else '')
    commits = sum(g['commits'].values())
    submissions = sum(lc['calendar'].values())
    return (f'**[GitHub](https://github.com/{GH_USER}?tab=repositories)** · {g["public_repos"]} public non-fork '
            f'repositories · {commits} commits on project default branches in 84 days.<br>\n'
            f'<sub>{stamp(g)} · Excludes profile updates from the commit count.</sub>\n\n'
            f'**[LeetCode](https://leetcode.com/u/{LC_USER}/)** · {lc["total"]} solved '
            f'({lc["easy"]} easy, {lc["medium"]} medium, {lc["hard"]} hard) · {submissions} submissions in 84 days.<br>\n'
            f'<sub>{stamp(lc)}</sub>')


def render(state, readme):
    for key in ('github','leetcode'):
        validate(key,state[key])
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(END) < readme.index(START):
        raise ValueError('missing, reversed or duplicate telemetry markers')
    new_text = readme.split(START)[0]+START+'\n'+summary(state)+'\n'+END+readme.split(END)[1]
    sheets = {'activity':night.activity(state), 'activity-small':night.activity(state,True),
              'routes':night.routes(), 'routes-small':night.routes(True), 'dawn':night.rail(True,dawn=True),
              'start':night.rail(), 'start-small':night.rail(compact=True), 'finish':night.rail(True),
              'goal':night.goal(), 'lost':night.lost()}
    for i, key in enumerate(('scope','vault','room')):
        sheets[key+'-stop'] = night.stop(i)
        sheets[key+'-flow'] = night.flow(i)
        sheets[key+'-progress'] = night.progress(i)
        for option in ('A','B'):
            sheets[key+'-'+option] = night.button(i,option)
    for name,body in list(sheets.items()):
        if '@keyframes' in body:
            sheets[name+'-still'] = re.sub(r'<style>.*?</style>', '', body, flags=re.S)
    files = {README:new_text, STATE:json.dumps(state,sort_keys=True,indent=2)+'\n'}
    for name, body in sheets.items():
        ElementTree.fromstring(body)
        files[OUT / f'{name}.svg'] = body
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument('--offline', action='store_true',help='regenerate from the committed snapshot')
    flags.add_argument('--check', action='store_true',help='verify the snapshot and outputs without writing or fetching')
    args = parser.parse_args()
    state = json.loads(STATE.read_text(encoding='utf-8'))
    if not (args.offline or args.check):
        state = refresh(state,datetime.now(timezone.utc))
    files = render(state,README.read_text(encoding='utf-8'))
    changed = [p for p,v in files.items() if not p.exists() or p.read_text(encoding='utf-8') != v]
    if args.check and changed:
        sys.exit('Out of date: '+', '.join(str(p.relative_to(ROOT)) for p in changed))
    for p in changed:
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(files[p],encoding='utf-8',newline='\n')
    print(f'Checked {len(files)} outputs, updated {len(changed)}.')


if __name__ == '__main__':
    main()
