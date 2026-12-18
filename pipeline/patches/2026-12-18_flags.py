"""Dec 18 2026: resolve the medium consistency flags left after audit round 1. Every value below was read from the company's
latest 10-Q/10-K balance sheet (Sep 30 2026) or the offering prospectus; waivers for flags that were checker gaps are in
data/consistency-ok.json with their reason.
- KURA debt $55M -> $9.8M: current portion $8.5M + long-term $1.3M (10-Q Sep 30 2026); the old figure was stale.
- VSTM cash $172.8M -> $407.5M: Sep 30 balance + $234.7M net from the Oct 14 offering (424B5), which the share count already
  includes; debt $76.5M -> $120.7M: long-term debt $113.0M + secured debt current $6.4M + vendor financing $1.25M (10-Q).
- ZBIO cash $647.1M -> $708.9M: adds $61.8M long-term investments (marketable securities) on the Sep 30 balance sheet.
- RIGL cash $99.3M -> $120.8M: adds $21.4M non-current available-for-sale securities (10-Q).
- HRMY cash $466.6M -> $1,051.6M: cash $647.1M + short-term $124.0M + long-term investments (10-Q Sep 30 2026); the stored
  figure was a year old.
- IAM: IPO Oct 2026 at $16 (424B4). Cash $207.9M -> $387.0M (Sep 30 $252.0M + $135M net IPO); shares 23.6M -> 48.93M (10-Q
  cover Nov 16, after the IPO); debt $5.2M -> $0: the $66.5M convertible notes converted into common at the IPO (424B4).
- GPCR: ads_ratio 3 (one ADS = three ordinary shares), so the SEC ordinary-share count compares like for like.
- GERN launch odds judged 0.55: RYTELO guided $220-240M for 2026 and grows slowly; the $450M peak needs LR-MDS share gains
  and ex-US, with the myelofibrosis Phase 3 stopped (Oct 28).
- KOD: Dec 17 offering ($413.8M net, 3.48M shares at $126, 424B5) added to cash and shares.
- INVA lead peak $500M -> $350M (IST products only; the GSK royalties are a separate stream) and launch odds 0.8.
- IAM pitch: cash and cap restated after the IPO.
- Text: CORT val_note and RZLT val_note no longer quote superseded peaks; ATYR/CABA/GUTS pitches drop market-cap figures
  that went stale with reverse splits and offerings; RZLT th_miss uses the live peak."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p))
for r in D:
    t = r["ticker"]; inp = r.setdefault("inputs", {}) if isinstance(r.get("inputs"), dict) or r.get("inputs") is None else r["inputs"]
    if t == "KURA": r["debt"] = 9.833e6; r["debt_note"] = "Current $8.5M + long-term $1.3M (10-Q Sep 30 2026)"
    if t == "VSTM":
        r["cash"] = 407.5e6; r["cash_note"] = "Sep 30 2026 $172.8M + $234.7M net Oct 14 offering (424B5)"
        r["debt"] = 120.7e6; r["debt_note"] = "Long-term debt $113.0M + secured current $6.4M + vendor financing $1.25M (10-Q Sep 30 2026)"
    if t == "ZBIO": r["cash"] = 708.87e6; r["cash_note"] = "Cash $177.8M + short-term $407.5M + long-term investments $61.8M (10-Q Sep 30 2026)"
    if t == "RIGL": r["cash"] = 120.76e6; r["cash_note"] = "Cash and short-term $99.4M + non-current AFS securities $21.4M (10-Q Sep 30 2026)"
    if t == "HRMY": r["cash"] = 1051.605e6; r["cash_note"] = "Cash $647.1M + short-term $124.0M + long-term investments (10-Q Sep 30 2026)"
    if t == "IAM":
        r["cash"] = 387.034e6; r["cash_note"] = "Sep 30 2026 $252.0M + $135M net IPO proceeds (424B4)"
        r["debt"] = 0.0; r["debt_note"] = "$66.5M convertible notes converted to common at the Oct 2026 IPO (424B4)"
        if isinstance(r.get("inputs"), dict): r["inputs"]["fd_shares_m"] = 48.9339
        if r.get("price"): r["mc"] = r["price"] * 48.9339e6
    if t == "GPCR": r["ads_ratio"] = 3
    if t == "KOD":
        # Dec 17 2026 underwritten offering: 3,478,261 shares at $126, $413.8M net (424B5); cash and shares on the same date
        r["cash"] = 157.7e6 + 413.8e6; r["cash_note"] = "Sep 30 2026 $88.7M + ~$69M ATM after it + $413.8M net Dec 17 offering (424B5)"
        if isinstance(r.get("inputs"), dict):
            r["inputs"]["fd_shares_m"] = round(71.8738 + 3.478261, 4); r["inputs"]["date"] = "2026-12-18"
            if r.get("price"): r["mc"] = r["price"] * r["inputs"]["fd_shares_m"] * 1e6
        r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
        r["inputs_reviewed"] = "2026-12-18"
    if t == "INVA":
        # the GSK royalties are valued as their own marketed stream (patch 2026-12-18_wholeco), so the lead is the IST hospital
        # anti-infectives business only; the old $500M peak included the royalties (double count)
        r["peak_sales"] = 350e6
        r["peak_basis"] = "IST hospital anti-infectives only (~$173M run-rate, +45%): Xacduro/Zevtera ramp to ~$350M; GSK royalties valued separately"
        r["pos_comm"] = 0.8
        r["pos_comm_why"] = "Four marketed hospital antibiotics/vasopressor growing ~45% y/y; guidance $150M+ for 2026 already met"
        r["inputs_reviewed"] = "2026-12-18"
    if t == "IAM":
        r["pitch"] = ("IAM1363 shows 36% systemic PR (19/53) and 41% intracranial PR (9/22) with 5.9% grade 3 TRAEs, but the field is "
                      "crowded (zongertinib, T-DXd, tucatinib). Cash after the Oct IPO covers about 40% of the market cap.")
    if t == "GERN":
        r["pos_comm"] = 0.55
        r["pos_comm_why"] = "RYTELO guided $220-240M for 2026, slow growth; $450M peak needs LR-MDS share and ex-US, MF Phase 3 stopped Oct 28"
    if t == "CORT":
        r["val_note"] = ("The lead is Lifyorli (relacorilant, approved in platinum-resistant ovarian cancer). Added the existing Cushing's business "
                         "(2026 revenue guide $900M-1B) and relacorilant in Cushing's (PDUFA Mar 17 2027). Lifyorli alone is valued at its own "
                         "ovarian-cancer peak, not the whole franchise.")
    if t == "RZLT":
        r["val_note"] = ("PoS 65% blends tumor HI at ~88% (full upLIFT analysis 14/16, p<0.0001) and congenital HI at ~40% (FDA invited a BLA "
                         "but sunRIZE missed); the peak covers both: ~150 tumor-HI patients a year plus congenital HI, at ~$350k.")
    if t == "ATYR":
        r["pitch"] = ("Ph3 EFZO-FIT missed (p=0.33); the new FVC-primary Ph3 rests on a 44-patient post-hoc subgroup and depends on a licensee. "
                      "After the 1-for-40 reverse split the company trades below its cash.")
    if t == "CABA":
        r["pitch"] = ("The market ascribes less than cash to a CAR-T with durable drug-free myositis responses (5/6 at 16 wks, all maintained); "
                      "topline 2H27, BLA 1Q28, but runway is only ~7 quarters.")
    if t == "GUTS":
        r["pitch"] = ("Pivotal 6-month win (n=308, p=0.0023, no device SAEs); De Novo filing late Q4. Runway reaches only Q2 2027 and the "
                      "company trades near its cash after a 1-for-12 reverse split, so a raise likely accompanies 12-month data.")
    if t in ("VSTM", "ZBIO", "RIGL", "HRMY", "IAM", "KURA"):
        if r.get("cash") and r.get("mc"): r["cash_pct_mc"] = round(r["cash"] / r["mc"], 4)
        if r.get("ev") is not None and r.get("mc"): r["ev"] = r["mc"] + (r.get("debt") or 0) - (r.get("cash") or 0)
        r["inputs_reviewed"] = max(str(r.get("inputs_reviewed") or ""), "2026-12-18")
json.dump(D, open(p, "w"), ensure_ascii=False)
tp = root / "data/theses.json"; T = json.load(open(tp))
if "RZLT" in T["theses"]:
    T["theses"]["RZLT"]["th_miss"] = ("At {cap} the price exceeds what success in a small market (tumor plus congenital HI) "
                                      "would be worth; we use {ours} odds. upLIFT is fully positive (14 of 16, p<0.0001), but the indication is small.")
    json.dump(T, open(tp, "w"), ensure_ascii=False, indent=1)
print("flags patch applied")
