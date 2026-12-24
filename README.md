# How much memory do self-hosted apps use?

We installed 188 self-hosted apps, one at a time, and wrote down the most memory each one used. This is the whole table.

<picture><source media="(prefers-color-scheme: dark)" srcset="chart-dark.svg"><img src="chart-light.svg" alt="Bar chart. Of 118 apps without a separate database, 46 used up to 50 MB; 20 used 51 to 100 MB; 28 used 101 to 250 MB; 12 used 251 to 500 MB; 7 used 501 to 1000 MB; 5 used over 1000 MB." width="760"></picture>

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

We measured 14 of the apps again, 3 times each, on a clean machine of its own with nobody using it: the first start, then minutes 5 to 7 at rest, then a restart. The figures are the middle one of the 3 runs.

| App | First start, MB | At rest, MB | Restart, MB |
| --- | ---: | ---: | ---: |
| n8n | 891 | 400 | 727 |
| ghost | 225 | 158 | 154 |
| trilium | 69 | 49 | 68 |
| nocodb | 769 | 567 | 738 |
| memos | 18 | 14 | 17 |
| gitea | 78 | 61 | 75 |
| uptime-kuma | 134 | 107 | 127 |
| grafana | 255 | 225 | 240 |
| freshrss | 23 | 22 | 22 |
| metabase | 1,976 | 1,934 | 1,957 |
| stirling-pdf | 799 | 798 | 787 |
| changedetection | 107 | 107 | 66 |
| vaultwarden | 26 | 26 | 26 |
| mealie | 278 | 281 | 257 |

One app stands out: **n8n** takes about 891 MB for its first half minute, then drops to about 400 MB. Its page opens long before that, so you don't see it. This was version 2.50.19; the newest one, 3.7.5, does the same. That was on a machine with 16 GB; [with less memory it takes less](#how-little-memory-can-n8n-run-with).

![Line chart of n8n's memory after its start: about 890 MB until second 31, then about 400 MB. Its page opens after 4.4 seconds.](n8n-memory-first-minute.png)

(The chart is one of the 3 starts, as numbers in [n8n-first-start.csv](n8n-first-start.csv).)

Of the other 13, 7 hardly change (15 % or less), and none takes more than 42 % extra to start.

The test is [start-and-rest.sh](start-and-rest.sh), the numbers are in [start-and-rest.csv](start-and-rest.csv). It ran on GitHub's own machines, so [every raw result is public](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/start-and-rest.yml). These numbers can differ from the big table below, because the machines are different.

## How little memory can n8n run with?

We started n8n 3.7.5, the newest version, and 2.50.19, the newest of the older version 2 line, with less and less memory (a hard limit, no swap). We watched each start for three minutes. No workflows, nobody using it.

| Memory it may use | 3.7.5: most, MB | last minute, MB | result | 2.50.19: most, MB | last minute, MB | result |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| no limit (16 GB machine) | 823 | 415 | runs | 904 | 402 | runs |
| 4096 MB | not tried | |  | 858 | 399 | runs |
| 2048 MB | 798 | 405 | runs | 750 | 387 | runs |
| 1024 MB | 646 | 395 | runs | 606 | 369 | runs |
| 768 MB | 563 | 395 | runs | 579 | 376 | runs |
| 640 MB | 529 | 390 | runs | 513 | 369 | runs |
| 512 MB | 430 | - | crashed 10 times | 436 | - | crashed 10 times |
| 384 MB | not tried | |  | 383 | - | crashed 11 times |

With 512 MB the page opens and n8n crashes about 16 seconds after its start, again and again. Node.js keeps about half of the memory it may use for the program's own data, and 256 MB is too little for these versions. With 2.50.19 we also tried `NODE_OPTIONS=--max-old-space-size=320`. It ran in all 6 tries, but with 487 to 511 of its 512 MB in use before any work. With 384 or 448 the whole container goes over 512 MB and Linux kills it.

The test is [n8n-small-server.sh](n8n-small-server.sh), the numbers are in [n8n-small-server.csv](n8n-small-server.csv), and [every raw result is public](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/n8n-small-server.yml).

## n8n from 2020 to today

![Line chart: at rest n8n stayed near 140 MB until early 2025 and takes 425 MB in December 2026. At its start it went from 158 to 884 MB.](n8n-memory-2020-to-2026.png)

Guides often say that a quiet n8n needs about 100 MB. That was nearly true until early 2025. Version 1.120 (November 2025) took 192 MB at rest, 2.0 (December 2025) 266 MB, and 3.7.5, the newest, takes 425 MB. Part of it is the task runner, a second program that n8n starts by default since version 2.0. It took up to 129 MB.

20 versions, 3 runs each, the middle one: [n8n-versions.csv](n8n-versions.csv). The chart leaves out 2.50.19, which came out after version 3. [Every raw result](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/n8n-versions.yml).

### n8n 3: how much memory does it need?

| Version | Published | At rest, MB | At its start, MB |
| --- | --- | ---: | ---: |
| 3.0.0 | 2026-10-27 | 392 | 816 |
| 3.2.0 | 2026-11-10 | 411 | 851 |
| 3.4.4 | 2026-12-04 | 417 | 916 |
| 3.7.5 | 2026-12-23 | 425 | 884 |

So version 3 needs about as much as the last versions of n8n 2 (2.50.19: 404 MB at rest, 930 MB at its start). Give it 640 MB or more. With 512 MB, 3.7.5 crashes: see [above](#how-little-memory-can-n8n-run-with). That is an empty n8n: your workflows come on top.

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
{'version': '3.7.5', 'published': '2026-12-23', 'runs': '3', 'page_opens_s': '5.7', 'first_start_mb': '884', 'at_rest_mb': '425', 'restarts': '0'}
