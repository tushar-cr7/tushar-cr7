"""Network-free regression checks. Run via python -m unittest discover -s tools."""
import json
from datetime import date, datetime, timezone
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

import draw
from night import series


class Profile(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(draw.STATE.read_text(encoding='utf-8'))
        self.text = draw.README.read_text(encoding='utf-8')
        self.story = {p.name:p.read_text(encoding='utf-8') for p in
                      (draw.ROOT/'night-shift').glob('*.md')}
        self.now = datetime(2027, 1, 1, 8, 30, tzinfo=timezone.utc)

    def test_static_and_motion(self):
        files = draw.render(self.data, self.text)
        self.assertEqual(files, draw.render(self.data, self.text))
        motion = set()
        for file, body in files.items():
            if file.suffix != '.svg':
                continue
            self.assertIn('/assets/night/'+file.name, self.text+''.join(self.story.values()))
            root = ElementTree.fromstring(body)
            self.assertTrue(root.find('{*}title').text)
            for el in root.iter():
                self.assertNotIn(el.tag.split('}')[-1], ['script','foreignObject','image','a'])
                self.assertFalse(any(k.startswith('on') or k.endswith('href') for k in el.attrib))
            if '@keyframes' in body:
                motion.add(file.stem)
                self.assertIn('prefers-reduced-motion:no-preference', body)
        self.assertEqual(motion, {'start','start-small','finish','dawn','goal','scope-flow','vault-flow','room-flow'})
        for name in motion:
            self.assertNotIn('<style>', files[draw.OUT/(name+'-still.svg')])

    def test_links_and_images(self):
        for page in [draw.README, *(draw.ROOT/'night-shift').glob('*.md')]:
            text = page.read_text(encoding='utf-8')
            for tag in re.findall(r'<img [^>]+>',text):
                self.assertIn('alt="', tag)
            for url in re.findall(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)]+)\)',text):
                dest = ''.join(url)
                if dest.startswith(('https://','mailto:')):
                    continue
                if dest.startswith('#'):
                    self.assertIn('name="'+dest[1:]+'"',text)
                    continue
                target=(page.parent/dest).resolve()
                self.assertTrue(target.is_relative_to(draw.ROOT) and target.is_file(),dest)
        self.assertLess(sum(f.stat().st_size for f in draw.OUT.glob('*.webp')),2_000_000)

    def test_every_choice_and_retry(self):
        self.assertIn('href="./night-shift/01.md"',self.text)
        for n,answer in enumerate('BAB',1):
            page = self.story[f'0{n}.md']
            next_page = f'0{n+1}.md' if n<3 else 'rooftop.md'
            for choice in 'AB':
                dest = next_page if choice==answer else f'retry-0{n}.md'
                self.assertIn(f'](./{dest})',page)
                self.assertRegex(page,rf'href="\./{re.escape(dest)}"><img [^>]+-{choice}\.svg')
            self.assertIn(f'**Stop {n} clear.**',self.story[next_page])
            self.assertIn(f'[Try again](./0{n}.md)',self.story[f'retry-0{n}.md'])
        self.assertIn('[Play again](./01.md)',self.story['rooftop.md'])

    def test_markers(self):
        for malformed in ('', self.text+draw.END, draw.END+draw.START):
            with self.assertRaises(ValueError):
                draw.render(self.data, malformed)

    def test_partial_outage(self):
        with patch('draw.sys.stderr'), patch('draw.fetch_github',return_value={'public_repos':7,'commits':{}}), \
             patch('draw.fetch_leetcode',side_effect=TimeoutError):
            new = draw.refresh(self.data,self.now)
        self.assertEqual(new['github']['updated'],'2027-01-01 08:30 UTC')
        self.assertEqual(new['leetcode'], dict(self.data['leetcode'],cached=True))
        self.assertIn('cached',draw.summary(new))

    def test_malformed_responses_never_publish_zeroes(self):
        with patch('draw.sys.stderr'), patch('draw.fetch_github',return_value={}), \
             patch('draw.fetch_leetcode',return_value=dict(self.data['leetcode'],total=-1)):
            new = draw.refresh(self.data,self.now)
        self.assertEqual(new,{k:dict(v,cached=True) for k,v in self.data.items()})

    def test_public_only_and_no_profile_commits(self):
        def pages(url):
            if '/users/' in url:
                repo = dict(private=False, fork=False, owner={'login':draw.GH_USER},
                            pushed_at='2026-12-29',size=1)
                return [dict(repo,name=draw.GH_USER),dict(repo,name='project'),
                        dict(repo,name='nonpublic',private=True),dict(repo,name='other',fork=True)]
            self.assertIn('/project/commits?',url)
            return [{'sha':'a','commit':{'committer':{'date':'2026-12-29T10:30:00Z'}}}]*2
        with patch('draw.github_pages',side_effect=pages):
            self.assertEqual(draw.fetch_github(self.now.date()),{'public_repos':2,'commits':{'2026-12-29':1}})

    def test_year_boundary(self):
        def calendar(day):
            ts = int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())
            return {'submissionCalendar':json.dumps({ts:2})}
        user = {'cur':calendar('2027-01-01'),'prev':calendar('2026-12-31'),
                'submitStatsGlobal':{'acSubmissionNum':[{'difficulty':d,'count':n}
                    for d,n in zip(['All','Easy','Medium','Hard'],[3,1,2,0])]}}
        with patch('draw.request_json',return_value={'data':{'matchedUser':user}}):
            lc = dict(draw.fetch_leetcode(self.now.date()),as_of='2027-01-01')
        start, days = series(lc,'calendar')
        self.assertEqual(start,date(2026,10,10))
        self.assertEqual(days,[0]*82+[2,2])


if __name__ == '__main__':
    unittest.main()
