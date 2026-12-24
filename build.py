import csv
R=list(csv.DictReader(open('app-memory.csv',newline=''))); K='most memory used (MB)'; D='most memory its databases used (MB)'
A=[r for r in R if not r['its own databases']]; m=sorted(int(r[K]) for r in A); assert len(R)==188 and len(A)==118
B=[('up to 50 MB',0,50),('51 to 100 MB',51,100),('101 to 250 MB',101,250),('251 to 500 MB',251,500),('501 to 1000 MB',501,1000),('over 1000 MB',1001,10**6)]
n=[(t,sum(a<=v<=b for v in m)) for t,a,b in B]; assert sum(x for _,x in n)==118; print(n)
for name,bg,ink,soft,bar in (('chart-light',"#ffffff","#1f2328","#59636e","#2a78d6"),('chart-dark',"#0d1117","#f0f6fc","#9198a1","#3987e5")):
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="310" viewBox="0 0 760 310" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" role="img" aria-label="Of 118 apps without a separate database, '+'; '.join(f'{c} used {t}' for t,c in n)+f'"><rect width="760" height="310" fill="{bg}"/><text x="24" y="34" font-size="18" font-weight="600" fill="{ink}">118 apps that need no separate database, by the most memory each used</text>']
    for i,(t,c) in enumerate(n):
        y=62+i*39; w=c/46*480; s.append(f'<text x="150" y="{y+17}" font-size="14" text-anchor="end" fill="{soft}">{t}</text><path d="M162 {y}h{w-4:.1f}a4 4 0 0 1 4 4v16a4 4 0 0 1 -4 4h-{w-4:.1f}z" fill="{bar}"/><text x="{162+w+10:.1f}" y="{y+17}" font-size="14" font-weight="600" fill="{ink}">{c} apps</text>')
    open(name+'.svg','w').write(''.join(s)+'</svg>\n')
def row(r):
    db=r['its own databases']; inc='included' in db
    d='none' if not db else ('MySQL, already counted' if inc else f"{db}, {r[D]} MB"+('' if r['databases measured with this app']=='yes' else ' *'))
    return f"| {r['app']} | {r['what it does']} | {int(r[K]):,} | {d} |"
S=list(csv.DictReader(open('start-and-rest.csv',newline=''))); A1,A2,A3=(list(S[0])[i] for i in (2,3,4))
S.sort(key=lambda r:-int(r[A1])/int(r[A2]))
SR='\n'.join(f"| {r['app']} | {int(r[A1]):,} | {int(r[A2]):,} | {int(r[A3]):,} |" for r in S)
N=S[0]; O=S[1:]; most=max(int(r[A1])/int(r[A2]) for r in O)
assert N['app']=='n8n' and int(N[A1])>=2*int(N[A2]) and most<1.6 and len({r['runs'] for r in S})==1, 'the words below no longer fit the numbers'
RUNS=S[0]['runs']; even=sum(int(r[A1])<=1.15*int(r[A2]) for r in O)
T='\n'.join(row(r) for r in sorted(R,key=lambda r:(int(r[K]),r['app'].lower())))
# n8n with little memory, and n8n over the years
SM=list(csv.DictReader(open('n8n-small-server.csv',newline=''))); L2='2.50.19'; H={r['node_heap_mb']:r for r in SM if r['limit_mb']=='512' and r['version']==L2}
VL=list(csv.DictReader(open('n8n-versions.csv',newline=''))); VV={r['version']:r for r in VL}; F,T=VL[0],VL[-1]; assert T['version']=='3.7.5'
fine=lambda r:r['runs']==r['runs_without_a_restart']
SB={(r['version'],r['limit_mb']):r for r in SM if r['node_heap_mb']=='none'}
cell=lambda r:f"{r['most_mb']} | {r['last_minute_mb'] if fine(r) else '-'} | {'runs' if fine(r) else 'crashed '+r['restarts_in_3_min']+' times'}" if r else 'not tried | | '
LR='\n'.join(f"| {'no limit (16 GB machine)' if m=='none' else m+' MB'} | {cell(SB.get((T['version'],m)))} | {cell(SB.get((L2,m)))} |" for m in ('none','4096','2048','1024','768','640','512','384'))
assert all(int(r['runs'])>=3 and fine(r)==(m not in ('512','384')) for (v,m),r in SB.items()) and fine(H['320']) and all(r['runs_without_a_restart']=='0' for r in (H['384'],H['448'],H['none']))
assert all(120<=int(VV[v]['at_rest_mb'])<=145 for v in ('1.0.0','1.20.0','1.40.0','1.60.0','1.80.0')) and all(r['runs']=='3' and r['restarts']=='0' for r in VL)
open('README.md','w').write(f'''# How much memory do self-hosted apps use?

We installed 188 self-hosted apps, one at a time, and wrote down the most memory each one used. This is the whole table.

<picture><source media="(prefers-color-scheme: dark)" srcset="chart-dark.svg"><img src="chart-light.svg" alt="Bar chart. Of 118 apps without a separate database, {'; '.join(f'{c} used {t}' for t,c in n)}." width="760"></picture>

- 118 of the 188 apps need no separate database. Half of those used 83 MB or less.
- 46 of them used 50 MB or less.
- 163 of all 188 stayed at or under 512 MB, their databases not counted.

**Get the data:** [app-memory.csv](app-memory.csv), copied on 24 December 2026. The newest version is always [on our website](https://www.1clickops.com/press/app-memory.csv).

## What the numbers mean

- **It is a quiet app.** Nobody was using it and it had almost no data. Your number grows with your visitors and your files.
- **It is the start, not a normal day.** We read `docker stats` every few seconds, from the start until the first real page opened, and a few seconds more. A very short peak between two looks can be missed.
- **The app's own containers.** All parts of an app are counted together. A separate database is in its own column.
- **The test servers** had 4 or 6 processor cores and 11 to 19 GB of memory. An app that takes more when it finds more can use less on a small server.
- Measured in December 2026. A newer version of an app can be different.

So treat it as the least you need, and leave room. We add 50 % when we work out a server size.

## Does an app need less once it has started?

We measured {len(S)} of the apps again, {RUNS} times each, on a clean machine of its own with nobody using it: the first start, then minutes 5 to 7 at rest, then a restart. The figures are the middle one of the {RUNS} runs.

| App | First start, MB | At rest, MB | Restart, MB |
| --- | ---: | ---: | ---: |
{SR}

One app stands out: **n8n** takes about {int(N[A1]):,} MB for its first half minute, then drops to about {int(N[A2]):,} MB. Its page opens long before that, so you don't see it. This was version {L2}; the newest one, {T['version']}, does the same. That was on a machine with 16 GB; [with less memory it takes less](#how-little-memory-can-n8n-run-with).

![Line chart of n8n's memory after its start: about 890 MB until second 31, then about 400 MB. Its page opens after 4.4 seconds.](n8n-memory-first-minute.png)

(The chart is one of the {RUNS} starts, as numbers in [n8n-first-start.csv](n8n-first-start.csv).)

Of the other {len(O)}, {even} hardly change (15 % or less), and none takes more than {round((most-1)*100)} % extra to start.

The test is [start-and-rest.sh](start-and-rest.sh), the numbers are in [start-and-rest.csv](start-and-rest.csv). It ran on GitHub's own machines, so [every raw result is public](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/start-and-rest.yml). These numbers can differ from the big table below, because the machines are different.

## How little memory can n8n run with?

We started n8n {T['version']}, the newest version, and {L2}, the newest of the older version 2 line, with less and less memory (a hard limit, no swap). We watched each start for three minutes. No workflows, nobody using it.

| Memory it may use | {T['version']}: most, MB | last minute, MB | result | {L2}: most, MB | last minute, MB | result |
| --- | ---: | ---: | --- | ---: | ---: | --- |
{LR}

With 512 MB the page opens and n8n crashes about 16 seconds after its start, again and again. Node.js keeps about half of the memory it may use for the program's own data, and 256 MB is too little for these versions. With {L2} we also tried `NODE_OPTIONS=--max-old-space-size=320`. It ran in all {H['320']['runs']} tries, but with {H['320']['most_mb_lowest_run']} to {H['320']['most_mb_highest_run']} of its 512 MB in use before any work. With 384 or 448 the whole container goes over 512 MB and Linux kills it.

The test is [n8n-small-server.sh](n8n-small-server.sh), the numbers are in [n8n-small-server.csv](n8n-small-server.csv), and [every raw result is public](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/n8n-small-server.yml).

## n8n from 2020 to today

![Line chart: at rest n8n stayed near 140 MB until early 2025 and takes {T['at_rest_mb']} MB in December 2026. At its start it went from {F['first_start_mb']} to {T['first_start_mb']} MB.](n8n-memory-2020-to-2026.png)

Guides often say that a quiet n8n needs about 100 MB. That was nearly true until early 2025. Version 1.120 (November 2025) took {VV['1.120.0']['at_rest_mb']} MB at rest, 2.0 (December 2025) {VV['2.0.0']['at_rest_mb']} MB, and {T['version']}, the newest, takes {T['at_rest_mb']} MB. Part of it is the task runner, a second program that n8n starts by default since version 2.0. It took up to 129 MB.

{len(VL)} versions, 3 runs each, the middle one: [n8n-versions.csv](n8n-versions.csv). The chart leaves out {L2}, which came out after version 3. [Every raw result](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/n8n-versions.yml).

### n8n 3: how much memory does it need?

| Version | Published | At rest, MB | At its start, MB |
| --- | --- | ---: | ---: |
{chr(10).join(f"| {r['version']} | {r['published']} | {r['at_rest_mb']} | {r['first_start_mb']} |" for r in VL if r['version'].startswith('3.'))}

So version 3 needs about as much as the last versions of n8n 2 ({L2}: {VV[L2]['at_rest_mb']} MB at rest, {VV[L2]['first_start_mb']} MB at its start). Give it 640 MB or more. With 512 MB, 3.7.5 crashes: see [above](#how-little-memory-can-n8n-run-with). That is an empty n8n: your workflows come on top.

## Measure your own

[peak-memory.sh](peak-memory.sh) does the same for any Docker Compose project. Start it first, then start the app in another window:

```bash
./peak-memory.sh my-project 120
```

It prints each new peak, and the highest one at the end.

## Did you get another number?

[Send it to us](https://github.com/1clickops/self-hosted-app-memory/issues/new?template=numbers.yml), with the app's version and how you measured. Real use with real data is the part we can't test here, so those numbers help most.

You can use this table in an article or a project. Please link to where you got it.

## Who made this

[1ClickOps](https://www.1clickops.com), a paid service that installs apps like these on a server you rent. We needed the numbers to tell people [what size of server to get](https://www.1clickops.com/server-size). The table does not depend on us: every app here also runs without 1ClickOps. An AI assistant helped write this page. The numbers come from the test.

## All 188 apps

Smallest first, in MB. A star (*) means we have not measured the database with this app, so it shows the most that a database of that kind used beside another app.

| App | What it does | App, MB | Separate database |
| --- | --- | ---: | --- |
{T}
''')
