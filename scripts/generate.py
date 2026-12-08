import os, json, urllib.request, datetime, calendar, html
from pathlib import Path
user='aziz-boujaada'
token=os.getenv('GH_TOKEN')
weeks=[]; total=followers=repos=None
if token:
    q='query($login:String!){user(login:$login){followers{totalCount} repositories(ownerAffiliations:OWNER,privacy:PUBLIC){totalCount} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'
    req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':q,'variables':{'login':user}}).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'profile-generator'})
    with urllib.request.urlopen(req,timeout=30) as r: data=json.load(r)
    if data.get('errors'): raise RuntimeError(data['errors'])
    u=data['data']['user']; followers=u['followers']['totalCount']; repos=u['repositories']['totalCount']; c=u['contributionsCollection']['contributionCalendar']; total=c['totalContributions']; weeks=c['weeks']
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="1490" viewBox="0 0 880 1490" role="img"><title>Aziz Boujaada developer profile</title>','<rect width="880" height="1490" rx="16" fill="#101114"/>']
def rect(x,y,w,h,fill='#191a1e',rx=10,stroke='none'):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>')
def txt(x,y,s,size=16,color='#f4f4f5',weight=400,mono=False):
    svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="{ "monospace" if mono else "Arial,sans-serif"}">{html.escape(str(s))}</text>')
Y='#f8ef25'; M='#a5a6ad'
txt(32,36,'aziz-boujaada / README.md',12,M,400,True)
txt(32,105,'Hi, I’m',44,weight=700); rect(190,64,132,54,Y,5); txt(202,105,'Aziz.',44,'#111',700)
txt(34,145,'Full Stack Software Developer',23,weight=700)
txt(34,175,'Building reliable APIs, intelligent automation and web applications.',16,M)
txt(34,205,'YOUCODE · UM6P  /  MOROCCO',12,Y,700,True)
for x,w,s in [(34,178,'Java / Spring Boot'),(222,165,'Laravel / React'),(397,155,'DevOps / CI-CD')]:
    rect(x,225,w,32,'#191a1e',16,'#383a32'); txt(x+12,246,s,13,Y,400,True)
txt(34,304,'On GitHub',25,weight=700)
for i,(v,label) in enumerate([(total,'Contributions / last year'),(repos,'Public repositories'),(followers,'Followers')]):
    x=34+i*275; bg=Y if i==0 else '#191a1e'; fg='#111' if i==0 else '#f4f4f5'; rect(x,325,262,112,bg); txt(x+16,377,'—' if v is None else f'{v:,}',40,fg,700); txt(x+16,410,label,14,'#303020' if i==0 else M)
txt(34,480,'Contribution activity',24,weight=700)
txt(34,505,'Last 6 months · GitHub contribution calendar',13,M)
rect(34,520,812,220)
recent=weeks[-27:]; values=[d['contributionCount'] for w in recent for d in w['contributionDays']]; peak=max(values,default=1) or 1
for i in range(27):
    days=recent[i]['contributionDays'] if i<len(recent) else []
    for j in range(7):
        d=days[j] if j<len(days) else None
        # Date determines weekday, including partial weeks.
        if recent and not d: continue
        n=d['contributionCount'] if d else 0
        row=(datetime.date.fromisoformat(d['date']).weekday()+1)%7 if d else j
        color=('#28292d','#554f17','#9b9019','#d4c923',Y)[0 if n==0 else min(4,1+int(4*(n-1)/peak))]
        rect(60+i*28,540+row*23,21,18,color,3)
        if n: txt(63+i*28,553+row*23,str(n),9,'#111' if color in (Y,'#d4c923') else '#fff',600)
txt(60,719,'Less  ▪  More' if weeks else 'Preview · live data will appear after the first workflow run',12,M)
txt(34,785,'Monthly activity',24,weight=700)
rect(34,805,812,185)
months={}
for w in weeks:
    for d in w['contributionDays']:
        k=d['date'][:7]; months[k]=months.get(k,0)+d['contributionCount']
items=sorted(months.items())[-12:]; maxval=max(months.values(),default=1) or 1
for i,(k,n) in enumerate(items):
    x=55+i*65; h=max(2,110*n/maxval); rect(x,950-h,42,h,Y if n==maxval else '#414248',4); txt(x,944-h,str(n),11,M); txt(x,973,calendar.month_abbr[int(k[5:])],12,M)
if not items: txt(55,900,'Monthly totals will be populated by GitHub Actions.',15,M)
rect(34,1020,812,210,'#17181b');
for i,c in enumerate(['#ff625f','#f5c451','#75cc78']): rect(50+i*17,1035,10,10,c,5)
txt(330,1045,'aziz@dev:~',12,M,400,True)
for i,(s,c) in enumerate([('$ whoami',Y),('aziz — full stack developer', '#f4f4f5'),('$ cat stack.txt',Y),('Java · Spring Boot · Laravel · React · Angular · Flutter','#f4f4f5'),('PostgreSQL · MySQL · Docker · Jenkins · SonarQube · JaCoCo','#f4f4f5'),('$ echo "Build. Test. Deploy. Repeat."',Y)]): txt(53,1080+i*25,s,15,c,400,True)
txt(34,1270,'Selected projects',24,weight=700)
for i,(name,desc) in enumerate([('JobPilot AI','AI automation / n8n'),('EventPro','Spring Boot / ticketing'),('GoTogether','Carpooling / REST APIs'),('NextAct ERP','Laravel / commerce')]):
    x=34+(i%2)*411; y=1290+(i//2)*66; rect(x,y,400,58); txt(x+12,y+23,name,17,Y,700); txt(x+12,y+44,desc,13,M)
txt(34,1450,'BUILD  /  TEST  /  DEPLOY  /  LEARN',13,Y,700,True)
txt(570,1450,'github.com/aziz-boujaada',12,M)
svg.append('</svg>'); Path('assets').mkdir(exist_ok=True); Path('assets/profile.svg').write_text('\n'.join(svg))
