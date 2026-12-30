# Monthly refresh runbook

> Before starting, read `NORTH_STAR.md` (repo root). At the end of each refresh, update its table: move anything newly built out of "What's still missing" and keep the track-record answer current.

Target cadence: one full refresh mid-month (memo edition), plus a short close-out when quarterly filings land.

## Daily (or before any meeting): news, moves, the book
1. `python3 scripts/scan_8k.py` (~4 min): every 8-K since 10 days ago for covered companies, with the press-release headline; the Brief lists those that look like news. Read each one and patch outcomes (pipeline/patches/) before trusting that thesis. The first scan (Nov 25) found the Sanofi–Insmed deal, Arcus's PRISM-1 failure and Kymera's $1.5B offering.
2. `python3 scripts/fetch_prices.py && python3 scripts/moves_since.py && python3 scripts/trade_info.py` → prices, moves vs XBI, liquidity (ADV, days to build $10M), volatility and the market-move proxy.
3. `python3 scripts/mark_book.py` → data/book-marks.json (paper book P&L vs XBI). Then `python3 scripts/build.py` (now also runs the thesis audit; any AUDIT WARNING must be fixed).
At each monthly refresh, after build: `python3 tests/freeze_book.py` re-freezes the paper book from the page's calls (dated copy in ledger/book-YYYY-MM-DD.json); then mark_book.py.

### The scheduled daily run's job (Dec 18 2026)
`python3 scripts/daily.py` does the mechanics (prices, 8-K scan, triage, balance refresh, stale scan, consistency, build). Then:
1. **Input drafts, ALL names** (not just held / book / long / short): `data/input-drafts.json` has one draft per stale flag (tier-1 news newer than the name's `inputs_reviewed`), written by `scripts/input_drafts.py`: the event, its filing, the fields to check and a conservative suggested value per field (null = needs judgement). Drafts are never applied automatically. For each draft: open the filing (`src`), verify what it says, decide the values (odds anchored on the framework and adjusted only for the new evidence; peak, stage, dates, cash/shares; the catalyst row closed with its result and `outcome` good/bad when it is a clear result), and apply the verified ones in ONE dated patch `pipeline/patches/<date>_daily.py` that also sets `inputs_reviewed` to the filing date or later. Reject drafts the filing does not support (note why in the digest). Re-run `scripts/stale_scan.py` and the build so the flags clear.
2. **Odds frozen before catalysts:** the build is followed by `scripts/snapshot_expect.py --precat`, which freezes once our odds, the framework odds and the price-implied odds for every binary catalyst (readout, PDUFA / approval decision, AdCom, CHMP) in the next 45 days into `data/expect/precat.json`. Do not edit that file; it is what `scripts/postmortem.py` and `scripts/calibrate.py` grade (Brier ours vs market vs framework, `data/calibration.json` → `by_source`). When a catalyst resolves, record the result on its `cat_sched` row (`st` done, `dd`, `out`, and `outcome` good/bad when clear) so it is graded by what happened, not by the price move.

### What moved since our review
- `python3 scripts/moves_since.py && python3 scripts/build.py` → data/moves.json; the Brief shows every name that beat or lagged XBI by 15%+ (or had a 15% day beyond XBI) since the snapshot. Research each one (news, 8-K) and patch outcomes before trusting its thesis. Built Nov 25 after KYMR's Nov 23 readout went unnoticed for two days.

## 0. Freeze first
`python3 scripts/snapshot_calls.py ledger/<date>_before-refresh.json` — writes every name's page-computed call, upside, top/short-pick flags and a sha256. Never edit a ledger after writing it; the track record depends on it.

## 1. Market data (automatic, ~1 minute)
- `fetch_prices.py`: daily closes and volumes for every ticker in data, parked, portfolio, price history and IPO lists. Source: Yahoo chart endpoint (reachable from the Claude workspace shell; StockAnalysis, SEC and Nasdaq are not). **Incremental since Dec 18 2026:** history lives in `data/px/<TICKER>.csv` (committed) and `cache/prices/*.json` is rebuilt from it on every run, so a fresh checkout has full history with no network. Each run sends one XBI probe, then asks only for the gap (usually `range=5d`) on tickers not yet fetched after the latest close; nothing new means one request in total. A split or a changed older close triggers a full 5y refetch of that ticker only. Writes `data/prices-status.json` (`derived_ok` = XBI present and >=95% of live tickers current); daily.py / weekly.py run refresh_apply, set_asof, rebuild_priceq, moves_since and the book mark only when it is true. `--restore` rebuilds the cache offline; `--full` refetches 5y (slow; avoid).
- **Nightly closes from Massive (Dec 19 2026).** `.github/workflows/prices.yml` runs on GitHub at 01:45 UTC Tue-Sat (8:45 PM ET Mon-Fri): `scripts/fetch_massive.py` makes 2 requests (all US stocks' grouped daily bars + that day's splits; free Basic plan, key in the repo secret `MASSIVE_API_KEY`, never echoed) and appends to `data/px` for tickers that already have history; a split rescales earlier bars and is recorded in `_splits.json` (Yahoo format). Then `fetch_prices.py` seeds tickers with no history from Yahoo (5y), politely. Commits `data/px`, `data/massive-status.json`. The morning Claude runs then find the store current and send no Yahoo request (the XBI probe is skipped when XBI already has the latest completed session); daily.py runs the price-derived steps when the store is past `asof-baked` and >=95% current. Tickers still without history after the Yahoo step are backfilled automatically with 2 years from Massive (`fetch_massive.py --seed-missing`, 1 request per ticker, at most 350 a night; 3-year returns stay blank for those names). No manual runs needed. A failed Massive step fails the run, so GitHub emails the owner.
- **Yahoo etiquette (`scripts/yahoo.py`, Dec 18 2026).** Every Yahoo call (fetch_prices, fetch_fundamentals, fetch_shares_hist) goes through it: one request at a time, >=1 s apart, honest user agent (never a browser's), one retry for a network error, none for a refusal. The first 429/403 stops all Yahoo calls for the run and is written to `data/yahoo-status.json` (committed); for 12 hours after that every Yahoo call is skipped (`YAHOO_FORCE=1` overrides; use only by hand, once). Never loop retries into a 429 and never spoof a browser: on Dec 18 2026 two full 5y sweeps plus moves_since's own 8-thread sweep in one night got us blocked for 6+ hours. moves_since.py now reads the cache (no network).
- `fetch_fundamentals.py`: quarterly cash + short-term investments, long-term investments, total debt, shares, net income, operating cash flow, revenue, stock issuance.
- `refresh_apply.py`:
  - market cap = price × curated fully diluted shares (warrants/pre-funded included); splits after the share date rescale shares
  - exact 1M/3M/12M/24M/36M returns, 63-day mean dollar volume (ADV)
  - balance sheet only if Yahoo has a **newer** quarter than the curated one; curated FD overlay is kept and scaled by the change in ordinary shares
  - prints every >25% mover and every name leaving the $50M–$30B band. Those prints are the to-do list for step 2.

## 2. Event check (judgement, ~20–40 searches)
For each printed mover and each flag carried from the last run: search the company's news for the period, read the release, and decide.
- Write edits in `pipeline/patches/<date>_events.py` (pitch, events note, share/cash changes for offerings, `veto` when a thesis is broken or the share count is unknown). Run it.
- Log findings and sources in `pipeline/logs/events_<date>.md`.
- Offerings: add shares and net proceeds pro forma (note whether the greenshoe is included).

## 3. Deep diligence (monthly edition only)
Re-verify the shortlist (top picks, shorts, highest-conviction longs) against filings, ClinicalTrials.gov and FDA; red-team each one. This is the expensive step (≈40–60k tokens per name). Edit rows via a dated patch file.

## 4. Status, build, freeze, score
`normalize_catalysts.py data/data.json` (after the event check: merges the key catalyst, the next-catalyst line and the schedule into one ordered list, splits compound entries, labels each at the precision given, e.g. 4Q26 not Dec 31, flags past-due dates to verify), `log_catalysts.py <date>` (freezes the catalyst schedule point-in-time into ledger/ so the track record can test what was knowable), `concise_text.py data/data.json` (short efficacy and indication for the Companies table; full text stays on the card), `update_status.py` (edit the `ASOF`/`RUN` dates at the top), `build.py`, `snapshot_calls.py ledger/<date>_refresh.json`, `track_record.py`, `radar_gaps.py`, `call_history.py`, `changes.py` (diff of the two latest ledgers for the Brief), `build.py`.

Also record each catalyst's date as it stands at the refresh (the ledger keeps `cat_date`), so the track record can later tell whether a big move was on the calendar beforehand.

## 5. Check
Open `index.html` headless (`snapshot_calls.py` prints page errors) and click through Brief, Track record, Raise radar, White space, Full table, TA summary and Monthly memo. Spot-check five prices against a quote page.

## Known gaps
- 13F holders: now from SEC EDGAR (see Capital below). Investors with < 5% who don't file 13F (most retail, non-US funds) remain unidentified.
- 13D/G parsing: pre-Dec-2024 text filings (SC 13D/G) are read with regexes and can miss the percent; new XML filings (SCHEDULE 13D/G) are exact.
- Oct 2026 frozen ledger (`ledger/2026-10.json`) was not recovered; the Oct memo's printed names stand in for it.
- Insight suggestions and lens scores cover ~65 names.

## January 2027 refresh checklist (from the Dec 14 2026 monthly run)
- Each refresh: search for readouts and FDA actions between the last snapshot and today before anything else; resolve the "past due, verify" catalysts (57 on Dec 14: run normalize_catalysts.py and grep st=late).
- Fix source text where efficacy describes a non-lead program or has no numbers (concise_text.py prints the count; overrides in data/eff-curated.json).
- 50 hand views disagree with the live call (build audit `call_mismatch`, e.g. ADCT, ATRA, IPHA, SLS, SLBT, GERN, XNCR, ACRV, STRO): rewrite th_view or fix the inputs.
- Movers with no filing behind them on Dec 14 (search when the allowance allows): COGT (-32%, 29% day Dec 8; Filed, PoS 0.95), PLYX +67%, OKYO +46%, BRVE +44%, DRUG +42%, AVXL -43%, VYGR -42% (8-K Dec 10: officer change), ARMP -40%, IRD, CRDF, CGTX, GOSS, VRXA, STRO, VKTX, and CUE / VXRT / TRXB / LYCA (no news found).
- Catalyst views not re-verified on Dec 14 (search allowance used up): ORKA, PRAX, RLAY, DNTH, EXEL, DYN, BLTE, PVLA, NAMS, TGTX, BEAM, AXSM, INSM, UTHR, HCM, IRON, KOD, IONS, ASND, BBIO, COGT. Delete any whose event has happened.
- Remaining inp_review flags (71 on Dec 14, all ranked below the top 30 of each side): re-judge best-ranked first.
- IAM: the Oct IPO proceeds may be missing from cash ($207.9M on a Jun 30 balance); check the Sep 30 10-Q and patch cash/shares.
- William Blair Quarterly Rx 3Q26 recap and the Sep 30 2026 SEC 13F data set: not added on Dec 14 (no search, and cache/13f_bulk was empty in the fresh clone); add both.

## Valuation v2 (Nov 23 2026)
- Model rules live in `valParts()` in pipeline/template.html (cost to approval, existing business, evidence-matched PoS, differentiation haircut, timing for strong data). The Record page lists them as principles.
- Input fixes go in a dated patch (`pipeline/patches/2026-11-23_valuation_review.py` sets peak_sales, pos, probadj_sales, val_note; `book_add` marks companies whose product revenue is separate from the lead).
- Each refresh: list names where the upside disagrees with the drug (strong science with downside, weak science with >50% upside, failed primary with upside) and fix the inputs, not the call.
- Ledger globs read `ledger/2*.json` only; catalyst snapshots (`catalysts_*.json`) are not call ledgers.

## Theses, variant views and CEO notes (Nov 24 2026)
- Every thesis shows a computed *Variant view* (template `variantView()`): the odds or sales today's price implies vs ours, and why. When rewriting a written thesis, state the variant in words too: what the market believes, what we believe and the evidence, what proves us wrong and when.
- *What I'd tell the CEO* notes are rule-based (`ceoNotes()` in pipeline/synth.html, the 4 Ms: Money, Message, Moves, Milestones). Review the priority names' notes each refresh and refresh stale researched suggestions in data/sug-data.json.
- *What worked* (Record, 2025–26) reads quarterly prices plus `approved_on` (pipeline/patches/2026-11-24_approval_dates.py; add new first approvals there). Point-in-time market cap needs quarterly share counts (`scripts/fetch_fundamentals.py` → cache/fund) and point-in-time phase needs trial history; both still to wire in.

## Theses in three lines (Nov 25 2026; format approved by the PM)
- Each thesis renders as **View** (call + one fact with a number) / **What the market misses** (implied vs our odds or sales, plus the evidence) / **Catalyst & what would change our mind** (dated event + the specific result that flips us). Code: `thesis3()` / `thesis3Html()` in pipeline/template.html.
- Hand-written lines live in `data/theses.json` (th_view, th_miss, th_cat, ceo_notes), merged by ticker at page load so the data refresh never overwrites them. Use tokens, never typed numbers, for anything the market moves: {cap} {cash} {px} {imp} (market-implied odds) {ours} (our PoS) {mktsales} {oursales}. A hand-written th_view also replaces call_reason on the page.
- Without hand-written lines: View = pitch with "$X cap"/"$X cash" (and "N% of the cap") recomputed from today's data; Misses = variantView(); Catalyst = next dated event + a rule-based disconfirming result.
- CEO notes: 0-3, company-specific. Hand-written ceo_notes replace the rule-based ones. Rules no longer append the generic "Investors are asking…" line, compare only programs in the same indication (and only unapproved ones), and no longer suggest unrelated "under-served fields".
- Audit after every batch: `python3 /tmp/t/thaudit.py [TICKERS]` (copy in tests/thaudit.py) counts stale caps, missing misses/catalysts/risks, generic CEO lines and odd phrasing, and prints named companies in full. Batch 1 (40 priority names) done Nov 25; ~360 to go, next batch = remaining STRONG BUY / STRONG SHORT / SHORT, then LONG.
- Call reasons that contradicted their calls (COLL, MLYS, HRMY, CELC, NTLA, ZVRA, XNCR, ARVN, SLS, MLTX, RZLT) were rewritten through th_view; keep call and reason in step when either changes.

## Decision tools added Nov 25 2026
- **What worked, tested:** each group's average quarterly gap, its t-stat, and a pooled regression on all dimensions (synth2 `sig()`, `regress()`). A lesson is 'real' only if |t| ≥ 2.4, ≥ 2%/quarter and it survives the regression. Only the avoid side passes today (Preclinical/Ph1, cell therapy, late entrants). Keep data/backdrop.json calls honest about this.
- **Call scorecard** (scripts/track_record.py → track-data.json `scorecard`): Sep 12 calls by stage, size, modality, novelty, science and model upside vs the universe. Clearest lesson: our sub-$300M longs lost, $1–5B longs won.
- **Expected return to the next catalyst** (Companies › Trading › To catalyst; Brief Q2 ranking): our odds × success/failure moves for the next lead-program readout or FDA decision. **Move: ours vs mkt** compares the size of move we expect with the market's (options straddle when cdn.cboe.com is reachable; otherwise the average of the stock's 5 biggest days vs XBI, which understates binary events). What's next has a filter for events whose move we think the market under-prices.
- **Trading constraints:** ADV, days to build $10M at 20% of volume, 60-day vol (scripts/trade_info.py). Short interest and borrow need cdn.finra.org or a broker feed: blocked; shown as n/a.
- **Paper book** (Record › Paper book): $250M sleeve, 20 longs / ~12 shorts + XBI hedge to +20% net, sized by conviction, volatility and liquidity caps; book catalyst calendar with P&L per event.
- **Raise radar** keys timing off catalyst status: done/late catalysts no longer set the window; a recent CRL or miss gives "after the setback"; recent positive data gives "now"; price moves since the snapshot can open the window.
- cdn.finra.org is allowed (Nov 25): trade_info.py pulls 20 days of Reg SHO short-sale volume (Short vol column; not short interest, whose FINRA files return Access Denied). Options: cdn.cboe.com redirects to **cdn-api.cboe.com**, which must also be allowed before straddle-implied moves replace the historical proxy.

## Nov 25 2026 (evening) additions
- Catalyst hygiene (template, at page load): entries that describe a state (ramp, trajectory, runway, share gains, estimated lock-up, 'delivered'), fragments, and already-reported quarterly results become st:'note' (window.CAT_NOTES lists them, 63 on Nov 25); entries whose text says 'mid-2027' etc. move to that date. Raise windows are no longer listed as dated events. Fix the source text when you see a note that is really an event.
- What's next: 'The catalysts that matter most' panel (Major + clearly skewed, up to 8 positive / 4 negative, ranked by skew strength and swing) and a 'Major and skewed' filter.
- Companies: 'Strongest long in each area' panel + Top 12 overall + '★ Best long per area' filter (bestLongs() in synth.html; score and flags documented there). Trading group shows only ADV collapsed; Short vol column. 'What the market misses' is green/red by direction (thesis3().ms).
- Areas: every stock drawn faintly behind the clusters on both charts.
- Capital › Liquidity: 'Where takeover cash goes' table (break-even recycling, net demand at the ownership-weighted recycling rate). Investors page: filing-rules and copy-the-book explainer.
- Record: Paper book is the last lens; What worked next-quarter column min 440px.

## Net cash and model inputs (Nov 25 2026)
- Equity value now uses net cash (cash − debt; template `netCash()`), in Ours, rNPV/MC, implied odds and the variant text. 20 calls changed (e.g. COLL S.BUY→LONG, CELC S.BUY→LONG, ADCT/STRO/BHC worth ~nothing to equity). Set `debt_excl: true` when the debt belongs to a business the row does not value (BHC).
- COLL peak $3.2B→$1.05B and ACOG $0.96B→$0.15B (pipeline/patches/2026-11-25_valuation_coll.py).
- Batch 2 of the theses (102 remaining STRONG BUY / STRONG SHORT / SHORT names) is in data/theses.json; remaining ~260 LONG / WATCH / HOLD / AVOID names use the computed lines, whose catalyst line now names the real test (the next readout or FDA date within 18 months) and what flips us.

## 13D/13G holders (Nov 25 2026)
- `python3 scripts/fetch_13dg.py` (~25 min; cached 20 days in cache/13dg): for each company, its Schedule 13D/13G filings from the last 30 months via data.sec.gov submissions; one reporting entity per filing (the fund, not its co-filing principals); latest per holder; drops holders whose latest filing is < 5%. → data/13dg.json.
- `python3 scripts/build_13f.py` merges them into own_all: holders matching a 13F filer name are listed only; others count as vc (venture/family office/other entity), insider (individual) or strat (pharma). Stakes older than 18 months are listed but not counted.

## Conviction scores, program values and specialist views (Nov 25 2026, night)
- Companies › Conv. column and the "Strong buys" / "Strong shorts" chips (synth.html `conviction()`, also `window.CONVICTION`). Long score = efficacy and differentiation vs 3/5 (±0.8 a point) + our value (log, ±2) + EV vs the median EV of same-stage peers in the cluster (skipped for approved companies) + peak size + next-event expected return + balance sheet + 0.5 for a 40%+ three-month fall with efficacy ≥ 4/5. No penalty for a drawdown; liquidity and size are not scored. Short score mirrors it, plus runway < 4 quarters, a 75%+ three-month run-up and late entry. Strong buys = top 20 long scores ≥ 6 with efficacy + differentiation ≥ 7 or an approved product; strong shorts = top 20 short scores ≥ 4.5. Hover a score for its parts. The old best-long-per-area panel and the What's next top-catalysts panel are gone (use the "Major and skewed" filter).
- Other programs: `r.programs = [{name, peak, pos, y}]` adds value in valParts beyond the lead (patch 2026-11-25_value_pairs.py: CRVS AD, ZBIO SLE, DNLI Sanfilippo A, IMCR brenetafusp, KYTX gMG/LN). When a pair looks wrong (weaker data, higher value), check first whether the stronger company's second program is unvalued and whether the weaker one's peak came from prevalence rather than its data.
- Inputs revisited: patch 2026-11-25_conviction_inputs.py (UPB efficacy 4; APMD insomnia risk note).
- Specialist coverage: `python3 scripts/spec_coverage.py` scans every filer in cache/13f_bulk/q2 for concentrated biotech holders not on our list (data/spec_coverage.json; shown under Capital › Investors). Rerun after each new bulk 13F download; add real specialists to data/specialists-extra.json and rerun fetch_13f/build_13f.
- Specialist flows by quarter and P&L concentration (Capital › Investors) come from data/13f.json: flows = end book − start book × (1 + book return), per fund; concentration uses the new per-position `pnl4` (dollar P&L over the last four quarters) written by build_13f.py.
- What's next month tables share one colgroup (table-layout fixed) so columns line up across months. What worked: the next-quarter column has 40% of the table width.
- Options-implied moves: cdn-api.cboe.com returns 403 to automated requests; do not work around it. The move column keeps the big-day proxy (h).

## Monthly input checks (added Nov 27 2026; part of every monthly refresh)
1. After quarterly reports: `python3 scripts/runway_check.py`; patch runway where filed operating cash flow differs materially (dated patch in pipeline/patches/).
2. `python3 scripts/stale_scan.py`: update the inputs (efficacy, PoS, peak, catalyst, thesis) of every flagged name; flagged names are held out of the book until then.
3. Review Record › Book › "Today's ranking and audit" conflicts and fix those caused by wrong inputs.
4. Add the month's large acquisitions and licensing upfronts to data/deals.json.
5. When a newer SEC Form 13F data set is in cache/13f_bulk/q2: `build_13f.py`, `spec_coverage.py` (add real specialists to data/specialists-extra.json, then fetch_13f + build_13f), `build_holders.py` (top holders per company, replacing the Yahoo snapshot) and `price_check.py`.

## What refreshes when (Nov 27 2026)
- Weekly (scheduled, Monday 7:23 ET, scripts/weekly.py): prices and returns, quarter prices, liquidity and short volume, 13D/G, 8-K scan, moves, overhang, stale scan, paper book mark + rebalance, thesis watch, expectation snapshot, post-mortems, backtest, why-lines, stored-call sync, price check (when the 13F data set is present).
- Monthly (scheduled, 14th): fundamentals and balance sheets, event check and catalysts, theses and cat-views, 13F filings and investors, backdrop, three questions, the input checks above.
- Quarterly (inside the monthly run when SEC publishes): bulk 13F data set, specialist coverage, top holders.
- Manual only: hand theses and deal comps beyond the monthly additions, peak-sales reviews.

## Record restructure, stale data and balanced calls (Nov 27 2026, midday)
- Record has four views: Track record (line chart now above the example dot plot), Lessons (call backtest + catalyst post-mortems), North star, Book (tracked paper book + rebalance check + thesis watch + today's ranking and audit, with the stale list). The separate Top-20, Backtest, Post-mortems and Ranking audit views are folded in.
- Conviction score: no stage discount (rejected by the PM: an unprecedented Ph1 result in a large, poorly served market can matter more than incremental Ph3 data). Efficacy and differentiation are judged on the totality of the data when they are set, including read-through from outside the company: an older drug with the same mechanism (proven efficacy, toxicity problems), competitors' trials, and adjacent failures or successes (patch 2026-11-27_readthrough.py: BBOT efficacy 3, BIOA 3, ARVN PoS 0.07, OCGN PoS 0.30). Each such judgement adds a "Read-through:" sentence to the company's efficacy text so the card shows why; biomarker-only or mixed data score lower whatever the phase (patch 2026-11-27_evidence_judgement.py: BBOT 4, ARVN 2, ALT 3). Size of prize uses risk-adjusted peak (peak × PoS); cash shells (lead discontinued, liquidation, wind-down) get no evidence or prize credit.
- Analyst price targets: scripts/fetch_targets.py, weekly (Monday run, after prices). Source: stockanalysis.com forecast pages (free, S&P Global consensus; robots.txt allows them; the domain is on this account's allowlist). One request at a time with a pause and an honest user agent; a page that fails keeps last week's entry (keep:1); names with no target in the past year are dropped.
- Areas charts: the faint background stocks narrow to the cluster, area or indication group drilled into.
- Calls are the valuation view; no fixed conviction threshold changes them (the 3 / 7 rule was removed at the PM's request so cheap, mediocre names are not favoured for lack of 7+ scores). Value and conviction are blended continuously in the ranking, which drives every best-ideas list.
- Stale scan found ZURA (HS Ph2 failed Nov 9, was in the book), ADCT (Oct debt restructuring) and RCUS (PRISM-1 stopped): patched in 2026-11-27_stale_fixes.py. The book was refrozen (same Nov 25 prices, no P&L lost) without ARTV, ARVN, NKTR, ZURA.
- Holders: scripts/build_holders.py rebuilds top holders from the SEC data set (Jun 30 2026) with specialist tags by SEC identity; older Yahoo rows kept for names not in the set.
- Capital drill-down cells shade green (bought) / red (sold) by size of the change relative to the position; the drawer's holders-over-time table does the same.

## Closing the loop: rebalance, thesis watch, post-mortems, ranking audit, weekly run (Nov 27 2026)
- Weekly: `python3 scripts/weekly.py` does the whole refresh and writes data/weekly-digest.md (a scheduled task runs it Monday mornings and posts the digest). `--digest` rewrites the digest only.
- Rebalance: scripts/rebalance_book.py (`--dry` to preview) applies the rule against the live Top-20 ranking: exit longs below #25 / shorts below #8 or whose call changed; fill empty slots with the best-ranked names not held; resize when live size differs by > 2% of NAV. Each rebalance appends a segment to data/book.json (NAV carried forward); scripts/mark_book.py chains segments. The paper book page shows the live check (same rule, window.REBALANCE) and the history.
- Thesis watch: scripts/thesis_watch.py -> data/thesis-watch.json; shown under Paper book. Status break? / check / intact from 8-K headlines and items since entry, a down-25%-vs-XBI price check and a closed-event-window check; 'wrong if' text from th_cat (else v2 wcm / th_miss).
- Post-mortems: scripts/snapshot_expect.py freezes each name's next-event expectations to data/expect/<asof>.json (first: 2026-11-25); scripts/postmortem.py grades events whose window has closed (biggest day in the window + 3 days, nearby 8-K headline, move vs XBI; good ≥ +10%, bad ≤ −10%) and calibrates by event type. Record › Post-mortems.
- Ranking audit: Record › Ranking audit lists the long (top 30) and short (top 12) rankings with score parts, and conflicts: Strong Buy calls ranked below #40, calls whose opposite score is 2+ higher, top-15 names too small to hold, and theses whose opening word contradicts the call. On Nov 27: 35 conflicts, mostly Strong Buys on valuation with weak evidence or catalysts.

## Stale inputs after a readout: the IMUX miss (Dec 14 2026)
- What happened: both Immunic relapsing-MS Phase 3s failed on Dec 8 (stock −86% that day), yet the Dec 14 weekly run ranked IMUX #1. The run refreshes prices, filings and the book; it does not re-research theses, odds or scenarios. The new $32M cap against unchanged "Ph3 fully enrolled, futility passed" inputs produced +1320% upside. Nothing caught it: the stale scan read only the headline ("Announces Topline Results"; the failure was in the subhead), thesis watch covers only book names, and the "leaves band" line in refresh_apply was routine output.
- Fixes: (1) scripts/stale_scan.py reads the press release's first ~1,500 characters for failure language, with wider wording (endpoint not met, neither met, missed, did not achieve/reach, futility). (2) A price shock flags any name: a day 40%+ down or 60%+ up vs XBI in the last 60 days. (3) A flag clears only when our inputs carry the same language (regex, not word stem), or when the inputs were reviewed on or after the event (`inputs_reviewed`, `last_verified` or `inputs.date`). (4) The digest opens with "Inputs to review first". Flagged names stay out of the Top-20 book (as before).
- Weekly duty: every flagged name gets read and patched (pipeline/patches/<date>_<name>.py, as for ZURA and IMUX) with `inputs_reviewed` set to the review date, or signed off unchanged by setting `inputs_reviewed`. A flag in the book or the top 25 of the ranking is a notification item, not a footnote.
- IMUX: pipeline/patches/2026-12-14_imux_ensure_fail.py. The lead is now progressive MS (PoS 4%, peak $0.5B). The call is AVOID by judgement (`call_override`): left alone, the model treats a failed company trading below cash as a cash-backed long (as with ZURA), but here the cash left for holders depends on a strategic review that has not reported. Remove the override when it does. Cards show "our judgement, not the model" for any override.

## One ranking everywhere (Nov 27 2026)
- window.TOP20() (synth2.html, Record › Top-20 book) is the single best-ideas ranking. Brief › Best ideas (brief.html), the three questions' strongest longs/shorts (synth2.html), Companies › Best longs / Best shorts chips (Top-20 names plus high scorers too small to size), What's next highlighted rows and the 'Top-20 book names' filter (synth.html) all read it. SYN_PRIORITY remains only as a fallback.
- The paper book is now a frozen copy of the Top-20 book (tests/freeze_book.py, rewritten): 15 longs / 5 shorts, long-biased, no XBI hedge. The Nov 25 book (20/15 with hedge) is kept as data/book-v1-2026-11-25.json. Refreeze only at a deliberate rebalance; mark daily with scripts/mark_book.py.
- A Long call can rank above a Strong Buy in the book when its catalyst tilt is larger: the call is the valuation view, the book rank adds timing.

## Checks, overhang, deal comps, holders, backtest and Top-20 book (Nov 26 2026, evening)
- Prices refreshed to the Nov 25 close (scripts/refresh_apply.py; asof-baked snapshot date updated). scripts/price_check.py compares every Jun 30 close with the price implied by SEC's bulk 13F data and flags stale series and data.json/cache gaps.
- Runway: scripts/runway_check.py recomputes burn from 10-Q operating cash flow (SEC XBRL companyfacts, cache/xbrl) for names under 10 quarters; data/runway-check.json. Patch 2026-11-26_runway_ocf.py applied 19 fixes (our cash kept: XBRL 'current' tags miss long-term investments). Burn ≤ 0 from one-off inflows (VIR, ZURA, OBX) and MNKD left alone.
- Peaks: same-indication scan; patch 2026-11-26_peak_review.py (NUVB 0.8B, KURA 0.3B + frontline program, VYGR 2.0B, ACIU 1.5B). Still to review: IDYA, VERA, GLSI, IPHA.
- Stored calls: scripts/sync_calls.py runs after every build (not with --no-audit) and writes the page's live calls into data/data.json.
- 13F: build_13f.py now drops CUSIP mappings whose Jun 30 13F-implied price is more than 2× off our close (54 removed: Palantir→PTN, Compass Pathways→CMPX, converts, stale pre-split CUSIPs). 11 specialists added (First Light, Jones Hill, Rhenman, Tetragon, B Group, Privium, Superstring, Atle, BML, ACT, Knott); 182 funds.
- Why-lines: explain_moves.py prefers data/approval/deal headlines over offering filings on the same day and drops fragments and risk boilerplate. Spot check of 50 before the fix: ~34 specific and right, ~7 generic (sector / steady drift), ~9 garbled or pointing at the wrong filing.
- Overhang: scripts/overhang.py (SEC submissions + prospectus text, cache/overhang) -> data/overhang.json: shelf (S-3/ASR/F-3), ATM (424B with sales-agreement language), last priced raise (offering table or per-share price; discount to prior close) and 8-K 3.02 placements. Companies › Overhang column next to Runway; the drawer's financing check uses it.
- Deal comps: data/deals.json (56 deals 2023-25, from memory of announcements; extend as deals happen). Companies › Deal comps next to Street: median value for same cluster + stage (falls back to stage only), and × EV.
- Holders over time: drawer › Ownership › Specialist funds over time (last 4 quarters, from 13f.json hist/trd).
- Backtest: scripts/backtest_calls.py -> data/backtest.json; Record › Backtest. Sep 11 calls to now, vs the average covered stock (XBI flat while the average covered stock fell 18.5%). Re-run monthly; judge on 6-12 months.
- Top-20 book: Record › Top-20 book (live, window.TOP20): 15 longs + 5 shorts from calls, conviction and catalyst tilt; weights by conviction, skew and volatility; caps 8%/5% NAV, 10 days of 20% ADV, 4.9% of the company; names below 1% of NAV listed separately.

## Financing check replaces the call penalty (Nov 26 2026, noon)
- Thin financing no longer changes the formula call (no penalty, no caps). computeCall still records r._fin (raise to 8 quarters, share handed to new holders at ~15% below price, value at stake) and the drawer's Financials section shows a Financing check (finCheck in template.html) for any name with < 8 quarters of cash: evidence for "overhang / opportunity" (strong data, specialists adding ≥ max($5M, 2% of cap) last quarter, down 30%+ in 3 months, low short volume) vs "the market knows something" (thin data, specialists cutting or absent, up 50%+ in 3 months, short volume ≥ 55%), a lean, and the size of the fix. The point is to answer why the market will not fund it before sizing, not to rule it out.
- Fund drill-down position table is compact: trade tags (▲/▼ $, new, exit) sit to the left of the value on one line.

## Financing penalty in the formula call (Nov 26 2026, midday)
- computeCall (template.html): for runway < 8 quarters, R = (8 − runway) × burn (burn = cash ÷ runway) must be raised at ~15% below today's price, so our value F becomes min(F, (F + R) × 0.85·MC ÷ (0.85·MC + R)) before the band test. Under 4 quarters no STRONG BUY; under 2 no LONG. The valuation notes show the raise, the share handed to new holders and the value lost (r._fin). On Nov 26 it moved 12 calls (e.g. ZNTL, PMVP, PROK, GUTS, CING, FBIO, PYPD from STRONG BUY to LONG; BHVN, KOD-before-fix to HOLD).
- The penalty is only as good as runway_q. Burn from GAAP loss can be distorted by warrant revaluation or one-offs (NERV showed 0.6 quarters; real ≈ 4.7). Check names with runway < 3 quarters against the latest 10-Q after each refresh and patch (2026-11-26_financing_inputs.py: NERV runway, KOD cash incl. $69M ATM, SLS efficacy 4 so its call is a valuation SHORT, not STRONG SHORT).
- data/data.json `call` and `call_reason` are stored snapshots and can be stale; the page recomputes calls at load. For any offline comparison, read live calls from the page (DATA[i].call after load), not data.json.
- Fund drill-down: today's 8 largest positions are coloured, largest on top, everything else at the bottom; bought / sold / price-effect values sit on the bars; a dashed line separates them from the largest position / best / worst holding lines.

## Fund drill-down labels and What worked causes (Nov 26 2026)
- Fund drill-down: axis ticks at 1/2/2.5/5 × 10^k (niceAxis), total book labelled at each quarter-end; under each quarter: bought, sold, price effect ($ and % of the starting book), the largest position, and the biggest dollar gain and loss on positions held at the start (price effect only, % of starting value).
- What worked example cards: a "why:" line for every best/worst/exception card without a hand-written driver, from data/move-why.json (keyed ticker|start quarter|hold). Built by `python3 scripts/explain_moves.py` (needs a built index.html; it lists the cards via the page's WW_CARDS hook): the biggest one-day moves in the holding window, matched to the company's 8-K filed −1 to +3 days around them (press-release headline, boilerplate filtered), else a sector-wide day (XBI ±3%+) or "mostly the sector" / "steady climb/slide". Rerun after each price refresh and rebuild. Headlines are the companies' own; they are not checked by hand, so a "positive" headline on a big fall is flagged "(sold off on the news)".

## 13F holdings checks and fund drill-down (Nov 25 2026, late night)
- Click any row of the Capital › Investors leaderboard for that fund over time: stacked biotech book by position, bought / sold / price effect each quarter, and a position × quarter table with estimated trades (end value − start value × price change). Data: `hist` and `trd` per fund in data/13f.json (positions ≥ $1M at any quarter-end, $K).
- build_13f.py now (1) maps CUSIPs found in SEC's bulk 13F data set before building fund books (Abivax ADRs, Scholar Rock were being dropped), (2) rejects CUSIP→ticker matches whose issuer name doesn't start like the company's name, nickname or "formerly" name (Terns→NKTR, iRhythm→RYTM, PTC Inc→PTCT, Eton→XENE were wrong; Chemomab→COAG allowed as a known rename), (3) lists one fund per CIK (Suvretta now files as Montanova). It saves cache/13f/cusip_map.json for spec_coverage.py.
- Check after each 13F refresh: `python3 scripts/spec_coverage.py`, then compare each tracked fund's 2Q26 biotech book with the bulk data (`tracked_rows` in data/spec_coverage.json). As of Nov 25 every fund's total 13F book matches SEC to within ~3%, and biotech books match except Deerfield (the bulk figure includes convertible notes, which we exclude).
- The old Yahoo top-10-holder snapshot (which showed e.g. Balyasny at $219M, counting only stakes where a fund was a top-10 holder) is no longer shown.
- What worked: the quarter strip spans the full window width (.ww-full) on screens wider than 1240px.

## Quarterly prices, market caps and What worked (Nov 24 2026)
- `python3 scripts/rebuild_priceq.py` after fetching daily prices: rebuilds quarter-end adjusted closes from cache/prices (the old file was only gap-filled and partly unadjusted).
- `python3 scripts/fetch_shares_hist.py` (Yahoo share counts → cache/shares) then `python3 scripts/build_mcq.py` → data/mcq.json, point-in-time quarter-end market caps (split-adjusted, calibrated on the Sep 12 2026 snapshot).
- data/retro-2025.json holds researched drivers of the biggest 2025 moves; data/stage-sep12.json the Sep 12 snapshot stages.
- Point-in-time clinical phase needs ClinicalTrials.gov, which the workspace allowlist blocks; allow clinicaltrials.gov to add it.
- `python3 scripts/classify_modality.py` tags each lead program with a broad modality (data.json and parked rows; hand overrides inside); What worked uses it.
- `python3 scripts/classify_novelty.py` tags each lead program First-in-class / Next-gen, validated / Late entrant from diff_detail, threat and pitch (hand overrides inside; checked by hand for the 45 largest). Rerun after rewriting differentiation text. Modality and Novelty rows in What worked are benchmarked against classified names only, since dropped-out names are mostly unclassified.
- Point-in-time clinical phase needs clinicaltrials.gov, which the workspace network allowlist blocks; once allowed, fetch each lead drug's trial history and feed it to DIMS.stage.
- Catalyst setups (What's next, synth.html `setups()`): event tree per lead-program binary catalyst in the next six months. Failure value = 85% cash + existing business + 10% of the market's pipeline value; success value = price-implied at historical step odds (FDA 85%, Ph3 55%, Ph2 35%, Ph1 60%) tilted halfway in log terms toward our model, capped 2×. Our odds from PoS by step. IPO placeholder calls are excluded. Retune `QM`/`CTP` if base rates change.
- What worked holding period (1/2/4 quarters): cohorts formed at quarter start, held N quarters; longer holds overlap.
- Capital tab: `python3 scripts/build_investors.py` (after fetch_prices) → data/investors.json: holder books from holders-baked.json priced at the Sep 11 snapshot and now, 12M look-back, XBI/IBB/median benchmarks, ownership split. data/capital-markets.json is hand-entered from William Blair's Quarterly Rx (follow-ons, PIPEs, venture, M&A, funds by quarter; IPOs by quarter): add the new quarter each time a recap comes out. Equity supply and the IPO market table moved from What's next to Capital › Liquidity.
- What's next: setup numbers sit on each catalyst row; filter Best setups = expected ≥ +25% or ≤ −15%. Filing/acceptance/submission events are not binary and are skipped.
- What's next numbers by method: tree (lead readout/FDA), o (other program: 25% of pipeline value at historical odds), r (filing/acceptance: 92%, refusal −30% of program), c (sales/launch update: ±12% approved, ±8% others). 'What we expect' comes from the event's expected return (±10%); ⚑ flags events pointing against the stock call.
- Capital › Investors: ownership by company size, average position, median stake, top-5 concentration and style vs all specialists (book-weighted size, stage, area, modality, novelty; ≥10pt gaps). Holding period needs 13F history from sec.gov (blocked in this workspace).
- Capital › Liquidity › Net equity supply = (IPOs + follow-ons + PIPEs) − 70% of M&A value, as % of covered cap at quarter start (XBI-scaled before 4Q24), vs XBI same and next quarter.
- Catalyst scoring is one rule per event class (synth.html `EVC`, `evcOf`): lead readout/FDA decision = event tree (our view); other-program readout, data update, filing, FDA meeting, trial start = priced fair on a program stake; sales updates, corporate and other = symmetric % of cap. Only the tree carries expected return. The class table is under the setups chart.
- Liquidity chart: raised (stacked) and M&A bars on one axis, net equity supply line = IPO + follow-on + PIPE − 70% of M&A. The correlation note sits under the chart.
- SEC: data.sec.gov works (filing lists); 13F holdings documents need www.sec.gov allowed as well.
- Catalyst views: data/cat-views.json holds our judged view per important catalyst (odds, expected move each way, why), matched by ticker + a text fragment of the event; it overrides the rules (★ in What's next, filter ★ Our views). At each refresh: delete views whose events happened, add views for new key catalysts (start with the largest caps and our Long/Short names), and re-check odds against new data.
- 13F: `python3 scripts/fetch_13f.py 9` (SEC EDGAR: data.sec.gov + www.sec.gov must be allowed; ~45 min for ~160 funds, cached in cache/13f, re-runs only fetch new filings) then `python3 scripts/build_13f.py` → data/13f.json (CUSIP→ticker by issuer name + share-count match; biotech book, holding period, turnover, copy-the-book 4Q/8Q returns vs XBI, specialist pool). Capital › Investors shows the 13F leaderboard; the Yahoo snapshot stays in a fold-out.
- What's next shows Moves the stock? (Major ≥30% / Moderate 10–30% / Minor, from the value riding on the event) and Skew (positive if our odds ≥ typical step odds +10pt and the stock trades below our value; negative if our odds ≤ typical −10pt or the stock is 25%+ above our value; balanced otherwise; ★ written views override). Duplicate catalyst lines for the same event in the same month are merged.
- Ownership: `python3 scripts/fetch_13f.py --big` pulls the latest 13F for the 31 largest index funds, banks and generalists (cache/13f/big_ciks.json; Vanguard now files as Vanguard Capital Management and Vanguard Portfolio Management); build_13f.py combines them with the specialist books into own[ticker] = share of shares outstanding by type.
- Skew (What's next) = four ±1 signals: our odds vs typical step odds (10pt gap for FDA/Ph3, 20pt for Ph1–2); valuation once (25%+ above our value −, else cash ≥70% of cap or ≥100% upside +); 3-month move (≥+75% −; ≤−40% + unless prior data weak); prior data strength for readouts. ±2 = skewed. For approved companies only events naming the lead drug count as lead. Events whose text points to 2H/year-end 2027 or 2028 are treated as undated.
- Complete ownership: download SEC's quarterly Form 13F data set (sec.gov/data-research/sec-markets-data/form-13f-data-sets; newest zip) to cache/13f_bulk/q2 and run build_13f.py → own_all (every 13F filer, by type) and flow (specialist buys/sells, value ÷ point-in-time cap, 2026 IPOs excluded). The Sep 30 data set appears after November; swap it in when it does.
- Public-target M&A cash (proposal for net supply): tag each M&A deal in the William Blair/BioPharma Dive deal lists as public or private target and cash vs stock, sum cash paid to public holders per quarter (equity value × cash share). Cross-check with our own coverage: names leaving coverage as "acquired" × their last market cap.

## Next-quarter backdrop (What worked › "Next quarter: our call") — every quarter, and check monthly

The calls live in `data/backdrop.json`: `backdrop` (4–6 plain sentences on the market), `calls` (one per What-worked dimension: `favour`, `avoid`, `why`), `sources`. They are judgment, not a formula. The page shows each group's 2025–26 record next to the call.

1. **Gather the evidence** (30 minutes):
   - XBI level and quarter-to-date move; clinical- vs commercial-stage and small- vs large-cap performance (latest William Blair / Jefferies recap, or our quarter-end prices).
   - Rates: last Fed move and what the market expects next.
   - Capital: our Capital › Liquidity page (IPOs, follow-ons, public-target M&A cash, net supply) and the specialist pool trend.
   - The next quarter's catalyst calendar (What's next: Major events by area and stage) and conferences (JPM in January, AACR/AAN in April, ASCO in June, ESMO/EASD in the autumn, ASH in December).
   - Policy: FDA leadership and review behaviour, drug pricing, vaccines, tariffs, China licensing.
   - The What-worked strip: each group's record and its last two quarters.
2. **Write the backdrop**: 4–6 sentences, each a fact with a number, from the evidence above. No predictions in the backdrop itself.
3. **Make the calls**: for each dimension (stage, size, momentum, share price, modality, novelty, area) name the group to favour and the group to avoid, and say why in one or two sentences, quoting the record where it supports the call. A call may go against the record only if the backdrop has changed, and the `why` must say so (e.g. vaccines in 1Q27).
4. **Sanity checks**: every number in a `why` must match the page (record and last quarter); favour and avoid must be different groups; no group is favoured on record alone without a reason from the backdrop.
5. **Monthly refresh**: re-read the calls; if the backdrop has shifted (a rate surprise, a big sell-off, an M&A pause, a policy shock), edit the affected calls and update `written`. At quarter-end, score last quarter's calls (did the favoured group beat the avoided one?) in a line at the top of the backdrop, then write the new quarter.
- Catalyst stakes (after the Nov 25 audit): unapproved lead = market's pipeline value; approved company = 15% of cap for a new indication of the lead, 6% for another program; other programs at unapproved companies = 15% of pipeline value (max 20% of cap). Only lead readouts/FDA decisions can be Major.
- Specialist set = SPECIALIST_INVESTORS + data/specialists-extra.json (biotech-focused filers found in the SEC data set: ≥30% of book and ≥$200M in our names). Re-scan each new data set (see the scan in the Nov 25 session: rank filers by $ in our names and biotech share of book) and add new ones; `watch` lists large generalists to know.
- Net supply uses public-target M&A cash: data/capital-markets.json ma_pub_usd (yearly public share from William Blair's private-target totals; exact where a recap gives the split) × 90% cash.
- Brief › The three questions (synth2.html BRIEF_Q3): built from What worked (WW_SUMMARY + backdrop calls), the priority trades with variant views, Major catalysts with skew (written views first) and the raise model. Each refresh, open Brief and check every answer still reads true.
- Scheduled task "BioStocks monthly refresh" runs on the 14th at 2:40 PM ET with a general prompt covering all of the above.

## Scenarios, Kelly ranking and learning (Nov 27 2026, PM review: first principles, no stiff rules)

- **Valuation** (template `valParts`): no rule adjusts PoS, peak or timing from the efficacy/differentiation scores any more (the PoS floors and caps, x0.4/x0.7 peak haircuts and "two years sooner" rule are gone). The values those rules produced on Nov 27 were baked in as explicit inputs (`2026-11-27_bake_rule_values.py`) and flagged `inp_review`; the monthly run re-judges them, best-ranked first.
- **Judged inputs**: `pos`, `peak_sales` (patients actually treated per year x net price; for one-time therapies the yearly flow through the eligible pool), `yrs_appr` (years to approval, else the stage's typical timeline), `pos_comm` (approved products: odds the launch reaches our peak; unjudged = even odds), `yrs_peak` (approved: years to peak, else ~4), `ps_mult` (a lower sales multiple for mature, declining or indebted businesses), `dev_cost`, `val_note` (the reason, shown on the card). First-principles review of the top ~70 names: `2026-11-27_first_principles_review.py`.
- **Scenarios** (template `scen`): if it works = peak x multiple discounted to approval (approved: to the peak year) less spend, plus other programs and net cash; if it fails / stalls = net cash less burn to the readout and a wind-down quarter (can go negative: losses beyond cash dilute holders) plus other programs; a stalled loss-making launch is worth ~1x sales. The price implies a PoS; we bet on our PoS blended with it by our track record (`data/calibration.json` w, 50/50 until resolved events say otherwise). No real upside (price above our best case) or no binary event (cash shells): the stock's own volatility instead.
- **Ranking and size** (synth2 TOP20): the Kelly growth rate of the position we would hold; size = quarter Kelly (KELLY_FRAC), capped at 8% / 5% of NAV, 10 days of 20% ADV and 4.9% of the company. Liquidity never removes a name. Calls: LONG / SHORT when quarter Kelly >= 1% of the book; STRONG for the 15 / 5 names in the book; WATCH otherwise.
- **Learning**: snapshots record our PoS, the price's PoS and event odds weekly; `postmortem.py` grades events; `calibrate.py` scores both forecasters (Brier) and sets the weight on our view, shrunk toward 50/50 by a 20-event prior, plus lessons where we are over- or under-confident. Record › Lessons shows it. The monthly run reads the lessons and adjusts its judgements, saying why.
- **Card**: "Scenarios" (if it works / fails, what the price pays for in peak sales at our PoS, odds, expected return, the bet, short interest, the input judgement and anything still to review) replaces the legacy trade card and lens (ideaScore / tradeCard / lens-data, a 100-point weighted score).
- **Retired** (no visible effect, verified by blanking each and diffing every page and card): livebaked, pitch-ext, portfolio-baked, sug-data, tp-extra, retro-data, kd2, tanotes, taexpnotes, lens-data. Card news now comes from `latest_filings.py` (SEC 8-Ks, weekly) instead of the Nov 22 press-release snapshot. The "quality" screen (science >= 3.5, cap >= $500M, runway >= 8q) is gone: Q marks book names and lists sort by the ranking.
- **Short interest**: `fetch_shortint.py` weekly (stockanalysis.com statistics pages); shown on the card and in the short ranking. Borrow fees are not available free.
- **Options-implied moves**: not built. Cboe's free delayed-quotes endpoint refuses automated requests (Cloudflare 403) and we do not work around it; a free source with an API (e.g. a Tradier sandbox key) is needed.

## Deals, risk, issuers and the guide (Nov 28 2026)

- **Price history**: `fetch_prices.py` now identifies itself honestly (it used to send a browser user agent) and runs two requests at a time; Yahoo serves the data either way.
- **Post-deal dataset**: `deal_history.py` (weekly, cached SEC documents) -> `data/deal-history.json`: every priced follow-on, registered direct, IPO and PIPE by a covered company since 2023. Discount is measured against the issuer's own stated last sale price; pricing date from the prospectus ("On <date>, the last reported sale price", else the cover date), else the business day before filing. IPOs (under a month of trading) have no discount; returns run from the offer price at +1/+30/+90 trading days, raw and in excess of XBI. Medians by discount, structure, size and year. Shown in Capital > Issuers.
- **Betas and risk**: `betas.py` (weekly) -> `data/betas.json`: two-year weekly betas to XBI with a Vasicek (Bayesian) pull toward the cross-section in proportion to each estimate's error. Record > Book shows gross/net, beta-adjusted net, the XBI hedge, sector vs stock-specific risk and two stresses (XBI -10/-20/-30%, and every book catalyst in the next 3 months going against us or our way).
- **Capital > Issuers**: companies sorted by runway minus months to the next major catalyst (cash raised after the last reported quarter is added), shelf / ATM, last raise, top specialist holders, our call; then the deal base rates and the latest deals.
- **Visual guide**: the "?" button and About > Visual guide open an overlay showing where everything is, what feeds it and how often it refreshes. Methodology and Refresh status (legacy panels describing the old rule-based method) were removed from the menu.
- **Review pass 2** (`2026-11-28_review_pass2.py`): 39 names re-judged, including ARTV back to a cash shell (a removed rule had lifted the discontinued AlloNK program to 25% PoS) and short-book inputs that made real businesses look worthless (IPHA, NBTX, CTY). 74 lower-ranked names remain flagged for the monthly run.
- **Monthly, added Nov 28 2026** (the monthly run follows this runbook end to end):
  - `deal_history.py` and `betas.py` also belong in the monthly market-data step.
  - 16 names whose hand-written view disagreed with the model's call are flagged `inp_review` (patch `2026-11-28_view_stance.py`). The disagreements that matter most are CELC, PGEN, KYMR, AMPH, RANI, OCS, TSHA, HRTX and EBS.
  - For each of those, decide whether the inputs or the old view were wrong. The inputs to check are PoS, pos_comm, peak, cash, burn and net income. Fix the inputs, then rewrite `th_view` in `data/theses.json` so it agrees with the call. The build audit should then show no `call_mismatch`.
  - Check Capital › Issuers for sense. Read the Book risk panel and report the beta-adjusted net and the XBI hedge in the summary.

## Pitch view, short coverage and live view lines (Nov 28 2026, later)

- **🎯 Pitch** (nav button, or the P key): the top 3 longs and 3 shorts by Kelly growth (default $500M+ market cap), each with the view, our odds vs the price's, catalyst, what changes our mind and the input judgement; then the record (earliest cohort's scorecard, best and worst, and what changed). Code: `openPitch()` in `pipeline/nav.html`.
- **Shorts need the whole company valued** (`coverGap()` in template.html, called from `computeCall`). A SHORT call needs a hand-written thesis, a judged `book` of other assets, a `coverage` judgement ('single' or 'complete'), or a mapped `assets` list with no other Phase 2+ program. Otherwise the call is WATCH and the card says why ("Why not a short"). Before this, 60 of 72 names above $3B were shorts because their other products were not in the number. Monthly: map the pipelines of the large WATCH names (value other programs in `book` with a val_note, or set `coverage`), best-ranked first.
- **Card view lines are facts only** (`2026-11-28_pitch_cleanup.py`): the valuation half of 250 old pitches (formula ratios, stale caps) was removed; the live valuation is in "What the market misses" and Scenarios. New pitches should state data and catalysts, not ratios; use {imp} {ours} {mktsales} {oursales} {cap} {cash} tokens for any number that moves.
- **APMD** re-judged on the published SynAIRgy data (peak $500M, PoS 80%); **BLTE** set to coverage 'single'.
- **deal_history.py**: IPO sizes now come from the "Initial public offering price" table; the "gross proceeds ... less than $700.0 million" emerging-growth boilerplate is no longer read as the deal size. 557 deals.

## Platform-ready book, alpha test, endpoints and the deal record (Nov 28 2026, evening)

- **Ranking by growth at the size we can hold** (TOP20 in synth2.html): each name's Kelly growth is evaluated at its capped weight (mu*w - (mu/f*)*w^2/2), so a great bet we can only hold at 0.3% no longer takes a slot from a slightly weaker bet we can hold at 8%. Liquidity still only sets size. The book was refrozen on this ranking (15 longs, 5 shorts; gross ~130%).
- **Hedged view and factor exposures** (Record › Book, risk panel): the hedged return (book minus beta-adjusted net x XBI) once marks exist; size, momentum and cash-burn exposures in standard-deviation units; a 30-name custom short basket (Watch/Short names only, none held) aimed at the book's net tilt and sized to its beta.
- **Is it alpha?** `alpha.py` (weekly) -> `data/alpha.json`, top of Record › Lessons: beta-adjusted returns by Sep call group, the weekly information coefficient of the Sep model upside (it was -0.085, t -3.4: the retired formula was anti-predictive), and the long-short spread in XBI down vs up weeks. It runs the same test on the scenario model's expectation snapshots once a set is four weeks old.
- **Deciding endpoint** on every binary card (Scenarios): `r.endpoint` (written for the book and pitch names; otherwise a stage default marked as not yet written), what the price needs, the exit set before the event, and an evidence check for single-arm/open-label/small/ex-US data. Monthly: write `endpoint` for every name entering the book.
- **Deal record** `ecm_ledger.py` (weekly) -> `data/ecm-ledger.json`, Capital › Issuers: every follow-on/RD/PIPE since Sep 11 with the call we had on the pricing date and the pre-stated policy (anchor if Strong buy, allocate if Long, else pass); returns from the offer at +30/+90 days vs XBI, and the discount captured vs buying the day before.
- **Whole-company values** for the 20 largest names (`2026-11-28_largecap_pipelines.py`): other programs in `programs`, judged launch odds, judged sales multiples (royalty 5x, profit-shared 2.5x), `coverage='complete'`. **Re-judged** the 9 view/model conflicts plus MLTX, XNCR, ACHV, RGNX (`2026-11-28_rejudge_shown.py`); HRTX carries `deal` (pending sale: no directional call). **Fixed** debt being subtracted twice for `book_add` companies.

## Four-tab dashboard, step 1 (Nov 28 2026, night)

- The previous dashboard is archived as `backups/classic-dashboard-2026-11-28.html` (open it directly to use the old layout).
- `pipeline/v3.html` (appended last by build.py) adds: **Today** (decision queue: trades due, theses to reread, events in the next three weeks on names we hold or have a call on, new deals and filings with the pre-stated policy, big moves, top of the ranking), **Ideas** (one long/short ranking with filters and an expandable pitch row), a cleaner **Book** header, the **Your fund** panel (`window.FUND()`, saved in localStorage; TOP20 sizes, caps, liquidity, ownership, minimum market cap and long-only all follow it), and the decision-first card tidy layer.
- Nav: Today · Ideas and book (Ideas, Book, Has it worked) · ECM (Issuers and deals, Financing window, Anchors) · Research (Areas, Companies, Calendar). Old tab/lens names and hashes still route; archived pages open from Archive ▾. P opens Ideas.
- Company card: The call → Scenarios (value strip and odds picture, deciding endpoint, size) → Next catalyst; Evidence and Capital fold; Full DCF build (dcfFull, lead drug only) folds at the bottom. The old Summary and takeout-multiple Valuation blocks are removed.
- Quoted peaks in hand theses ("$X B peak") now render from the judged input, and {imp} never shows below 0%.
- Step 2 (next): ECM and Research pages in the same style, the "?" guide rewritten for four tabs, and the archive tidy.

## Monthly run, Dec 14 2026
- **Fresh clone, empty caches.** The scheduled run starts from a clean checkout: cache/ (prices, 13F, 13D/G, overhang, XBRL) is git-ignored and empty, so the SEC steps take their full first-run time. fetch_prices.py lost ~126 names to Yahoo throttling on the first pass. (Superseded Dec 18 2026: do not rerun into throttling; prices persist in data/px and the next run fetches only what is missing; see Yahoo etiquette above.) XBI, IBB and SPY are not in its ticker list; fetch them explicitly (`python3 scripts/fetch_prices.py XBI IBB SPY`) or moves_since/mark_book have no benchmark.
- **ACHV now trades as QUIT** (Achieve renamed AchieveRx, Nov 2026). fetch_prices.py maps it (`ALIAS`); rows, ledgers and the book keep ACHV.
- **Prices are intraday.** The run fires at 2:40 PM ET, so "Dec 14" prices are mid-session, not a close.
- **Web-search allowance.** One run gets ~200 searches shared by every agent. The event check (80 names in four parallel groups) used them all; movers outside the list were read from SEC 8-K/6-K text instead. Budget ~120 searches for the event check and keep the rest for movers and catalyst views.
- **Fixes:** normalize_catalysts.py crashed on schedule entries with `d` but no `s`/`lab` (added by hand patches); those got `s`/`lab`. update_status.py now writes the tape label from ASOF. The Dec 1 review had written its date into `inp_review` instead of `inp_review_done` (69 names showed "To review. 2026-12-01"); moved.
- **13F, Sep 30 2026 data set.** SEC's 01sep2026-30nov2026 Form 13F data set is in cache/13f_bulk/q2 (bulk period 30-SEP-2026). build_13f.py and price_check.py were hard-coded to Jun 30 2026 (the mapping price check then removed good CUSIPs and flagged 238 names); both now read the data set's main quarter from SUBMISSION.tsv. In a fresh cache, fetch_13f.py needs CIKs: specialist CIKs are re-seeded from data/13f.json `funds[].cik`, and the big-holder CIKs (BlackRock 2012383, FMR 315066, JPMorgan 19617, T. Rowe Price Associates 80255, D. E. Shaw 1009207, Goldman Sachs Group 886982, Morgan Stanley 895421, State Street 93751, Wells Fargo 72971, Susquehanna 1446194) were checked against EDGAR; EDGAR name search picks wrong entities for several of them. fetch_13dg.py was not rerun (the weekly run refreshed data/13dg.json the same morning).
- **Text fields.** eff_short is rebuilt from `efficacy` by concise_text.py and drops read-through sentences, so outcome and "Read-through:" sentences go into `efficacy` (shown on the card); patch 2026-12-14_efficacy_text.py does that for this month and fixes ten one-liners the events made wrong.
- Patches: 2026-12-14_monthly_events.py (80 names; log in pipeline/logs/events_2026-12-14.md), 2026-12-14_movers.py (NMRA), 2026-12-14_readthrough.py (KYTX, ALT, endpoints for ALMS/TARA), 2026-12-14_catalyst_fixes.py, 2026-12-14_runway.py (RARE), 2026-12-14_efficacy_text.py, 2026-12-14_cgem_benchmark.py.

## Valuation method: risk-adjusted DCF (live Dec 18 2026)
Value = the lead's commercial DCF at 10% (category assumptions in `data/dcf-assumptions.json`) × blended odds, less risk-weighted
remaining development and overhead, plus other programs at stage base rates (capped at 0.5× the lead's risk-adjusted value), plus
net cash; approved companies are charged actual SG&A/R&D (`data/opex.json`); tax losses and Sec. 382 limits from 10-Ks
(`data/nol.json`); real partner terms (`data/partners.json`). Upside = value per share ÷ price − 1. Book rules: edge holds in all
sensitivity cases, a dated test within 18 months, evidence A/B for longs, ≥0.5% of NAV, and the whole company captured (revenue
explained by what we value). Upkeep runs automatically: `peak_check.py` (patients vs pool, price range) inside consistency_check,
`fetch_opex.py`, `build_pipeline_programs.py`, `fetch_nols.py`, `partners_watch.py` in the weekly run. To change an assumption,
edit `dcf-assumptions.json` (each value has a `why`); to change a company, write a dated patch in `pipeline/patches/`.
Side-by-side test: `data/shadow/{old,new}-2026-12-18.json` freeze both methods' calls; `scripts/shadow_score.py` scores them
weekly into `data/shadow-score.json`. Review mid-January 2027.

## Dashboard health score (Snapshot, Dec 18 2026)
One live 0-10 number at the top of the Snapshot (S key, phone strip, and on the desktop Snapshot button), computed in
`pipeline/snapshot.html` (`window.HEALTH()`) from five parts: data current 15%, inputs on our calls 30% (written peak basis, no
open medium/high consistency flag), calls surviving the ±30% peak / +1 yr / ±10 pt odds band 20%, forecast skill vs the market
25% (Brier from `data/calibration.json`, shrunk to 5 below 30 events), blind audit 10% (`data/audit.json` = {asof, n, errors};
absent = provisional). Bands: 8+ reliable, 6-8 usable with checks, 4-6 screening only, <4 do not rely. Stored with each weekly
snapshot so the Snapshot shows the change since last week.

## Odds framework (Dec 18 2026)
Probability of approval for every not-yet-approved lead and judged program comes from `data/odds-framework.json` via
`scripts/odds_framework.py` (run in weekly.py and daily.py before the build):
`pos = odds⁻¹( base odds × structural × Π evidence LR )`, clamped to 1-97%, LR product clamped to [0.1, 20].
- **Base:** transitions still ahead from the CURRENT stage for the therapy area (BIO/Informa/QLS 2011-2020, Fig. 2).
  Stages: preclinical (×0.6 assumed), p1, p12 (half of Ph1→2), p2, p23 (half of Ph2→3), p3, filed. Approved leads are
  outside it: launch odds (pos_comm) stay judged with `pos_comm_why`.
- **Structural (automatic):** modality (Fig. 10b) and rare disease <200K prevalence, non-oncology (Fig. 8b), each
  (odds ratio)^0.5, clamped (modality 0.75-1.33, rare 1.0-1.5).
- **Evidence (per program, closed catalog in the file):** pivotal_positive 6, rct_replicated 2.5, same_molecule_ph3_elsewhere 2,
  mechanism_validated 1.8, rct_ph2_positive 1.7, biomarker_selected 1.6, regulator_agreed 1.3, single_arm_only 0.8,
  small_effect 0.7, high_placebo 0.8, prior_failure_same_drug 0.5, class_failure 0.5, safety_signal 0.6, surrogate_risk 0.8,
  novel_modality 0.8, cmc_risk 0.8, financing_risk 0.9. Each factor once; an `lr` override must stay in the factor's
  [lo, hi] and carry a `why`.
- **Shape:** `r.odds_ev = [{"f": "<factor>", "lr": <optional number>, "why": "<≤100 chars>", "src": "<URL>"}]`;
  optional `r.odds_stage_override` (preclinical|p1|p12|p2|p23|p3|filed) when the stage text is wrong or lagging;
  optional `r.pos_override_why` to keep a judged pos that differs from the framework (otherwise pos := pos_fw).
  Programs: the same keys on each `r.programs[]` entry (`p.odds_ev`, `p.stage`, `p.pos_override_why`).
  Outputs written: `r.pos_base` (all unapproved leads), `r.pos_fw`, `r.pos_chain`, `r.odds_errors`.
- **Check:** consistency 'odds' (medium on longs/shorts): no odds_ev, invalid evidence, or |pos − pos_fw| > 10 pts without
  `pos_override_why`. Calibration: `data/calibration.json` → `by_source` compares framework, judged pos, our event p and the
  market on the same registrational/regulatory events as they resolve (snapshot_expect freezes pf/pj).
- **Worked examples** (`pipeline/patches/2026-12-18_odds_examples.py`):
  - ANRO: Ph2 psychiatry base 14% · small molecule ×0.97 · rct_replicated ×2.5 (PAX-D + ALTO-207 Ph2a) · regulator_agreed ×1.3 · high_placebo ×0.9 = 31%.
  - VOR: Ph3 autoimmune base 61% · mAb ×1.30 · rare ×1.09 · same_molecule_ph3_elsewhere ×2 (China gMG Ph3, approved in China) = 82%.
  - AGEN: Ph3 oncology base 44% · mAb ×1.30 · single_arm_only ×0.8 · class_failure ×0.5 (CTLA-4 combos in MSS mCRC) = 29%.
- `python3 scripts/odds_framework.py --dry T1 T2` prints chains without writing.

### Odds framework refinements (Dec 18 2026, blind-audit round 5)
- **Cell therapy uplift** (BIO's only cell row is CAR-T): applied only to CAR-T / TCR / TIL programs in oncology (drug text:
  CAR-T, TCR, TIL, -leucel, -cabtagene). Other cell therapies (MSC, autologous regenerative, EBV-specific T cells, CAR-T in
  autoimmunity) are neutral.
- **Antibody vs protein**: 'Antibody & protein' uses the mAb row only when the drug text reads as an antibody (-mab and the
  2022+ stems -bart/-tug/-mig/-bant/-ment, mAb, antibody, bispecific, nanobody, IgG, anti-TARGET); fusion proteins,
  enzymes, -cept/-ase drugs, cytokines and peptides use the protein row.
- **Rare-disease uplift**: only when the lead's pool-table entry (data/indication-pools.json) is class rare/ultra, chronic,
  US prevalence < 200K and not a refractory/later-line subset. Acute yearly pools (bacteremia, transplant) never qualify.
  Programs without a pool key fall back to their own prevalence field.
- **Small-sample cells** (data/odds-framework.json `small_sample`): Filed-stage allergy (100% in the report on very few
  filings), urology and respiratory are shrunk toward the all-area rate, p = (n·p_area + k·p_all)/(n + k), k = 20; the n
  values are approximate and documented as an assumption.

## Sizing shorts after SMMT (Dec 20 2026)
Shorts are sized like longs, by what they lose if wrong, not by a flat haircut. In scen() (template.html) the success move b
that a short loses when the drug works gets the same doubt the longs apply to their upside, in the other direction:
b counts as b(1+b/4) (longs: b/(1+b/4)). In TOP20 (synth2.html) a sixth book test keeps out any short still waiting on an
efficacy or FDA event when the lead already has replicated efficacy (odds evidence pivotal_positive, rct_replicated or
same_molecule_ph3_elsewhere): the debate is then effect size, not whether the drug works. Valuation shorts on approved drugs
with no binary event left are unaffected. On Dec 20 this changed no position in the book; it keeps KOD, PCVX, XENE, IRON,
ANRO, RZLT and NBTX out of it.

## Weekly run, Dec 21 2026: gaps found and fixed
- **Prices.** Yahoo still refused this container and the nightly Massive job had not had its first scheduled run, so only 10 of 501 tickers
  were current. The `Nightly prices` workflow was started by hand (Actions, workflow_dispatch) and filled 486 of 500. `fetch_massive.py`
  now starts from where the store as a whole stops (5th percentile of last dates), not from XBI's last bar.
- **weekly.py never ran triage.py**, which writes `data/tier1-log.json` for the stale scan: the Dec 21 MLYS approval was not flagged.
  It now runs after the 8-K scan. Known gap: companies that only issue a press release (no 8-K, e.g. BCRX Dec 16) are still not caught.
- **pool_map.py**: a pool entry with a blank alias (`gastric_cldn_1l_all`, for `pool_key_fixed` only) matched every text and was written to
  ~200 programs, which removed their rare-disease odds uplift on the next odds run (it flipped SRRK's call). Blank aliases are skipped.
- **data/expect/precat.json** was read as a weekly snapshot by alpha.py, ecm_ledger.py and backtest_model.py; they now take dated files only.
- **Digest**: post-mortem rows without a label or price move no longer crash it; `--digest` compares calls with the last commit; raise sizes
  come from the prospectus (deal-history), not the 8-K parse.
- With an empty cache the run takes about 3 hours (NOLs, 13D/G, Form 4, overhang, deal drivers), not 25-40 minutes.

## Phone app updates itself (Dec 21 2026)
`scripts/build.py` stamps index.html and writes `version.json` (repo root). On a phone or Home Screen app the page fetches version.json on
opening and on coming back, and reloads when the site has a newer build. Always commit `version.json` together with `index.html`; if it is
left out nothing breaks, but phones keep the old page.

## Dec 28 2026 (PM review): event risk, overdue events, a lighter page, friends' email, outreach campaigns
- **Book rules (synth2.html TOP20):** (7) a long whose next dated event is a competitor's approval or readout stays out of the
  book until that event has passed and the inputs are reviewed (LEGN, Dec 22). Sizing: into a yes/no event within 6 months a
  position is cut so that being wrong costs at most 2.5% of NAV (long: the fall if it fails; short: b(1+b/4), the rise if it
  works). On Dec 28 this capped NTLA, ZLAB, VIR, INCY and eight other names; the next rebalance resizes held names by the usual
  2%-of-NAV rule. The rebalance's exit rule (rank in the full list) is unchanged, so rule 7 blocks entries only.
- **Overdue events:** `scripts/nc_sync.py` (weekly and daily, before the build) rewrites the 'Next:' line (r.nc) from the
  schedule when it names a date that has passed or an event marked done (GPCR showed Nov 15 posters as next). The consistency
  check adds `next_cat_due` (low: guided window closes within 7 days, no result) and `next_cat_none` (medium: a long/short with
  nothing dated ahead); the digest lists book names with an overdue or closing event. Expect many `next_cat_past` flags in the
  first January run: every 4Q26 / 2H26 row needs its outcome or new date.
- **Weekly run:** a step that times out is skipped and named in the digest (it used to stop the run). `fetch_nols.py` reuses
  data/nol.json for any company whose latest 10-K is the one already read (a fresh container no longer re-reads 350 10-Ks;
  `--full` forces it). `deal_drivers_auto.py` only recomputes deals still inside their 120-day window without a
  post-pricing release (`--full` rebuilds all).
- **Page size:** build.py ships JSON blocks over 8 KB and inline scripts over 20 KB raw-deflated and base64-encoded; pipeline/
  zboot.js (with fflate 0.8.2, pipeline/vendor, MIT) inflates a data block the first time code reads it and writes each script
  back in place while the page loads. 16.1 MB -> 6.1 MB, same text on every view. `build.py --raw` builds the old way;
  extract.py undoes the compression.
- **Friends:** "Copy for email" puts an HTML table (stock, price, past year, the bet, what happened, what is next, our view in
  plain words) on the clipboard for Gmail/Outlook, with the plain-text message as the fallback.
- **CFO outreach campaigns:** data/outreach-campaigns.json (scripts/plan_outreach_campaigns.py) lists campaigns with send and
  read dates and assigns companies and note variants; ECM › CFO outreach shows the timeline and accept rates per campaign and
  variant from the same Sent / Connected ticks (new ticks also store camp and var). Campaign 1 = the Dec 5-6 no-note batch;
  campaign 2 = 80 CFOs not yet contacted, alternating note A (specific congratulations) and B (plain), send Jan 5-9 2027.
- **Password pages (Dec 28 2026, later):** Friends' portfolios and ECM › CFO outreach share one gate (window.PWGATE, top of
  pipeline/outreach.html; password "friends", unlock once per browser session). It keeps them out of casual view only.
  The phone view has a Friends button that opens the full dashboard on that page.
- **Search:** the title-bar search is a styled suggestion list (ticker, then company, then drug or indication; call, cap and
  area on each row; arrows, Enter, Esc; recent picks and top ideas when empty), replacing the browser's datalist.
- **First-principles review (Dec 28 2026, after "why zero edge on Candel?"):** (1) `r.dev_left = 'filing'` (with
  `dev_left_why`) charges filing preparation ($30M/yr, `r.dev_annual` to change) instead of a running Phase 3 (~$180M/yr) for
  leads whose pivotal program has read out; set for CADL, SLS, SPRB, RGNX, ABVX, ANNX, IRON, CLDX, GUTS
  (pipeline/patches/2026-12-28_first_principles.py). Set it on any new name whose last pivotal trial reads out. (2) calibrate.py
  weighs our view against the market's on the same resolved events (it compared 26 of ours with 21 of the market's): w 0.497 ->
  0.524. (3) CADL odds re-judged 18% -> 35% with the reasoning in the patch. Audit to repeat each month: judged overrides that
  sit within 5 pts of the price-implied odds after a 30%+ move, and names whose price is above our success value despite a
  positive pivotal (peak sizing).
- **Friends email table:** Ticker · Market cap · Past year · The bet, and the data behind it (stories[t].line / external[t].line
  in data/friends.json, one substantiated sentence) · What is next · Price · Our view.
- **Review queue (Today > Review queue, pipeline/review.html, Dec 28 2026):** every covered name scored for need of the owner's
  eyes: never reviewed or 4+ weeks since review (rotation), changed since the owner agreed (call, our odds +/-5 pts, expected
  return +/-15 pts), new 8-Ks since then, open medium/high data flags, overdue event, a market gap with no written reason, and a
  place in the book or Top-20. Keys j/k, a (agree), f (flag + note, Enter), o (open card), s (skip). Reviews are saved in the
  artifact database at data/team/review/<ticker> {t, status ok|flag|answered, note, at, call, p, er, reply, replied}; outside
  the published page they stay in the browser. The weekly scheduled task (steps 5a-5c, updated Dec 28 2026) answers open flags, writes why_mkt lines and runs the blind check.
  Section 3 shows the weekly independent check: scripts/audit_sample.py (in weekly.py) draws 20 names (half the book, alternating,
  plus a random draw) into data/audit-sample.json; the run rebuilds each blind and records agrees / disagrees / error found.

## Dec 30 2026: interactive-session model changes are now in the build
Until 12/30/26 the Dec 29 and 12/30 model changes (unified valuation model, investability verdict, region/timing rules, date format, ticker links, odds and stage fixes, no free stop option, trial-size cost, lead-asset rows) were applied to the published artifact only, so the 7:13 am daily publish replaced them with the repo build.
- Engine changes are now in pipeline/template.html, v3.html and synth2.html.
- Data-level changes are a runtime overlay, pipeline/overlay_v18.html, appended last by scripts/build.py. It is idempotent per page load (odds multipliers skip a name whose odds chain already carries the factor). Move items into data/ patches as they settle.
- Changelog for the PM: changelog/2026-12-29.md in the artifact (tenth to twelfth updates).
