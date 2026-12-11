import json, urllib.request, datetime, pathlib
repos=[]
for page in range(1, 21):
    req=urllib.request.Request(f'https://api.github.com/users/cron613/repos?per_page=100&page={page}',headers={'User-Agent':'MIA-archive'})
    with urllib.request.urlopen(req,timeout=30) as response: batch=json.load(response)
    repos.extend(batch)
    if len(batch)<100: break
labels=[('PUBLIC REPOSITORIES',len(repos)),('STARS',sum(r['stargazers_count'] for r in repos)),('FORKS',sum(r['forks_count'] for r in repos))]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="150"><rect width="960" height="150" rx="8" fill="#111"/>']
for i,(label,value) in enumerate(labels):
    x=20+i*310
    svg.append(f'<rect x="{x}" y="15" width="300" height="95" rx="5" fill="#191919" stroke="#777"/><g font-family="monospace" fill="#eee"><text x="{x+16}" y="42" font-size="13">{label}</text><text x="{x+16}" y="85" font-size="30">{value}</text></g>')
svg.append(f'<text x="20" y="135" fill="#aaa" font-family="monospace" font-size="12">SYNC / {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC</text></svg>')
pathlib.Path('assets/telemetry.svg').write_text(''.join(svg),encoding='utf-8')
