#!/usr/bin/env python3
"""Generate GitHub profile SVGs using the GitHub API. Requires GITHUB_TOKEN."""
import json, os, urllib.request, html, pathlib
from datetime import datetime, timezone

USER='Nithin-Bhargav-07'
TOKEN=os.environ.get('GITHUB_TOKEN')
if not TOKEN: raise SystemExit('Set GITHUB_TOKEN to a GitHub token with access to public GraphQL data.')
query='''query($login:String!){ user(login:$login){ name login repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,orderBy:{field:UPDATED_AT,direction:DESC}){totalCount nodes{name nameWithOwner description url stargazerCount primaryLanguage{name}}} contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }'''
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':USER}}).encode(),headers={'Authorization':'Bearer '+TOKEN,'Content-Type':'application/json','User-Agent':'nithin-profile-generator'})
with urllib.request.urlopen(req,timeout=30) as response: data=json.load(response)
if data.get('errors') or not data.get('data',{}).get('user'): raise SystemExit('GitHub API error: '+str(data.get('errors','user not found')))
u=data['data']['user']; repos=u['repositories']['nodes']; cal=u['contributionsCollection']['contributionCalendar']; out=pathlib.Path(__file__).parent/'assets'; out.mkdir(exist_ok=True)
def esc(x):return html.escape(str(x),quote=True)
def svg(content,h):return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}" role="img"><style>text{{font-family:monospace}} .small{{font-size:10px;letter-spacing:2px;fill:#8fa1b9}} .head{{font-size:30px;letter-spacing:1px;fill:#ecf4fa;font-weight:bold}} .line{{stroke:#293950;stroke-width:1}} @keyframes fly{{0%{{transform:translateX(0)}}50%{{transform:translateX(430px)}}100%{{transform:translateX(0)}}}} @keyframes pulse{{0%,100%{{opacity:.2}}50%{{opacity:1}}}} @media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect width="900" height="{h}" rx="6" fill="#0b101b"/><rect x="1" y="1" width="898" height="{h-2}" rx="5" fill="none" stroke="#516580"/>{content}</svg>'''
hero=f'''<rect x="1" y="1" width="898" height="32" fill="#182338"/><rect x="20" y="14" width="7" height="7" fill="#f2bf58"/><text x="39" y="21" class="small" style="fill:#f2bf58">PROFILE / MISSION CONTROL</text><text x="876" y="21" text-anchor="end" class="small">CHENNAI · INDIA</text><text x="28" y="77" class="small" style="fill:#6dd3c1">ENGINEERING / AI / CLOUD</text><text x="28" y="119" class="head">NITHIN BHARGAV G</text><text x="29" y="146" style="font:13px monospace;fill:#b2c1d1">Building thoughtful software, one system at a time.</text><line x1="28" y1="170" x2="872" y2="170" class="line"/><text x="28" y="197" class="small">PUBLIC REPOSITORIES</text><text x="28" y="227" style="font:bold 24px monospace;fill:#f3f7fb">{u['repositories']['totalCount']:02d}</text><text x="274" y="197" class="small">CONTRIBUTIONS / YEAR</text><text x="274" y="227" style="font:bold 24px monospace;fill:#f3f7fb">{cal['totalContributions']}</text><text x="567" y="197" class="small">CURRENT FOCUS</text><text x="567" y="227" style="font:bold 15px monospace;fill:#6dd3c1">AI · BACKEND · CLOUD</text><circle cx="777" cy="100" r="40" fill="none" stroke="#344b61"/><circle cx="777" cy="100" r="24" fill="none" stroke="#516580"/><circle cx="777" cy="100" r="5" fill="#6dd3c1"/><circle cx="816" cy="90" r="3" fill="#f2bf58"/><circle cx="758" cy="84" r="2" fill="#e5eff7"/>'''
(out/'hero.svg').write_text(svg(hero,250))
weeks=cal['weeks'][-52:]; cells=[]
colors=['#172236','#213b46','#31695f','#55a78e','#8de0bd']
for x,w in enumerate(weeks):
 for y,d in enumerate(w['contributionDays']):
  n=d['contributionCount']; col=colors[0 if n==0 else 1 if n<3 else 2 if n<6 else 3 if n<10 else 4]
  cells.append(f'<rect x="{55+x*15}" y="{65+y*15}" width="11" height="11" rx="1" fill="{col}"><title>{esc(d["date"])}: {n} contributions</title></rect>')
shooter='''<rect x="1" y="1" width="898" height="32" fill="#182338"/><rect x="20" y="14" width="7" height="7" fill="#f2bf58"/><text x="39" y="21" class="small" style="fill:#f2bf58">CONTRIBUTION DEFENDER / AUTOPILOT</text><text x="875" y="21" text-anchor="end" class="small">LIVE DATA · ANIMATED PREVIEW</text>'''+''.join(cells)+'''<line x1="42" y1="208" x2="858" y2="208" stroke="#34465a" stroke-dasharray="2 7"/><g style="animation:fly 9s ease-in-out infinite"><path d="M75 205 L83 183 L91 205 L83 201 Z" fill="#f2bf58"/><path d="M83 198 L83 188" stroke="#fff2c9" stroke-width="2"/><rect x="82" y="168" width="2" height="8" fill="#6dd3c1" style="animation:pulse .9s infinite"/></g><text x="30" y="239" class="small">AUTOPILOT PREVIEW / PLAY THE GAME BELOW</text><text x="869" y="239" text-anchor="end" class="small">LESS  ···  MORE</text>'''
(out/'contributions.svg').write_text(svg(shooter,260))
print('Generated assets from GitHub:',len(repos),'repositories,',cal['totalContributions'],'contributions')
