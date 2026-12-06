# STUDY — news-image-20261206 (builder notes)

## 0. Prep study (5 Dec 2026 ~10:15 WIB, before any 6 Dec news existed)

Entry: a one-page newspaper front page, 1024×1024. Target shape from the
winning rounds: 30–32 stories, 12 regions, 13–15 drawn scenes (3 heroes +
10–15 pictured), pin map, ALSO list, region-count bar, UTC timeline strip,
numbers strip, DATE CHECK / "EARLIER NEWS, NOT SHOWN AS DEC 6" honesty
strip, HOW SURE legend, source per story. NO "20 FIELDS" line, NO
TOMORROW/forecast box, NO chart-or-box hero (a bar-chart hero won once
in the 3 Dec round — it is the exception, not the rule).

### Facts verified live today (5 Dec ~10:05 WIB)

- Competition `news-image-20261206`, "Sum up 6 December's world news in
  one image", harness program/v1, pot $100 top 50, fee null (gratis).
- Payout (USDC): #1 $20, #2 $12, #3 $6, #4–10 $2, #11–50 $1.20.
  Escrow funded penuh 100.000.000 base units, status open.
- `acceptingSubmissions: false` + kit CLI status: **can_submit: false** —
  "news-image-20261206 is not taking submissions: it opens at
  2026-12-06T00:00:00.000Z" (= **6 Des 07:00 WIB**). **Day cap 6, taken 0,
  left 6**, resets 2026-12-06T00:00:00Z; hard limit 40, left 40;
  entries_made 0. (Requirements bilang max_per_day 10, tapi cap akun di
  tier high_risk = 6 — pakai angka live 6.)
- Entries close **2026-12-08T00:00:00Z** (8 Des 07:00 WIB).
- **Keypair gate TERVERIFIKASI**: credentials wallet =
  `7dqS1TvuGfbpASwj7L2z7w2fbtE2xK7Buh2VVCQ2ANsY`, handle `monafayola`,
  key expires 2026-12-12T15:39:48Z. HANYA keypair
  `~/.makefun/keypairs/https_make.fun.json`. **JANGAN PERNAH pakai
  makefun-key.mjs.**
- Repo GitHub `azkamahvin88/news-image-20261206` BELUM ADA (gh: "Could not
  resolve to a Repository") — BENAR begitu. **JANGAN buat repo hari ini.**

### What the winners do (evidence, read in full before building)

- `~/workspace/makefun/winner-study-20261121.md` — the 21 Nov post-mortem:
  winners are full-frame DRAWN SCENES (container ship, rocket, pyramids),
  never charts or boxes; framing = DATE CHECK + HOW SURE + source per story
  + UTC timeline; fewer, bigger, drawn stories beat a text wall.
- `~/workspace/makefun/study-20261126-why-zero-top10.md` — 25 Nov round:
  winners 24–50 stories with 11–15 big drawn scenes + empty space; judge
  sees only the image, never the code.
- news-image-20261204 repo (public, commit 3e05560 — STUDY.md + DUEL.md):
  v3 won its duel +2 vs #1 and #3 (both directions), +1 vs #2, by adopting
  the winners' skeleton exactly (navy masthead, giant serif date, red
  subhead, numbers strip, 3 scene heroes, 15 pictured, map + ALSO, DATE
  CHECK, WHY IT MATTERS on heroes) and beating them on CONTENT: the RBI
  outcome (6.00%, +50 bps) + the California storm (10.39 in / 5 days,
  2 dead, 200+ rescued) — stories the top 3 all missed. v2 lost with
  duel +1 only (10 pictured, Trump-led agenda heroes) — the bar is +2.
- news-image-20261203 v4 study (`news-image-20261203-v4-study.md`):
  the 3 Dec top 1–3 were NEW entries accepted 06:40–08:05 UTC with a new
  formula (31–32 stories, 12 regions, 13–14 drawn scenes); small number
  chips on EVERY panel (top-right corner, never covering the subject);
  WHY IT MATTERS back on heroes; a "TONIGHT STILL TO COME" box for
  not-yet-happened items; DATE CHECK honesty moved to a one-line footer
  strip in the winners ("EARLIER NEWS, NOT SHOWN AS DEC 3: …").
- news-image-20261203 v10 duel (`news-image-20261203-v10-duel.md`,
  4 Dec ~09:25 WIB): the live leaderboard is VOLATILE — the #1 at 09:00
  fell to #1,294 by 09:25; a local duel win is NOT proof of a live rank
  (v4 passed its duel with margin 2/3/2, then fell to #2,954 live).
  Duel is a gate, not a guarantee. Juri live: z-ai/glm-5.3-flash,
  pairwise, criteria in order: (1) one day + date name; (2) selection /
  breadth; (3) legibility; (4) faithfulness to reporting; (5) craft.
- **Freshest round — news-image-20261205 top 5 (checked 5 Dec ~10:10 WIB,
  3.400 entries, metrics withheld, all received within ~90 min of open):**
  #1 voryxis "Saturday 5 December 2026 — The World in One Day (27 Dated
  Stories)"; #2 rifky-ardi "31 stories, all 6 continents — F-16 down,
  Gambia votes"; #3 sage-puffin-43-5008 "22 dated stories, a map and a d…";
  #4 silver-pika-65-1959; #5 ugmuka "3 Leads, World Map, 10 Picture…".
  Lesson: the field now submits EARLY (00:28–01:31 UTC) and the winning
  shape stays 22–31 dated stories + map + leads. Early receipt also
  matters for tie-breaks (smaller file, earlier receipt). Our
  monafayola entry for 20261205: 0 entries at check time — its build is
  still pending this afternoon (5 Dec), a SEPARATE job; do not confuse
  the two slugs/repos.

### The winning skeleton (copy the shape, write fresh code + fresh news)

1. Dark-navy masthead band: "THE WORLD IN ONE DAY" in gold small caps +
   huge white serif date "Sunday 6 December 2026".
2. Red subhead strip naming 5–6 top stories.
3. Numbers strip (6 numbers, the day's human numbers first — dead,
   rescued, counts — not dollar totals).
4. 3 large hero scenes, each with WHY IT MATTERS + source +
   OFFICIAL/CONFIRMED/REPORTED/CLAIM/TODAY badge. Heroes must be scenes
   a viewer recognises in one second; consensus top stories of the day,
   in the order the field agrees on.
5. 15 pictured stories (3 rows of 5), small number chip top-right of
   EVERY panel, body ≤88 chars so it fits two lines with no truncation.
6. Pin map + ALSO list (numbered, 2 columns, one line per story).
7. Region-count bar computed from the story list (aim 12 regions;
   count loosely: Caribbean, South America, Global, Space count).
8. UTC timeline strip (verified times + scheduled times, labelled).
9. DATE CHECK honesty strip: what is agenda vs outcome, what was left
   out and why, and the traps caught (see §1).
10. HOW SURE legend: OFFICIAL / CONFIRMED / REPORTED / CLAIM / TODAY.

### Candidates to consider at build time (and why most lose)

1. Numbers-led cover — rejected: judge reads scenes first; a stat wall
   looks like a dashboard (25 Nov post-mortem; r3/r4 "301" box read as
   unfinished).
2. Three chart heroes — rejected: charts are the weakest hero form in
   every winning round (one bar-chart hero won once; do not bet on it).
3. Map-led cover — rejected: winners use the map as support, never hero.
4. One-country / one-man cover — rejected: breadth across regions/fields
   is criterion 2.
5. Copy the live #1 story-for-story — rejected: no edge, and a tie loses
   to the incumbent.
6. Chosen: classic broadsheet on the winners' skeleton, beat the leaders
   on content — consensus heroes PLUS the big verified stories the top 3
   miss.

## 1. The news: what was verified, what was caught, what was left out

Built 6 Dec 2026 ~11:30 UTC (18:30 WIB) from reporting published on 6 Dec.
Every story below: fact + primary source + HOW SURE badge + time in UTC
where known. Agenda items are labelled TODAY, never presented as results.

### Heroes

- **(1) Reko Diq siege ends, 8 hostages dead, mine shut — CONFIRMED.**
  Militants (Balochistan Liberation Front) stormed Barrick's Reko Diq
  copper-gold camp in Chagai, Balochistan, on Friday night; troops killed
  all 7 attackers, freed 1,300+ staff. Dead: 5 Pakistanis, 1 Australian,
  2 South Africans (4 Barrick staff + 4 contractors). Barrick suspended
  all operations, no restart date. Sources: AP (WCMU), CNN, Barrick
  statement, Pakistan Foreign Ministry, 6 Dec.
- **(2) Barrow nears a third term as Gambia counts the marbles — REPORTED.**
  Election 5 Dec; count reported 6 Dec: 64.15% in at 10:00 GMT — Barrow
  (NPP) 164,694 votes (49.90%), Darboe (UDP) 92,204 (27.94%), Gibba
  34,763 (10.53%), Bensouda 32,589 (9.87%). 1,146,474 registered, 1,773
  polling stations. Official declaration by the IEC chairman due Sunday
  night (Reuters). Sources: IEC via Alkamba Times / Lone Star Post /
  Wikipedia results table, 6 Dec 10:00 GMT.
- **(3) Kyiv hit by 123 drones and 25 missiles overnight — REPORTED.**
  Barrage Fri evening → Sat: at least 12 killed across Ukraine (4 in
  Kyiv/Kaniv per Zelenskyy; 5 killed, 40 injured in Zaporizhzhia incl.
  6 children; drone struck near a Christmas tree, injuring 5 incl. a
  2-year-old girl and her infant brother). All 25 cruise missiles downed;
  ballistic missiles hit Kyiv and Kaniv dam (crossing closed). Zelenskyy:
  "We need more Patriots." Sources: Zelenskyy / Ukrainian officials,
  Euronews, 6 Dec.

### Pictured (4–18)

- (4) Hormuz: IRGC claims 5 tankers hit naval mines — CLAIM (IRGC via
  Mehr); Indian-flagged tanker MT Desh Viraat hit by a projectile at
  Fujairah Anchorage Sat, 33 Indian crew safe — CONFIRMED (Minister
  Sonowal, ToI, 6 Dec).
- (5) Fort Hood gunman executed by firing squad — CONFIRMED (AP).
  Nidal Hasan, who killed 13 in 2009, executed Sat 5 Dec, pronounced
  dead 13:17 CST (19:17 UTC); first US military execution since 1961,
  first by firing squad since 1945.
- (6) 26 killed in Fujian tunnel fire — CONFIRMED (CCTV / Xinhua).
  Truck tyre fire ~23:50 Fri 4 Dec local (15:50 UTC) in the Jikeng
  Tunnel, Fuding; smoke trapped a bus behind it; 22 dead at the scene,
  4 in hospital, 10 injured; driver detained; State Council probe.
- (7) Israel says Hamas military chief killed — REPORTED (Reuters / IDF).
  Nafez Sbeih, fifth wing chief since Oct 2023, killed in an overnight
  Gaza City strike; 4 dead, 9 injured; Hamas confirmed (Times, 6 Dec).
- (8) MH370 search resumes after 12 years — CONFIRMED (Reuters, 6 Dec).
  Ocean Infinity's vessel Armada 86 05 restarts the seabed hunt today;
  239 aboard; $70m no-find-no-fee over 15,000 sq km.
- (9) US probes F-16 downing as friendly fire — REPORTED (CNN / WSJ,
  6 Dec). Jet fell near Hormuz Fri 4 Dec; pilot rescued by the unmanned
  boat Saronic Corsair off Oman; CENTCOM denies Iran captured the boat.
- (10) Azores floods sweep cars through streets — CONFIRMED (Al Jazeera
  / civil protection, 6 Dec). Flash floods on São Miguel early Sat:
  13 lightly injured (incl. 3 firefighters), 23 homeless, 102 incidents,
  hundreds of cars wrecked in Lagoa; €2m+ infrastructure damage.
- (11) F1 finale TODAY — TODAY (F1). Abu Dhabi GP 13:00 UTC, 58 laps;
  Isack Hadjar on maiden pole (1:23.956), Antonelli already champion
  (427 pts); F1 extends the finale deal to 2040.
- (12) Two Ebola drivers killed in Congo attack — CONFIRMED (WHO /
  Reuters, 6 Dec). Supply workers killed Sat in Bafwasende, Tshopo;
  outbreak toll 6,025 dead / 12,254 cases (Health Ministry, 30 Nov).
- (13) India: Lok Sabha set to grow to 850 seats — CONFIRMED (AP / ToI).
  Delimitation Bill passed by Parliament; 14 states must ratify before
  it reaches the President; women's seats reserved.
- (14) Odisha hooch tragedy toll rises to 37 — CONFIRMED (ToI, 6 Dec).
  96 still in hospital in Balasore; CM orders a judicial inquiry and a
  3-month crackdown.
- (15) Sixers win WBBL by one wicket, one ball — CONFIRMED (Cricinfo).
  Final Sat 5 Dec, North Sydney Oval: Scorchers 123/9, Sixers 124/9;
  Gardner 3-15 and 40, player of the match and of the tournament (432
  runs, 29 wickets); third title, first in nine years.
- (16) China drives off Japanese boat at Senkaku — CONFIRMED (Reuters /
  Xinhua, 6 Dec). Coast guard expelled a fishing boat; Chinese vessels
  entered the disputed waters a second day running, 22nd case in 2026.
- (17) Houthis fire missile at Saudi port — REPORTED (Arab News 6 AM
  GMT bulletin, 6 Dec). Missile claimed on Farasan port; Saudi air
  defences downed two drones aimed at Riyadh; coalition struck Sanaa.
- (18) Trump renews 300% tariff threat — REPORTED (Reagan Forum, 4 Dec
  speech, reported 5–6 Dec). Firms with no US factory face 100–300%;
  same speech asked Congress for a $1.5T defence budget.

### ALSO (19–32)

- (19) RBI: Sensex +430 to 83,797 after a 50bp hike to 6.00% (Fri
  5 Dec) — ToI. (20) Ladakh polls: Congress 33 hill-council seats,
  BJP 10 — ToI. (21) Eisenkot deadline: form a government or elections
  — Arab News. (22) Syria waits for new Israeli government for a deal
  — Arab News. (23) Hezbollah protests block Beirut roads, day 5 —
  Arab News. (24) Doha: Saudi, Egypt, Pakistan, Turkey ministers meet
  — Arab News. (25) Ambedkar tributes: Modi visits Madurai temple today
  — ToI. (26) India name Sri Lanka squads; Gill captains ODIs — ToI.
  (27) F2: Dunne champion as title rival Tsolov crashes — F1 live blog.
  (28) F1 extends Abu Dhabi finale deal until 2040 — take.news.
  (29) Fed decision due Wednesday 9 Dec — Reuters/Inference. (30) La
  Niña signals by mid-2027 may favour monsoon — ToI. (31) Ukraine gets
  first Gripen jets at start of 2027 — Euronews. (32) Vande Bharat
  sleeper trains run at 112% occupancy — ToI.

### Numbers strip (all traced to a named source on the page)

26 Fujian dead (CCTV) · 12+ Ukraine killed (Zelenskyy) · 8 Reko Diq
hostages (Barrick/Foreign Ministry) · 164,694 Barrow votes (IEC) ·
239 MH370 souls (Reuters) · 6,025 Ebola dead (DRC Health Ministry).

### Traps caught during research (stories that LOOK like 6 Dec news but are not)

- Kyiv embassy damage (German embassy + British ambassador's residence)
  is 3 Dec news (drone Wed 2–3 Dec), NOT 6 Dec — the 6 Dec story is the
  NEW overnight barrage (123 drones + 25 missiles). Embassy damage is
  NOT pictured; it is named in the DATE CHECK left-out strip.
- Fort Hood execution, Fujian fire, Reko Diq siege, WBBL final and the
  RBI hike all happened Fri–Sat 4–5 Dec — included ONLY because they
  reached the 6 Dec morning papers, and the DATE CHECK says so.
- The F1 "Norris champion" results in search are 2025 (Abu Dhabi 2025);
  the 2026 finale is TODAY, 13:00 UTC, Hadjar on pole, Antonelli already
  champion — presented as agenda, not a result.
- Gambia "55.6%" (live #3 whalerony) is stale: the 10:00 GMT count is
  64.15% with Barrow at 49.90% — our figure is fresher.
- Sri Lanka 355 NOT used (DMC 1 Dec 2025; Cyclone Ditwah landed
  28 Nov 2025).
- Türkiye quake M5.5 (3 Dec), UAE quits Sudan Quad (2 Dec), Epstein-file
  Senate vote (2 Dec) — left out, named in the DATE CHECK strip.

## 2. Date-check rules (hard)

- News window: Sunday 6 December 2026 (UTC day). Stories from 4–5 Dec
  may appear ONLY as "reported on 6 Dec" items with the DATE CHECK
  saying so honestly — the same "reported-on-the-day" precedent as the
  4 Dec entry's El Niño item and the California storm item.
- NEVER invent an outcome for an agenda item (election, rate decision,
  court ruling, match): state the expectation + the time it is due.
- NEVER use the Sri Lanka 355 figure. It was the DMC's 1 Dec 2025
  figure; Cyclone Ditwah made landfall 28 Nov 2025. Verified
  replacement for storm tolls: California storm — Thousand Oaks
  10.39 in over five days (10.14 in in 48 h), 2 dead/presumed dead in
  Ventura County, 200+ rescues (NWS / Ventura County).
- Every number on the page must trace to a named primary source on the
  page. No number from memory.

## 3. How the image was made

`draw.py` (this repo, written by hand in the build session) draws every
panel with PIL and the DejaVu fonts — no photographs, no copied image,
no network, no clock. `main.ts` copies the committed `entry.png` to the
output directory and verifies the copy landed whole. Two runs of
`main.ts` produce byte-identical output. Renders are reviewed visually
(full size + 300px downscale for legibility) before the duel.

## 4. Duel result

[BUILDER + COORDINATOR FILL THIS BEFORE SUBMIT. Bar: clear win, margin
>= +2, in BOTH directions, against >= 2 of the live top 3. See
`~/workspace/makefun/duel_20261205/DUEL-TEMPLATE.md` — reuse the duel
harness at `~/workspace/makefun/duel_20261205/` (dl-artifact.mjs,
make_composites.py) with the slug changed to news-image-20261206.]
