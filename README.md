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

One app stands out: **n8n** takes about 891 MB for its first half minute, then drops to about 400 MB. Its page opens long before that, so you don't see it. That was on a machine with 16 GB. With less memory it takes less: we are testing how little is enough.

![Line chart of n8n's memory after its start: about 890 MB until second 31, then about 400 MB. Its page opens after 4.4 seconds.](n8n-memory-first-minute.png)

(The chart is one of the 3 starts, as numbers in [n8n-first-start.csv](n8n-first-start.csv).)

Of the other 13, 7 hardly change (15 % or less), and none takes more than 42 % extra to start.

The test is [start-and-rest.sh](start-and-rest.sh), the numbers are in [start-and-rest.csv](start-and-rest.csv). It ran on GitHub's own machines, so [every raw result is public](https://github.com/1clickops/self-hosted-app-memory/actions/workflows/start-and-rest.yml). These numbers can differ from the big table below, because the machines are different.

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
| Drawnix | Whiteboard, mind maps and flowcharts | 1 | none |
| Dufs | Files in your browser | 1 | none |
| BentoPDF | PDF tools | 4 | none |
| yarr | A simple news and blog reader | 4 | none |
| CyberChef | Data conversion | 5 | none |
| Fusion | A lightweight news and blog reader | 5 | none |
| Itemized | Home inventory and expiry dates | 5 | none |
| FMD Server | Find your lost Android phone | 6 | none |
| Gotify | Push notifications | 6 | none |
| IT Tools | Handy everyday tools | 6 | none |
| drawDB | Draw database diagrams | 7 | none |
| Mailpit | Email testing | 7 | none |
| OmniTools | Everyday file tools | 9 | none |
| PodFetch | Podcasts | 9 | none |
| Statping-ng | Status page and uptime checks | 10 | none |
| LeafWiki | A simple wiki in folders | 12 | none |
| Beszel | Server monitoring | 13 | none |
| DBX | Look into your databases in the browser | 13 | none |
| SendDock | Email newsletters | 13 | PostgreSQL and Redis, 139 MB * |
| Legejo | E-book library | 14 | none |
| MAZANOKE | Picture shrinker | 14 | none |
| Miniflux | News reader | 15 | PostgreSQL, 61 MB |
| WriteFreely | A simple blog for your writing | 16 | none |
| OpenList | All your files and cloud drives on one page | 17 | none |
| OpenTodo | Tasks and to-do lists | 19 | none |
| Semaphore UI | Run Ansible and Terraform from a page | 21 | PostgreSQL, 104 MB * |
| FreshRSS | RSS reader | 22 | none |
| Gitea Mirror | Copy your GitHub repositories to your own Gitea | 22 | none |
| Syncthing | File sync | 22 | none |
| Rustrak | Error tracking for your apps | 24 | none |
| Vaultwarden | Password manager | 24 | none |
| YOURLS | Short links | 24 | MySQL, 362 MB |
| Opengist | Self-hosted pastebin | 25 | none |
| Vikunja | To-do and projects | 28 | none |
| draw.io | Diagram editor | 29 | none |
| Komari | Watch your servers' health | 29 | none |
| SilverBullet | Notes | 29 | none |
| Listmonk | Newsletters | 31 | PostgreSQL, 36 MB |
| Radicale | Calendars and contacts, small and simple | 31 | none |
| GoatCounter | Website visitor stats | 32 | none |
| Windshift | Projects and tasks for teams | 33 | none |
| GatherGate | Collect documents from clients | 34 | none |
| Grocy | Household ERP | 34 | none |
| Chatto | Team chat | 35 | none |
| Chevereto | Image hosting | 38 | MySQL, 434 MB * |
| LimeSurvey | Surveys and questionnaires | 41 | MariaDB, 97 MB |
| copyparty | File server | 42 | none |
| LubeLogger | Car maintenance log | 42 | none |
| Ontime | Timers and running order for live events | 45 | none |
| PairDrop | Send files between devices | 46 | none |
| LibreDesk | Customer support inbox | 47 | PostgreSQL and Redis, 139 MB |
| flatnotes | Notes | 49 | none |
| ByteStash | Code snippets | 50 | none |
| PsiTransfer | Send big files with a link | 50 | none |
| InfluxDB | A database for measurements over time | 51 | none |
| Inkvoice | Invoices and quotes | 52 | none |
| Quire Ink | Personal blog | 52 | none |
| ClassicPress | Website and blog | 53 | MariaDB, 86 MB |
| EspoCRM | Customers and sales | 57 | MariaDB, 117 MB |
| SnappyMail | Webmail for your own mail server | 59 | none |
| Uptime Kotlin | Uptime monitoring and status pages | 61 | PostgreSQL, 104 MB * |
| Dagu | Scheduled jobs and workflows | 65 | none |
| SiYuan | Notes and knowledge base | 65 | none |
| Cypht | One webmail for all your mail accounts | 67 | MariaDB, 97 MB |
| CodeX Docs | A simple documentation site | 68 | none |
| Trilium Notes | Knowledge base | 69 | none |
| Dolibarr | Business management (ERP and CRM) | 71 | MariaDB, 162 MB * |
| TimeTagger | Simple time tracking | 73 | none |
| Memos | Quick notes | 80 | none |
| Audiobookshelf | Audiobooks and podcasts | 82 | none |
| marimo | Python notebooks | 82 | none |
| Domain Locker | Keep track of your domain names | 83 | none |
| Firefly III | Personal finances | 83 | PostgreSQL, 35 MB |
| Koel | Your own music streaming | 84 | PostgreSQL, 104 MB * |
| CertMate | HTTPS certificates for your domains | 86 | none |
| Pocket ID | Passkey sign-in for your other apps | 86 | none |
| Wiki.js | Team wiki | 86 | none |
| Davis | Calendars and contacts for a family or team | 87 | MariaDB, 162 MB * |
| OpenHabitTracker | Habits, tasks and notes | 87 | none |
| Readeck | Read-later | 87 | none |
| Joomla | Website and content management | 92 | MariaDB, 128 MB |
| CommaFeed | RSS reader | 94 | none |
| Mautic | Email marketing and campaigns | 94 | MariaDB, 120 MB |
| An Otter Wiki | Simple wiki | 99 | none |
| Verdaccio | Private npm registry | 102 | none |
| Executor | Your accounts for AI assistants | 104 | none |
| Forgejo | Git hosting | 104 | PostgreSQL, 104 MB * |
| CiviCRM | Contacts, members and donations for a charity or club | 105 | MariaDB, 162 MB |
| OpenCode | An AI coding agent in your browser | 105 | none |
| SerpBear | Track where your site ranks on Google | 106 | none |
| Excaliself | Whiteboard drawings | 107 | PostgreSQL, 104 MB * |
| code-server | VS Code in the browser | 108 | none |
| FreeScout | Shared support inbox | 116 | MariaDB, 162 MB * |
| Life Console | Week planner | 116 | PostgreSQL, 104 MB * |
| RStudio Server | R for data analysis, in the browser | 118 | none |
| InvoiceShelf | Invoices and estimates | 123 | PostgreSQL, 104 MB * |
| Instatic | Website builder | 126 | none |
| Change Detection | Website change alerts | 127 | none |
| Kimai | Time tracking | 127 | MySQL, 434 MB |
| Snipe-IT | Track equipment and licences | 127 | MariaDB, 118 MB |
| Uptime Kuma | Uptime monitoring | 135 | none |
| Monica | Personal relationships | 138 | MariaDB, 162 MB * |
| Ackee | Website visitor statistics | 141 | MongoDB, 165 MB |
| Erugo | Share files with a link | 142 | none |
| Calnode | Booking page for meetings | 144 | none |
| MyLinks | Bookmarks | 145 | PostgreSQL, 104 MB * |
| MCPHub | One address for your AI tools | 158 | none |
| Squidex | A headless content manager | 160 | MongoDB, 165 MB * |
| Part-DB | Electronics parts inventory | 161 | PostgreSQL, 39 MB |
| Node-RED | Event wiring | 162 | none |
| Nitropage | Website builder | 170 | none |
| Gitea | Git hosting | 171 | none |
| KitchenOwl | Shopping lists, recipes and meal plans | 171 | none |
| PrivatePaste | Clipboard sync between your devices | 172 | none |
| GlitchTip | Error tracking | 174 | PostgreSQL and Redis, 139 MB * |
| Planka | Task boards | 175 | PostgreSQL, 104 MB * |
| Prefect | Schedule and watch your Python workflows | 178 | PostgreSQL, 104 MB * |
| Odoo | Run your business: sales, invoices, stock and more | 179 | PostgreSQL, 104 MB * |
| linkding | Bookmarks | 182 | none |
| DocuSeal | Document signing | 185 | none |
| Leantime | Projects, goals and time | 191 | MySQL, 434 MB * |
| Gramps Web | Family tree | 202 | none |
| Lychee | Photo albums | 210 | PostgreSQL, 104 MB * |
| LaraPaper | Server for TRMNL e-ink displays | 211 | none |
| LinkAce | Bookmarks for you or your team | 211 | MariaDB, 162 MB * |
| Yuvomi | Family planner | 211 | none |
| Ghost | Publishing platform | 214 | none |
| ProjectSend | Send files to your clients | 214 | MySQL and Redis, 469 MB * |
| Kutt | Short links | 215 | none |
| pgAdmin | PostgreSQL admin | 228 | none |
| Claper | Live polls and questions for talks | 230 | PostgreSQL, 104 MB * |
| Umami | Simple, private website statistics | 244 | PostgreSQL, 104 MB * |
| FitTrackee | Track your workouts | 245 | none |
| ShopNex | Online shop | 247 | PostgreSQL, 104 MB * |
| OpenCloud | Files and sharing | 248 | none |
| Actual Budget | Personal finance | 249 | none |
| Grafana | Dashboards | 256 | none |
| Sessy | Track e-mails sent with Amazon SES | 264 | none |
| Directus | Content for your website | 267 | none |
| Blinko | Quick notes | 268 | PostgreSQL, 104 MB * |
| Unleash | Feature flags | 269 | PostgreSQL, 49 MB |
| PhotoPrism | Photo library | 271 | MariaDB, 162 MB * |
| Nextcloud | Files, calendar and contacts | 281 | PostgreSQL, 50 MB |
| OpenObserve | Logs, metrics and traces | 287 | none |
| AFFiNE | Docs, wikis and whiteboards | 288 | Redis, 35 MB * |
| Campfire | Group chat | 294 | none |
| Mealie | Recipe manager | 298 | none |
| Label Studio | Label data for AI | 299 | PostgreSQL, 104 MB * |
| ChiefOnboarding | Onboard new staff | 300 | PostgreSQL, 104 MB * |
| Folio | Team wiki | 302 | PostgreSQL and Redis, 70 MB |
| PiGallery2 | A fast photo gallery | 323 | none |
| Docmost | Team wiki and documents | 326 | PostgreSQL and Redis, 81 MB |
| Dossier | Job search tracker | 327 | PostgreSQL, 104 MB * |
| Etherpad | Collaborative documents | 351 | none |
| Zipline | Share files and screenshots | 360 | PostgreSQL, 104 MB * |
| Openinary | Images and videos for your website | 361 | none |
| Kener | Status page | 367 | PostgreSQL and Redis, 74 MB |
| ArchiveBox | Web page archive | 371 | none |
| BookOrbit | Your e-book and audiobook library | 374 | none |
| Kaneo | Projects and tasks | 399 | PostgreSQL, 50 MB |
| Checkmate | Uptime monitoring and status pages | 401 | MongoDB, 130 MB |
| Mattermost | Team chat | 416 | PostgreSQL, 62 MB |
| LibreTranslate | Translation API | 430 | none |
| Huginn | Agents that watch the web for you | 518 | PostgreSQL, 33 MB |
| AnythingLLM | Chat with your documents | 542 | none |
| Open WebUI | Chat interface for LLMs | 594 | none |
| Plausible | Website visitor stats | 609 | PostgreSQL, 104 MB * |
| ConvertX | File converter | 620 | none |
| WordPress | Websites and blogs | 632 | MySQL, already counted |
| Homarr | Start page | 667 | none |
| MindsDB | Ask your data questions with AI | 684 | none |
| Paperless-ngx | Paperwork, scanned and searchable | 696 | PostgreSQL and Redis, 139 MB * |
| NocoDB | Airtable alternative | 729 | none |
| Tandoor Recipes | Recipes and meal plans | 838 | PostgreSQL, 104 MB * |
| Keycloak | One sign-in for your apps | 882 | PostgreSQL, 59 MB |
| Dawarich | Your location history on a map | 889 | Redis, 22 MB |
| Chatwoot | Customer chat and support inbox | 913 | Redis, 6 MB |
| n8n | Workflow automation | 958 | none |
| Grimmory | Your e-book library | 988 | MariaDB, 162 MB * |
| Stirling PDF | PDF tools | 1,110 | none |
| Bonfire | Your own social network | 1,254 | none |
| Langflow | Build AI assistants and agents | 1,348 | PostgreSQL, 104 MB * |
| Agent Zero | AI assistant that does tasks for you | 1,822 | none |
| Activepieces | Automations | 2,143 | PostgreSQL and Redis, 139 MB * |
| Metabase | Business intelligence | 2,192 | none |
| Tolgee | Translations for your app or website | 2,194 | PostgreSQL, 75 MB |
| Baserow | No-code database | 2,393 | none |
| Immich | Photos and videos | 2,694 | Redis, 35 MB * |
