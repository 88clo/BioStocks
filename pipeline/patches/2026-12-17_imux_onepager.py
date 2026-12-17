"""Management one-pager text written before an event that has since happened (Dec 17 2026).
The one-pager's 'Our suggestion' / 'Suggested asks' / 'data to highlight' come from data/kd2-data.json (suggestion, why, datum,
metric, ...) and data.json value_driver ('Make the case for: ...'). These were written before the readout or decision and still
told management to act 'before the topline' / 'ahead of the PDUFA'. Rewritten for the situation now; sources are the filings or
releases already cited in each name's catalyst schedule.

IMUX: both ENSURE Ph3s (relapsing MS) failed Dec 8 2026; strategic review; ~$132M cash vs ~$32M liabilities at Sep 30;
  PROTECT-MS (progressive MS) under review; IMU-856 offered for strategic alternatives; 19.99% stake in Gliomic.
  Source: 8-K Ex.99.1 Dec 8 2026 https://www.sec.gov/Archives/edgar/data/1280776/000119380526001583/e665951_ex99-1.htm and the Q3 2026 10-Q.
SMMT: FDA rejected the ivonescimab BLA (EGFRm post-TKI NSCLC), Nov 14 2026 PDUFA (Fierce / BioSpace Nov 16).
COGT: bezuclastinib approved in GIST (Ekitna + sunitinib, after imatinib) Nov 24 2026 (Fierce Pharma Nov 24); NonAdvSM PDUFA Dec 30.
PYPD: D-PLEX100 approved Nov 24 2026 as Bacfenssi (colorectal surgery); Azurity launches early 2027 (company release).
RZLT: upLIFT (tumor HI) full primary: 14 of 16 responders (88%), Dec 16 2026 (8-K Ex.99.1 Dec 16).
SLGL: patidegib Gorlin Ph3 met its primary: 53% fewer new facial BCCs (p=0.0135), key secondary missed; NDA Q2 2027 (release Nov 30).
ZURA: TibuSHIELD Ph2 in HS missed its primary and key secondary endpoints, Nov 9 2026 (8-K Ex.99.1 Nov 9).
ACRS: bosakitug ADMIRATION Ph2 in atopic dermatitis failed, Nov 16 2026 (8-K Ex.99.1 Nov 16).
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
kp = root / "data" / "kd2-data.json"; dp = root / "data" / "data.json"
K = json.loads(kp.read_text(encoding="utf-8")); D = json.loads(dp.read_text(encoding="utf-8"))
R = {r["ticker"]: r for r in D}
KD = {
 "IMUX": dict(kind="financial", type="data",
   datum="Sep 30 2026: ~$132M cash against ~$32M of liabilities. Both ENSURE Ph3s failed Dec 8; a strategic review is under way, PROTECT-MS (progressive MS) is under review, IMU-856 is offered for strategic alternatives, and Immunic holds 19.99% of Gliomic.",
   metric="Net cash ~$100M at Sep 30", direction="good",
   why_underappreciated="The market cap is about a third of net cash; the debate is how much the wind-down and the review consume.",
   source="https://www.sec.gov/Archives/edgar/data/1280776/000119380526001583/e665951_ex99-1.htm",
   suggestion="Disclose year-end cash, the wind-down cost and the strategic-review timeline, and say whether returning capital is an option alongside a reverse merger or a new asset.",
   why="Below net cash, the value is what the review leaves for holders."),
 "SMMT": dict(type="action", suggestion="After the Nov 14 CRL, set out the resubmission path: what HARMONi-3 must show on overall survival, when it reads out, and the cash needed to get there.",
   why="FDA wants a significant OS benefit, so HARMONi-3 now decides the US case."),
 "COGT": dict(type="data", suggestion="Now that GIST is approved (Nov 24), report Ekitna starts and the liver-monitoring terms in the label, and keep the Dec 30 NonAdvSM PDUFA on track.",
   why="Launch uptake and the label's hepatic language set the commercial case against Ayvakit."),
 "PYPD": dict(type="data", suggestion="Report pro forma cash including the Azurity payments and the royalty and sales-milestone terms now that Bacfenssi is approved (Nov 24); avoid raising equity into the launch.",
   why="$30M of partner cash may not be in the $11M cash figure."),
 "RZLT": dict(type="action", suggestion="With upLIFT positive (14 of 16 responders), confirm with FDA that a single-arm n=16 supports a tumor-HI BLA, and disclose the pre-BLA meeting and BLA timing.",
   why="FDA acceptance of a 16-patient single-arm package is unconfirmed."),
 "SLGL": dict(type="action", suggestion="With the Gorlin Ph3 positive (−53% new facial BCCs, p=0.0135), explain the missed key secondary and open patidegib partnering before the Q2 2027 NDA.",
   why="Patidegib is unpartnered, and the secondary miss frames the label debate."),
 "ZURA": dict(type="action", suggestion="After TibuSHIELD missed in HS (Nov 9), state whether systemic sclerosis and PMR still justify the spend, or return cash.",
   why="With the lead indication failed, the remaining programs are options against the cash."),
 "ACRS": dict(type="action", suggestion="After bosakitug failed in atopic dermatitis (Nov 16), focus spend on modzatinib in lichen planus and ATI-052, and say whether bosakitug continues at all.",
   why="Cash runs to 1H29; the value now rests on the remaining programs."),
}
VD = {
 "SMMT": "A PD-1×VEGF bispecific that beat a PD-1+chemo regimen on OS (HR 0.66) in China; the US BLA got a CRL (Nov 14), so HARMONi-3 decides it.",
 "COGT": "Selective KIT inhibitor with 3 positive Ph3s, approved in GIST (Nov 24) — chasing Sanofi's (ex-Blueprint) entrenched Ayvakit; NonAdvSM PDUFA Dec 30.",
 "PYPD": "A local antibiotic depot that prevents surgical-site infections (SHIELD II positive), approved Nov 24 as Bacfenssi; Azurity launches early 2027.",
 "RZLT": "After its congenital-HI Ph3 failed, ersodetug pivoted to tumor-related hyperinsulinism: upLIFT met its primary (14 of 16 responders, Dec 16) — a small, single-arm BLA.",
 "SLGL": "A topical gel that cut new basal-cell cancers 53% in Gorlin syndrome (Ph3 met its primary Nov 30); NDA Q2 2027 in a niche orphan market.",
 "ZURA": "A dual IL-17/BAFF antibody: TibuSHIELD failed in HS (Nov 9); the systemic sclerosis Ph2 (1H27) and PMR are what is left.",
 "ACRS": "Bosakitug (anti-TSLP) failed its ADMIRATION Ph2 in atopic dermatitis (Nov 16); value now rests on modzatinib (lichen planus Ph2b) and ATI-052.",
}
for t, f in KD.items(): K[t].update(f)
for t, v in VD.items(): R[t]["value_driver"] = v
kp.write_text(json.dumps(K, indent=1, ensure_ascii=False), encoding="utf-8")
dp.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("one-pager text updated:", ", ".join(KD))
