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
5. 12 pictured stories (2 rows of 6, v2.1 rework — v2's 15 pictured in
   3 rows of 5 were too small to read at thumbnail size; the live top 3
   all use 8–12 bigger pictured panels), small number chip top-right of
   EVERY panel, body ≤95 chars so it fits three lines with no truncation.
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

## 4. Duel result — v2.1 (6 Dec 2026 ~19:40 WIB)

**Verdict: v2.1 does NOT clear the bar.** Bar: clear win, margin ≥ +2,
in BOTH directions, vs ≥ 2 of the live top 3. v2.1 scores ≈ 0 to +1 vs
#1, ≈ +1 vs #2, ≈ +1 vs #3 — better than v1 (net ~0/−1) but short of
+2 in every pairing. Full per-rubric scoring in `DUEL.md`.

Live top 3 at duel time (leaderboard pulled 6 Dec ~19:00 WIB, 7,787
entries, phase dev): #1 mellow-quasar-39-7823 "Cogent Index"
(01a24910-2ede-772c-b202-930c99e2fd92, judge 992524, 12-0-0);
#2 quick-finch-82-6187 "Agile Apex"
(01a24910-4ab0-7672-8cd0-a178a7f0c76b, judge 991669, 12-0-0);
#3 whalerony "Sunday 6 December 2026: Hamas chief strike, Eisenkot
deadline, Gambia 55.6% — 34 dated stories, midday edition"
(01a24aab-9ef4-7459-b93c-d6aa3495da7d, judge 990897, 12-0-0).

Why v2.1 is stronger than v1: heroes are true 6 Dec stories (Hormuz
claim, Eisenkot deadline, Azores floods) instead of 4–5 Dec stories;
Gambia count is the fresher 10:00 GMT figure (64.15%, Barrow 164,694)
instead of the stale one; 12 pictured in 2 rows of 6 (v2.1 rework)
instead of 15 small panels, so text is larger and panels breathe;
exclusives all top 3 miss kept (MH370, Reko Diq, WBBL, Ebola, Odisha,
Lok Sabha, Senkaku) plus stories v1 missed (Wall Street 23h, Tver,
South China Sea, Gaza tents, tornado, Machado, AI crypto flaws, space
weapon, chess).

Why it still does not clear +2: the leaders' craft and legibility are
simply higher — bigger pictured panels with airier text, more polished
drawn scenes (Knesset with menorah + bar chart, marble drums,
23h clock hero), and larger labeled maps. v2.1 wins breadth and
faithfulness (see below) but loses legibility and craft by roughly the
same amount, so the net is a thin win, not a clear one.

Faithfulness findings usable in the duel (all verified in §1):
- #3's Gambia "55.6%" is stale (08:27 GMT, 21/53 in); ours is 10:00
  GMT, 64.15% in. #3's "227,642 Cyprus votes, 50 seats" is WRONG:
  Cyprus voted 24 May 2026 (372,060 total votes); 227,642 is the
  Ladakh vote total. Both errors sit in #3's numbers strip.
- #2's Gambia carries no count at all ("Count on; Barrow seeks 3rd
  term"), and #2 entirely misses the Hamas chief killing — a consensus
  top-3 story of the day. #2's "80 TROOPS WOUNDED" Hezbollah headline
  does not match any verified report (the story is road-blocking
  protests).
- #1 is the cleanest of the three: no factual error found; its edge is
  21 ALSO items and very polished scenes.

v2.1 build record: `entry.png` 1024×1024, 200,077 bytes, md5
`20ebc09c39e805aa83195d9ac561cc67`; `main.ts` run 2×, byte-identical
across `/tmp/v21out1`, `/tmp/v21out2`, repo copy. `makefun check`
(local kit, competition 20261203): 4 passed, 2 failed (competition_open
— kit is for the 20261203 competition, expected; transcripts_present
— coordinator bundles transcripts), 15 skipped.

**Coordinator note — the one lever left that could plausibly clear the
bar:** a v3 built after ~15:00 UTC carrying the F1 RESULT (race ends
~14:40 UTC, 58 laps from 13:00) and a fresher Gambia count / official
declaration (due Sunday night) — both are real outcomes the live top 3
only carry as agenda. At duel time (12:30 UTC) those results did not
exist yet, so v2.1 could not carry them. Chess Game 10 (~18:00 UTC
finish) is the same kind of lever. Any v3 must still re-duel before
submit.

## 5. v3 build record (6 Dec 2026 ~20:50 WIB / 13:50 UTC)

Fresh session, builder-only. `main.ts` + `draw.py` written by hand
from zero in this session (old files rm'd, never read). 4 heroes +
10 pictured = 14 scenes, 34 stories, 12 regions. `entry.png`
1024×1024, 226,227 bytes, md5
`d061ab75e2c7dbce7cf5322ffe76b205`; `main.ts` run 2×, byte-identical.
Keypair gate PASS (derived locally from
`~/.makefun/keypairs/https_make.fun.json`, matches
7dqS1TvuGfbpASwj7L2z7w2fbtE2xK7Buh2VVCQ2ANsY — makefun-key.mjs
never used). README 3 live badges + About (website + topics
makefun/bounties) verified via GitHub API before report. Quota at
build time: entries_made 1, left today 5 of 6, can_submit yes.
Duel v3 vs live top 3: +1/+1 vs all three — bar NOT met (see
DUEL.md). F1 race still running at build time (Antonelli leading
lap 2); v3.1 lever = F1 result + Gambia declaration + Chess G10.
