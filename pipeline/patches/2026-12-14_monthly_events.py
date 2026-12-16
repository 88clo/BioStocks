"""December 2026 monthly event check (run Dec 14 2026): readouts, FDA actions, financings and read-through since ~Nov 15
for the Book, the top 40 longs, the top ~30 shorts and every stale-scan flag (80 names), plus re-judgement of the inputs
flagged inp_review in the top 30 of each ranking. Each change carries its reason in val_note; news and sources per name
are in EV below and in pipeline/logs/events_2026-12-14.md.
Owner-run checks: IAM's proposed IPO cash add was dropped (the share count already looks post-IPO; unverified);
CTY adds the $181.5M IPO net (the shares already include it); ALEC adds the Oct offering net of the Spur payment only.
Usage: python3 pipeline/patches/2026-12-14_monthly_events.py [data/data.json]"""
import json, sys, re
path = sys.argv[1] if len(sys.argv) > 1 else 'data/data.json'
TODAY = '2026-12-14'
EV = json.loads(r'''{
"ACHV": {
"news": "No material news since Nov 15 found. The NDA resubmission (Adare as manufacturer) is still guided for 4Q26, with no announcement found as of Dec 14. Context: on Nov 9 2026 the company renamed itself AchieveRx, The Quit Company, changed its ticker from ACHV to QUIT, and hired commercial leaders from Verona's Ohtuvayre launch.",
"sources": [
"https://www.fiercepharma.com/marketing/achieverx-stubs-out-old-identity-ahead-smoking-cessation-launch",
"https://scr.zacks.com/news/news-details/2026/ACHV-Looking-Ahead-to-Resubmission-article/default.aspx"
],
"changes": {
"eff_short_append": "Company renamed AchieveRx (Nasdaq: QUIT) on Nov 9 2026; resubmission still guided 4Q26."
}
},
"MLYS": {
"news": "No material news since Nov 15: only inducement grants on Dec 2. The lorundrostat PDUFA of Dec 22 2026 stands, and no AdCom or extension has been reported.",
"sources": [
"https://ir.mineralystx.com/news-events/press-releases"
],
"changes": {}
},
"UPB": {
"news": "No material news since Nov 15: only investor-conference participation on Nov 24. Ph3 starts in severe asthma and CRSwNP are still planned for Q1 2027.",
"sources": [
"https://investors.upstreambio.com/news-events/news-releases",
"https://www.biospace.com/press-releases/upstream-bio-reports-third-quarter-2026-financial-results-and-highlights-continued-progress"
],
"changes": {
"pos": 0.38,
"peak_sales": 1200000000,
"yrs_appr": 5,
"val_note": "The TSLP pathway is validated by Tezspire, and VALIANT cut exacerbations by 56%, in line with tezepelumab's Ph3, so 38% odds are fair for a Ph2 asset that still needs Ph3s and funding beyond its cash runway through 2027. Peak $1.2B is roughly 50K patients at ~$25K net, as a later TSLP entrant whose edge is dosing every 3-6 months. Approval is about 5 years out: Ph3 starts in Q1 2027, the exacerbation trials run 52 weeks, and readout comes around 2029-30.",
"rejudged": true
}
},
"NTLA": {
"news": "No material news since Nov 15: only inducement grants on Dec 1/4. The lonvo-z PDUFA of Mar 10 2027 (priority review) stands.",
"sources": [
"https://www.biopharmawatch.com/news/NTLA/intellia-therapeutics-reports-inducement-grants-nasdaq-listing-rule-5635-c-20261204"
],
"changes": {
"resolved_catalysts": [
"Lonvo-z BLA completion: done (accepted, priority review, PDUFA Mar 10 2027)"
]
}
},
"IMNM": {
"news": "No varegacestat news; the PDUFA in Apr 2027 stands. Dec 2 2026: first patient dosed with IM-1340, a TOP1-payload ADC and the company's third clinical ADC. IM-1021 (ROR1 ADC) Ph1 poster at ASH on Dec 14 (abstract ORR 53% in B-NHL).",
"sources": [
"https://finviz.com/news/429055/immunome-announces-first-patient-dosed-in-phase-1-trial-evaluating-im-1340-a-potential-first-in-class-adc-in-patients-with-advanced-solid-tumors",
"https://biospace.com/press-releases/immunome-to-present-initial-first-in-human-clinical-data-for-im-1021-in-advanced-b-cell-lymphomas-at-ash-2026"
],
"changes": {
"peak_sales": 650000000,
"val_note": "Peak cut to $650M on first principles; this was not prompted by news. Desmoid tumors affect about 1,000-1,600 new US patients a year, and only a few thousand patients a year need systemic therapy. Varegacestat is the second gamma-secretase inhibitor after nirogacestat (Ogsiveo, which sold about $170M in 2024), so even a 40-50% class share at ~$300K a year is a few hundred million US dollars plus ex-US. $1.95B would require more patients on treatment than the disease supplies. Approval odds stay 92% given the RINGSIDE result (HR 0.16)."
}
},
"RGNX": {
"news": "No sura-vec ATMOSPHERE/ASCENT pivotal topline or RGX-202 pre-BLA outcome was found as of Dec 14, though both remain guided for 4Q26. Several analysts cut price targets in early Nov after the Q3 report (Nov 5). The search budget ran out before this could be fully confirmed.",
"sources": [
"https://finviz.com/news/416751/regenxbio-reports-third-quarter-2026-financial-results-and-operational-highlights",
"https://www.tipranks.com/news/topic/rgnx"
],
"changes": {}
},
"OCUL": {
"news": "Dec 8-9 2026: the FDA granted Fast Track to AXPAXLI in wet AMD, and Ocular began a rolling 505(b)(2) NDA that it says will continue into 2027. The full NDA submission therefore slips from 4Q26. SOL-R interim 52-wk safety data will support the filing.",
"sources": [
"https://glance.eyesoneyecare.com/stories/2026-12-09/fda-grants-fast-track-to-axpaxli-as-rolling-nda-begins",
"https://eyewire.news/news/fda-grants-fast-track-designation-to-axpaxli-for-wet-amd-ocular-therapeutix-initiates-nda-submission"
],
"changes": {
"catalyst": "AXPAXLI rolling NDA completion (into 2027; timing not guided), then FDA acceptance",
"cat_date": "2027-06-30",
"resolved_catalysts": [
"AXPAXLI NDA: rolling submission started Dec 2026 with Fast Track; not completed in 4Q26"
],
"eff_short_append": "Dec 2026: Fast Track granted; rolling NDA begun, completion in 2027."
}
},
"XENE": {
"news": "Dec 1 2026: the FDA accepted the azetukalner NDA for focal seizures under standard review, with a PDUFA of Sep 17 2027. Dec 4: new focal-seizure data at AES 2026. X-NOVA2 (MDD) topline is now guided for Q1 2027, not Dec 2026; Q3 coverage also noted a psychiatry safety pause.",
"sources": [
"https://www.neurologylive.com/view/fda-accepts-azetukalner-nda-for-focal-seizures-sets-2027-date",
"https://finviz.com/news/428771/xenon-announces-fda-acceptance-of-new-drug-application-for-azetukalner-as-a-treatment-for-focal-seizures"
],
"changes": {
"catalyst": "X-NOVA2 MDD topline 1Q27; azetukalner FOS PDUFA Sep 17, 2027",
"cat_date": "2027-03-31",
"resolved_catalysts": [
"NDA acceptance: accepted Dec 1 2026, standard review, PDUFA Sep 17 2027",
"AES Dec 4-8: additional focal-seizure data presented"
]
}
},
"GPCR": {
"news": "Searches found no 4Q26 aleniglipron toplines (44-wk body composition, 30-wk T2D, SWITCH) after Nov 15; they remain guided for 4Q26. Coverage is limited because the search budget ran out.",
"sources": [],
"changes": {}
},
"AGIO": {
"news": "No regulatory news: the mitapivat SCD PDUFA of Feb 1 2027 (extended for REMS review) stands, and labeling/REMS is still open. At ASH (Dec 12-15), RISE UP open-label extension data showed 62.7% Hb response on continued mitapivat, and 39.7% of prior non-responders became responders; the extension was post hoc and open-label.",
"sources": [
"https://www.pharmacytimes.com/view/mitapivat-sustains-hemoglobin-gains-in-sickle-cell-disease",
"https://pharmacally.com/?p=27568"
],
"changes": {}
},
"APMD": {
"news": "Nov 16 2026: Q3 report. The AD109 (Oxnimbi) PDUFA of Feb 28 2027 is reconfirmed, and cash of $351.8M is guided to fund the launch and operations into Q2 2028. No other news.",
"sources": [
"https://finviz.com/news/423114/apnimed-reports-third-quarter-2026-financial-results-and-provides-corporate-update"
],
"changes": {
"val_note": "Peak $500M, 80% odds: the published effect is modest in absolute terms (-4 AHI events/h vs placebo), and 21% stopped for side effects, so a pill reaches perhaps 150K US patients at ~$3K net, plus ex-US. Two positive Ph3s keep approval likely. Cash of $352M is guided into Q2 2028, so launch financing is less pressing than assumed."
}
},
"ABVX": {
"news": "Nov 24 2026: Abivax reiterated that it will submit the obefazimod UC NDA by year-end 2026 and held investor fireside chats in early Dec. No submission announcement had been found as of Dec 14, and no M&A news was found in the window.",
"sources": [
"https://finviz.com/news/427111/abivax-announces-additional-investor-fireside-chat-as-obefazimod-advances-toward-nda-submission"
],
"changes": {}
},
"AVTX": {
"news": "Dec 1 2026: Avalo added a Ph2 study of abdakibart in CPPD disease, starting 1H27. It cited progress on HS Ph3 planning but disclosed no FDA end-of-Ph2 feedback and no Ph3 start date. Cash runway is into 2029, through HS Ph3 topline.",
"sources": [
"https://finviz.com/news/428326/avalo-therapeutics-expands-abdakibart-development-program-with-new-phase-2-study-in-calcium-pyrophosphate-deposition-cppd-disease"
],
"changes": {
"eff_short_append": "Dec 2026: CPPD Ph2 added (start 1H27); cash runway into 2029 through HS Ph3 topline."
}
},
"AKBA": {
"news": "Nov 12/16 2026: Akebia closed a term loan of up to $140M from Symbiotic Capital ($60M funded, used to repay the $55M BlackRock loan; 60-month interest-only at the greater of Prime+4.5% and 11.5%). Nov 17: new Vafseo patent running to 2043. Background from Q3 (Nov 5): Vafseo revenue was $14.8M with ~11,500 patients on therapy, and management expects post-TDAPA annual therapy cost of only ~$1,000-1,500 per patient from Jan 1 2027.",
"sources": [
"https://finviz.com/news/423076/akebia-enters-into-term-loan-facility-with-symbiotic-capital-worth-up-to-140-million",
"https://finviz.com/news/417232/akebia-misses-as-vafseo-destocking-and-a-sharply-lower-post-tdapa-price-overshadow-its-best-clinical-evidence-yet",
"https://finviz.com/news/424276/akebia-therapeutics-vafseo-vadadustat-granted-additional-patent"
],
"changes": {
"peak_sales": 100000000,
"cash_add_usd": 5000000,
"resolved_catalysts": [
"2027 refinancing: done Nov 2026, $60M Symbiotic term loan (up to $140M) replacing $55M BlackRock debt; debt up ~$5M, maturity ~2031"
],
"val_note": "Peak cut to $100M: after TDAPA ends on Dec 31 2026, management expects only ~$1,000-1,500 a year per patient, so even ~80K dialysis patients (several times today's 11,500) yield about $100M. The refinancing removes the 2027 maturity risk but adds ~$5M of debt at 11.5%+.",
"debt_add_usd": 5000000.0
}
},
"PHAT": {
"news": "Nov 30 2026: the Ph2 pHalcon-EoE-201 trial (n=95) was positive. Histologic response was 37.5% vs 6.8% placebo (p=0.0005), and dysphagia days fell ~60% (p<0.0001), while EREFS was not significant. Phathom will request an End-of-Ph2 meeting for a Ph3. No outcome was found for the exclusivity docket.",
"sources": [
"https://finviz.com/news/427760/phathom-pharmaceuticals-announces-positive-phase-2-topline-results-showing-voquezna-vonoprazan-met-both-primary-and-key-secondary-endpoints-in-adults-with-eosinophilic-esophagitis-eoe",
"https://www.globenewswire.com/news-release/2026/11/30/3411811/0/en/PHAT.html"
],
"changes": {
"catalyst": "VOQUEZNA EoE End-of-Phase 2 FDA meeting and Ph3 design (24-wk OLE data first); FDA exclusivity determination",
"cat_date": "2027-06-30",
"resolved_catalysts": [
"EoE Ph2 pHalcon-EoE-201 topline: positive Nov 30 2026 (histologic response 37.5% vs 6.8%; dysphagia days -60%)"
],
"eff_short_append": "EoE Ph2 (Nov 30 2026): histologic response 37.5% vs 6.8% pbo, dysphagia days -60%; EREFS not significant."
}
},
"SNDX": {
"news": "Dec 1 2026: Syndax released an indirect comparison claiming a higher response rate for Revuforj than Komzifti in r/r NPM1m AML. Dec 13-14: BEAT AML final, SAVE (all-oral) and the 0708 chemo-combo frontline data were presented at ASH, with an investor event on Dec 14; the outcome figures could not be retrieved. Background: Q3 Revuforj revenue was $60.7M (+90% y/y, +11% q/q), the axatilimab IPF Ph2 failed, the stock fell ~27% on Nov 4, and a new CFO started.",
"sources": [
"https://biospace.com/press-releases/syndax-reports-third-quarter-2026-financial-results-and-provides-business-update",
"https://www.biopharmawatch.com/news/SNDX/syndax-ash-2026-abstracts-revumenib-axatilimab",
"https://finviz.com/news/415477/syndax-highlights-acceptance-of-19-revuforj-revumenib-and-niktimvo-axatilimab-csfr-abstracts-including-7-for-oral-presentation-at-ash-2026"
],
"changes": {
"pos_comm": 0.6,
"catalyst": "Axatilimab + ruxolitinib Ph2 topline (cGVHD) 1Q27; revumenib frontline registrational path",
"cat_date": "2027-03-31",
"resolved_catalysts": [
"Revumenib frontline data (BEAT AML final, SAVE, chemo combo): presented at ASH Dec 13-14 2026 (efficacy figures not verified)",
"Axatilimab IPF Ph2: missed primary endpoint (Oct 2026), IPF dropped"
],
"val_note": "Revuforj runs at ~$240M a year in r/r acute leukemia and is still growing ~10% a quarter. That market alone supports roughly $400-500M; reaching $1.3B needs frontline NPM1m/KMT2Ar approval (~2029+) while splitting the class with ziftomenib and, later, bleximenib. Launch odds of 60% to reach the $1.3B peak reflect that; the earlier 75% leaned on recent growth more than on the frontline timeline and competition.",
"rejudged": true
}
},
"ALLO": {
"news": "No material news since Nov 15. At ASH (Dec 12-13) Allogene held access-focused events (a physician survey and the ALPHA3 design via Natera) but released no new cema-cel data. The next ALPHA3 update is guided for mid-2027 and enrollment completion for YE2027; cash runway is into 2029.",
"sources": [
"https://finviz.com/news/425722/allogene-therapeutics-to-host-events-at-american-society-of-hematology-annual-meeting-2026-highlighting-the-potential-of-allogeneic-car-t-to-expand-patient-access",
"https://biospace.com/press-releases/allogene-therapeutics-reports-third-quarter-2026-financial-results-and-business-update"
],
"changes": {
"resolved_catalysts": [
"ALLO-329 autoimmune PoC update: first RESOLUTION data presented at ACR Nov 9 2026"
]
}
},
"ALMS": {
"news": "Dec 9 2026: Alumis submitted the US NDA for envudeucitinib in moderate-to-severe plaque psoriasis and announced a strategic reorganization. It cut ~1/3 of its workforce, paused interferon-driven indications (CLE, Sjogren's), wound down the LUMUS SLE extension and shifted focus to A-005. Kaken plans a Japan NDA in FY2027, and EMA scientific advice was positive.",
"sources": [
"https://finviz.com/news/431962/alumis-announces-us-nda-submission-for-envudeucitinib-in-moderate-to-severe-plaque-psoriasis-and-strategic-reorganization"
],
"changes": {
"stage": "Filed",
"pos": 0.85,
"catalyst": "FDA acceptance of envudeucitinib NDA (~Feb 2027); PDUFA expected ~4Q27 (standard review, not yet assigned)",
"cat_date": "2027-02-28",
"resolved_catalysts": [
"Envudeucitinib psoriasis NDA submission: done Dec 2026"
],
"eff_short_append": "Dec 9 2026: NDA filed; reorganization cut ~1/3 of staff and paused CLE/Sjogren's.",
"val_note": "Approval odds 85%: the NDA is filed on two positive Ph3s that beat apremilast, in a class (TYK2) the FDA has already approved. The commercial question is separate and sits in the $800M peak: a late oral entrant behind deucravacitinib, zasocitinib and icotrokinra."
}
},
"NKTR": {
"news": "No news since Nov 15 was found; the search budget ran out before this could be confirmed. The company's Oct 1 2026 release said the ZENITH AA Ph3 is planned for early 2027 rather than December 2026, and a third ZENITH AD Ph3 has started.",
"sources": [
"https://seekingalpha.com/pr/20670879-update-nektar-therapeutics"
],
"changes": {
"catalyst": "Ph3 ZENITH alopecia areata trial start (early 2027); first Ph3 AD topline mid-2028",
"cat_date": "2027-03-31"
}
},
"SPRB": {
"news": "No BLA submission announcement had been found as of Dec 14; it is still guided for Q4/Dec 2026. Nov 9 2026: Spruce spun CRHX-101 (CAH) out into the subsidiary Adrenyx Biosciences.",
"sources": [
"https://finviz.com/news/384781/spruce-biosciences-announces-positive-pre-bla-meetings-with-fda-and-confirms-bla-submission-for-ta-ert-on-track-for-q4-2026"
],
"changes": {}
},
"LENZ": {
"news": "No material news since Nov 15. The CEO transition took effect Dec 1 as announced Oct 28: CFO Dan Chevallard became interim CEO. The consumer-marketing reorganization (2027 opex cut >50% to ~$70-75M) is under way. Q3 VIZZ sales were $2.6M (>38K paid scripts). No ex-US approvals found.",
"sources": [
"https://finviz.com/news/410683/lenz-therapeutics-reports-third-quarter-2026-financial-results-announces-strategic-consumer-marketing-focused-reorganization-and-ceo-succession",
"https://www.visionmonday.com/eyecare/article/lenz-therapeutics-reports-vizz-sales-growth-announces-ceo-transition-and-strategic-reorg/"
],
"changes": {
"resolved_catalysts": [
"Dec 1 2026: CEO transition done (Chevallard interim CEO, as planned)"
],
"val_note": "Peak $150M, launch odds 40%. VIZZ sold only $2.6M in Q3 2026 (~$10M run-rate) in a cash-pay, elective market where Vuity faded, and the company is now cutting opex in half. The old note's '$300M stays' was stale."
}
},
"PHAR": {
"news": "2026-11-30: Positive single-arm Ph2 of leniolisib in CVID with immune dysregulation (n=26, 24 wks): spleen volume down in 17/19, median IDDA score -50%, 5 discontinued for AEs. FDA/EMA discussions on a registrational Ph3 come next. The 'pediatric APDS PDUFA' entry is stale: FDA approved Joenja for ages 4-11 on Sep 11 2026, and the lower-dose (13-27kg) sNDA PDUFA is Jan 30 2027.",
"sources": [
"https://finviz.com/news/428052/pharming-reports-positive-phase-ii-topline-data-for-leniolisib-in-common-variable-immunodeficiency-cvid-with-immune-dysregulation",
"https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-treatment-children-aged-4-11-years-apds-rare-genetic-disorder-immune-system",
"https://www.healio.com/news/allergy-asthma/20260914/fda-approves-joenja-for-children-with-apds"
],
"changes": {
"resolved_catalysts": [
"Leniolisib pediatric APDS (ages 4-11): FDA approved Sep 11 2026 (stale 'Oct 24 PDUFA' item)",
"CVID Ph2 topline Nov 30 2026: positive (already reflected in the CVID program at 40%)"
]
}
},
"ZBIO": {
"news": "2026-12-01: Ph2 SunStone in SLE (n=190, 24 wks) MISSED its primary endpoint (BICLA). SRI-4 was 61% vs 48% (63% vs 42% in a biomarker subgroup), with no new safety signals; SLE strategy is under review. The IgG4-RD BLA is still under FDA review (PDUFA May 27 2027), and the EU MAA is under review.",
"sources": [
"https://www.clinicaltrialsarena.com/news/zenas-obexelimab-misses-primary-endpoint/",
"https://finviz.com/news/427749/zenas-biopharma-announces-topline-results-from-phase-2-sunstone-trial-of-obexelimab-in-systemic-lupus-erythematosus"
],
"changes": {
"catalyst": "Obexelimab IgG4-RD PDUFA 5/27/27",
"cat_date": "2027-05-27",
"resolved_catalysts": [
"SunStone SLE Ph2 topline (Dec 1 2026): primary BICLA endpoint missed; SRI-4 61% vs 48%"
],
"eff_short_append": "SLE: Ph2 SunStone missed BICLA primary (Dec 1 2026); SRI-4 61% vs 48%, so the SLE option is largely gone. IgG4-RD approval odds are unaffected (different disease, robust INDIGO data).",
"program_pos": {
"Obexelimab in SLE (Ph2)": 0.03
}
}
},
"VIR": {
"news": "2026-11-12: Priced an underwritten offering of 15.0M shares at $10.00 ($150M gross, closing ~Nov 16; 2.25M-share greenshoe, exercise not confirmed). The dashboard cash ($897.6M) and share count (169.4M) are pre-offering. No new HDV clinical news. Read-through: Mirum's brelovitug won its second Ph3 (AZURE-4, Nov 10, 59% weekly vs 0%), BLA 1H27 and launch by YE27. A Dec 2026 research investor event is focused on oncology.",
"sources": [
"https://finviz.com/news/422413/vir-biotechnology-announces-pricing-of-public-offering-of-common-stock",
"https://biospace.com/press-releases/vir-biotechnology-provides-corporate-update-and-reports-third-quarter-2026-financial-results",
"https://www.fiercebiotech.com/biotech/mirum-scores-again-hepatitis-d-phase-3-setting-stage-fda-run"
],
"changes": {
"cash_add_usd": 141000000,
"shares_add": 15000000,
"pos": 0.8,
"peak_sales": 1200000000,
"val_note": "Approval odds 80%: ECLIPSE 1 met every endpoint (44% vs 0% composite, 79% undetectable HDV RNA) with clean safety, and two more Ph3s read out 1Q27. The three-way race (Hepcludex, Mirum brelovitug) is a share question, not an approval one, so it moves into the peak: ~12K treated patients across US/EU at ~$100K blended net ≈ $1.2B.",
"eff_short_append": "Read-through: Mirum brelovitug AZURE-4 Ph3 also positive (Nov 10; 59% vs 0%), BLA 1H27; three approved/near-approved HDV agents by 2028."
}
},
"WVE": {
"news": "No material news since Nov 15 (Nov 25 conference notice only). WVE-006 600mg multidose and WVE-007 600mg SAD data are still due Q4'26, not yet out. Earlier fact not yet reflected: at Q3 (Oct 27) the 2026 WVE-N531 NDA was dropped from guidance, and DMD is now a non-core asset to be partnered. Read-through: Arrowhead ARO-ALK7 (same INHBE/ALK7 adipose axis) interim on Dec 3: ~11% vs ~5% weight loss with tirzepatide 5mg at W24, visceral fat -32% vs -11%, lean mass spared.",
"sources": [
"https://finviz.com/news/427311/wave-life-sciences-to-present-at-upcoming-investor-conferences",
"https://finviz.com/news/408605/wave-life-sciences-reports-third-quarter-2026-financial-results-and-provides-business-update",
"https://finviz.com/news/408932/wave-life-sciences-beats-on-a-gsk-milestone-but-shares-near-lows-put-the-focus-on-wve-007-data-timing-and-rising-spending",
"https://www.panabee.com/news/wave-life-sciences-earnings-q4-2026"
],
"changes": {
"pos": 0.3,
"yrs_appr": 3,
"resolved_catalysts": [
"WVE-N531 NDA submission 2H26: will not happen in 2026; DMD program moved to partnering (Q3 call Oct 27)"
],
"val_note": "N531 odds cut to 30%, approval ~3 yrs out. The dystrophin data (7.8%, n=11, open-label) are still good enough for accelerated approval, but Wave has shelved its own 2026 filing and is seeking a partner, so there is no filing date. Peak $1.0B (~1,000 US exon-53 boys at ~$800K net, with share) is unchanged.",
"eff_short_append": "Read-through: Arrowhead ARO-ALK7 (Dec 3) showed added fat loss on top of tirzepatide with lean mass spared, supporting the INHBE/ALK7 axis behind WVE-007."
}
},
"LRMR": {
"news": "No material news since Nov 15. The 2026-11-16 Q3 report reiterated the Nov 9 BLA completion (accelerated approval on a skin-frataxin surrogate): acceptance early 2027, approval mid-2027, PRV mid-2027. Cash was $128.7M at 9/30 with runway only into late Q2 2027, so a financing is likely.",
"sources": [
"https://www.sec.gov/Archives/edgar/data/0001374690/000119312526462054/lrmr-ex99_1.htm",
"https://finviz.com/news/419467/larimar-therapeutics-completes-rolling-bla-submission-seeking-accelerated-approval-of-nomlabofusp-for-friedreichs-ataxia"
],
"changes": {
"resolved_catalysts": [
"Nomlabofusp BLA completion: done Nov 9 2026"
]
}
},
"AMRN": {
"news": "No material news since Nov 15. The Barclays strategic review is ongoing with no transaction announced. The last items are the AHA 2026 data and Q3 (rev $39.6M, -20% YoY; cash $323.4M).",
"sources": [
"https://finviz.com/news/410199/amarin-returns-to-quarterly-profit-as-cost-reductions-offset-20-revenue-decline",
"https://finviz.com/news/419036/amarin-highlights-new-data-on-lipoproteina-and-other-apolipoprotein-b-containing-lipoproteins-at-american-heart-association-aha-scientific-sessions-2026"
],
"changes": {}
},
"GHRS": {
"news": "No material news since Nov 15. Q3 (Nov 13) guided to an EOP2 meeting in Q1 2027 with the TRD pivotal start shortly after, so the '2H26 Ph3 start' item has slipped. Read-through: Compass completed the COMP360 psilocybin NDA in TRD on Nov 9 (first psychedelic TRD NDA). It is a regulatory pathfinder and a future competitor.",
"sources": [
"https://finviz.com/news/422538/gh-research-reports-third-quarter-2026-financial-results-and-provides-business-update",
"https://www.psychiatrictimes.com/view/nda-submission-complete-comp360-psilocybin-for-treatment-resistant-depression"
],
"changes": {
"resolved_catalysts": [
"GH001 Ph3 start 2H26: slipped; now after Q1 2027 EOP2 meeting"
],
"eff_short_append": "Read-through: Compass COMP360 (psilocybin) NDA in TRD completed Nov 9 2026; FDA's handling will set the template for psychedelic TRD approvals."
}
},
"ALT": {
"news": "No material news since Nov 15. Dec 7: Jay Edelberg joined the board. The AUD End-of-Phase 2 meeting was guided for December, and no outcome has been announced yet. RECLAIM AUD data (heavy drinking days -4.20 vs -2.75/wk, 8.7% weight loss) were presented at AASLD Nov 9.",
"sources": [
"https://finviz.com/news/430593/altimmune-appoints-jay-edelberg-md-phd-to-board-of-directors",
"https://www.streetinsider.com/dr/news.php?id=27313728"
],
"changes": {}
},
"FDMT": {
"news": "No material news since Nov 15. 4FRONT-1 topline is still guided for Q2 2027. No new sura-vec (AbbVie/REGENXBIO) or ixo-vec (Adverum) pivotal readouts were found in the period.",
"sources": [
"https://finviz.com/news/422142/4dmt-reports-third-quarter-2026-financial-results-operational-highlights-and-expected-upcoming-milestones"
],
"changes": {}
},
"IMMX": {
"news": "Dec 7: William Go named CMO, among other clinical and medical affairs hires. NEXICART-2 interim was an ASH 2026 oral on Dec 14 (today), and no new numbers were found beyond the 9/29 interim (89% CR). No other material news.",
"sources": [
"https://finviz.com/news/415526/immix-biopharmas-nxc-201-nexicart-2-interim-clinical-trial-results-selected-for-oral-presentation-at-ash-2026"
],
"changes": {}
},
"KYTX": {
"news": "No material news since Nov 15. The SPS BLA for miv-cel was completed (announced Nov 12, priority review requested), and runway is into 2028 with the Oxford loan. Nov 24 was a law-firm fiduciary 'investigation' solicitation only. The FDA filing decision should come ~60 days after completion (~Jan 2027).",
"sources": [
"https://finviz.com/news/421631/kyverna-therapeutics-announces-completion-of-bla-submission-for-miv-cel-in-stiff-person-syndrome-and-reports-third-quarter-2026-financial-results"
],
"changes": {
"catalyst": "FDA BLA filing acceptance / priority review decision for miv-cel in SPS (~Jan 2027); potential approval late 2027",
"cat_date": "2027-01-15",
"resolved_catalysts": [
"Miv-cel rolling BLA completion: done (announced Nov 12 2026)",
"1-yr KYSA-8 SPS data: reported (49% T25FW improvement)"
]
}
},
"ABEO": {
"news": "2026-11-09 (closed after Q3, not in dashboard cash): Acquired Ph3-ready ABO-801 (APT-1011, fluticasone ODT for EoE) from Ellodi for $20M in stock plus $30M approval and $30M sales milestones and royalties. Also a $30M PIPE at $3.75 (6.4M shares + 1.6M pre-funded). Q3 had 6 ZEVASKYN treatments (15 since launch) and revenue of $13.5M. Since Nov 15: only Dec 2 inducement grants.",
"sources": [
"https://finviz.com/news/418825/abeona-therapeutics-acquires-phase-3-ready-apt-1011-now-abo-801-and-enters-into-agreement-for-30-million-private-placement",
"https://finviz.com/news/418835/abeona-therapeutics-reports-third-quarter-2026-financial-results-and-zevaskyn-commercial-progress"
],
"changes": {
"cash_add_usd": 28500000,
"shares_add": 8000043,
"eff_short_append": "Nov 2026: added Ph3-ready ABO-801 (EoE fluticasone ODT) for $20M stock; the Ellodi share count was not disclosed and is excluded from shares_add."
}
},
"PYPD": {
"news": "2026-11-24: FDA APPROVED D-PLEX100 as BACFENSSI, ahead of the Nov 28 PDUFA, to reduce SSIs in adults/peds >=45kg undergoing colorectal surgery with incisions >20cm. Partner Azurity (US/Canada) plans launch in early 2027, with PolyPid manufacturing for supply plus royalties.",
"sources": [
"https://finviz.com/news/427038/polypid-announces-fda-approval-of-bacfenssi-d-plex-to-reduce-the-occurrence-of-surgical-site-infections-in-patients-undergoing-colorectal-surgery",
"https://www.contagionlive.com/view/fda-approves-bacfenssi-reduce-colorectal-surgical-site-infections"
],
"changes": {
"stage": "Approved",
"pos": 1.0,
"catalyst": "Azurity US launch of BACFENSSI early 2027; EU MAA review",
"cat_date": "2027-03-31",
"resolved_catalysts": [
"PDUFA (Nov 28 2026): APPROVED Nov 24 2026 as BACFENSSI, colorectal surgery with incisions >20cm"
],
"val_note": "Approved Nov 24 2026, but only for colorectal surgery with incisions >20cm (open or large-incision cases), sold by Azurity with PolyPid on supply plus royalties. Peak $120M assumes a minority share of that open-colorectal pool at a hospital-DRG-absorbable price, and launch odds stay 35% because hospital formularies resist add-on implants. The old note's $250M/150K procedures predates the narrower label."
}
},
"DFTX": {
"news": "No material news since Nov 15. The pre-NDA FDA meeting (Q4) has no reported outcome, and the NDA is still guided for 1H 2027. Read-through: Compass COMP360 NDA (TRD) completed Nov 9, the first psychedelic NDA under review.",
"sources": [
"https://kalkine.ca/news/healthcare/is-usd-105-billion-in-cash-enough-to-carry-definium-nasdaqdftx-through-an-anxiety-filing",
"https://www.psychiatrictimes.com/view/nda-submission-complete-comp360-psilocybin-for-treatment-resistant-depression"
],
"changes": {}
},
"PMVP": {
"news": "2026-11-20 (ENA late-breaker): Updated PYNNACLE data. In platinum-resistant/refractory ovarian, confirmed ORR was 48% (31/65) with mDOR 10.4 mo. Across all tumors, ORR was 36% (61/168) with mDOR 8.1 mo. The NDA for accelerated approval is still planned for Q1 2027.",
"sources": [
"https://finviz.com/news/425821/pmv-pharmaceuticals-announces-promising-updated-data-from-the-pynnacle-phase-2-pivotal-trial-of-rezatapopt-monotherapy-in-patients-with-tp53-y220c-mutated-advanced-solid-tumors"
],
"changes": {
"catalyst": "Rezatapopt NDA submission (accelerated approval, TP53 Y220C ovarian) Q1 2027",
"cat_date": "2027-03-31",
"resolved_catalysts": [
"ENA 2026 late-breaking oral (Nov 20): ovarian ORR 48% (31/65), mDOR 10.4mo; all-tumor ORR 36%"
],
"eff_short_append": "Nov 20 2026 update: ovarian primary analysis ORR 48% (31/65), mDOR 10.4 mo; all tumors ORR 36% (61/168), mDOR 8.1 mo. This supports later tumor-agnostic expansion, which would be upside to the ovarian-only $120M peak."
}
},
"PHVS": {
"news": "No material news since Nov 15: only publications (bradykinin challenge model in Frontiers in Immunology; long-term deucrictibant data in JACI In Practice). IR PDUFA is still Apr 23 2027.",
"sources": [
"https://finviz.com/news/431600/long-term-data-of-oral-deucrictibant-published-in-jaci-in-practice-show-durable-prevention-of-hae-attacks-and-sustained-quality-of-life-improvements",
"https://finviz.com/news/429005/bradykinin-challenge-model-supporting-clinical-dose-selection-of-deucrictibant-published-in-frontiers-in-immunology"
],
"changes": {
"cat_date": "2027-04-23"
}
},
"DERM": {
"news": "2026-12-09: The largest US commercial PBM adds Emrosi to its formulary effective Jan 1 2027, adding ~25M covered lives.",
"sources": [
"https://finviz.com/news/431719/journey-medical-corporation-expands-commercial-formulary-coverage-for-emrosi-with-the-nations-largest-pbm",
"https://www.rttnews.com/3721847/journey-medical-derm-expands-rosacea-drug-emrosi-coverage-effective-january-2027.aspx"
],
"changes": {
"catalyst": "Emrosi commercial ramp; largest-PBM formulary coverage starts Jan 1 2027",
"cat_date": "2027-03-31",
"eff_short_append": "Dec 9 2026: largest US PBM adds Emrosi to formulary from Jan 1 2027 (+25M covered lives)."
}
},
"LEGN": {
"news": "ASH 2026 (Dec 12-13). CITADEL: preemptive steroids gave IEC-parkinsonism of 1.6% vs 2.9% historical. CARTITUDE-4 dara-refractory: ~60% progression-free at 30 mo. LB2501 in vivo CAR-T: 8/8 ORR/CR at DL2. Read-through: Gilead/Arcellx anito-cel (4L+ MM) has its PDUFA Dec 23 2026; iMMagine-1 at ASH showed ORR 96%, CR 76%, mPFS 26.5 mo and no parkinsonism, so a late-line competitor is coming.",
"sources": [
"https://www.biopharmawatch.com/news/LEGN/legend-biotech-carvykti-ash-2026",
"https://www.onclive.com/view/longer-immagine-1-follow-up-shows-deep-durable-responses-with-anito-cel-in-relapsed-refractory",
"https://lifesciencedaily.news/anito-cel-approval-fda-decision-gilead-car-t/"
],
"changes": {
"catalyst": "Competitor anito-cel (4L+ MM) FDA decision Dec 23 2026; CARTITUDE-5/-6 timing undisclosed",
"cat_date": "2026-12-23",
"eff_short_append": "Read-through: anito-cel (Gilead/Arcellx) PDUFA Dec 23 2026 in 4L+ MM, ORR 96%/CR 76%/mPFS 26.5 mo with no parkinsonism. It competes for late-line BCMA CAR-T slots, but Carvykti's 2L+ label and CARTITUDE-4 data keep the earlier lines."
}
},
"TARA": {
"news": "2026-11-30: ADVANCED-2 BCG-unresponsive update (n=56 evaluable): CR any time 63%, 6-mo 70% (31/44), 12-mo 43% (15/35, KM 49%), no Gr3+ TRAEs. The registrational cohort completes enrollment at YE26 and the BLA is guided for mid-2028. Also: Barry Flannelly named CEO, and STARBORN-1 (lymphatic malformations) interim showed 100% clinical success. Read-through: CG Oncology cretostimogene won Ph3 PIVOT-006 in intermediate-risk NMIBC (Nov 16).",
"sources": [
"https://finviz.com/news/427823/protara-reports-updated-interim-advanced-2-results-tara-002-demonstrates-a-landmark-43-complete-response-rate-at-12-months-in-bcg-unresponsive-nmibc",
"https://easternherald.com/press-release/100-of-evaluable-patients-achieved-clinical-success-in-interim-analysis-of-the-starborn-1-trial-of-tara-002-in-lymphatic-malformations/",
"https://www.urologytimes.com/view/cretostimogene-reduces-recurrence-risk-by-68-in-phase-3-pivot-006-trial-in-nmibc"
],
"changes": {
"pos": 0.4,
"yrs_appr": 3,
"catalyst": "ADVANCED-2 BCG-unresponsive registrational enrollment complete YE2026; BLA mid-2028",
"cat_date": "2026-12-31",
"val_note": "Approval odds 40%: a 43% 12-month CR (KM 49%) in BCG-unresponsive CIS is in line with approved single-arm agents (Anktiva, cretostimogene-class), and the clean safety supports a single-arm BLA in mid-2028. Peak $850M is unchanged but crowded (TAR-200, cretostimogene, Anktiva).",
"eff_short_append": "Nov 30 2026: BCG-unresponsive cohort (n=56) CR 63% any time, 70% at 6 mo, 43% at 12 mo (KM 49%); no Gr3+ TRAEs. Read-through: cretostimogene Ph3 PIVOT-006 win (Nov 16) widens CG Oncology's NMIBC lead."
}
},
"LYCA": {
"news": "no material news since Nov 15 (Dec 2 2026: Q3 10-Q/PR, restated Oct Ph1 cohort-1 data: 96% mean max free-IgE reduction; elevated-IgE and food-allergy Ph1 data guided 2027; two directors added)",
"sources": [
"https://finviz.com/news/429416/lycia-therapeutics-reports-third-quarter-2026-financial-results-and-recent-highlights"
],
"changes": {
"resolved_catalysts": [
"Q3 results/10-Q (Dec 2 2026): filed; no new clinical data"
]
}
},
"SEPN": {
"news": "no material news since Nov 15 (Nov 9 Q3: SEP-479 Ph1 ongoing, SAD/MAD data Q1 2027; SEP-204 TSHR NAM Ph1 start Q1 2027; cash $565.2M, runway to mid-2029)",
"sources": [
"https://biospace.com/press-releases/septerna-highlights-business-progress-and-reports-third-quarter-2026-financial-results",
"https://septerna.gcs-web.com/"
],
"changes": {
"pos": 0.1,
"peak_sales": 1500000000,
"rejudged": true,
"resolved_catalysts": [
"'SEP-479 Ph1 first data 2H26': company now guides SAD/MAD data to Q1 2027 (slipped; no data in 2026)"
],
"val_note": "PoS 10%: PTH1R agonism is validated by injected PTH (Yorvipath), but oral small-molecule PTH1R agonists have a poor record (Septerna's own SEP-786 dropped for bilirubin rises; Chugai's PCO371 discontinued) and SEP-479 has only preclinical data. Peak $1.5B: an oral drug could reach about 15-20k of the ~80k US and similar ex-US chronic hypopara patients at ~$80-100k net; the 0.7x cut was mechanical, not evidence-based."
}
},
"TRAX": {
"news": "no material news since Nov 15 (last releases Nov 3; Cohort 2 mucosal-healing topline still guided Q1 2027)",
"sources": [
"https://firsttracksbio.gcs-web.com/news-events/news-releases"
],
"changes": {
"peak_sales": 2400000000,
"rejudged": true,
"resolved_catalysts": [
"'Q4 2026 Ph1b celiac histologic/biomarker topline': delivered Oct 12 2026 as Cohort 1 positive (VH:CrD +0.49 vs pbo, p=0.009)"
],
"val_note": "Kept PoS 25%: a randomized, placebo-controlled gluten-challenge win on histology is a strong early signal in a field with many failures, but celiac has no agreed registrational endpoint. Peak restored to $2.4B: of roughly 1M diagnosed US celiac patients, 20-30% have persistent symptoms or villous atrophy on a gluten-free diet, so ~60-80k treated across US/EU at ~$35k net is plausible for the first disease-modifying drug; the 0.7x 'undifferentiated' cut does not fit a first-in-class asset."
}
},
"NBTX": {
"news": "no material news since Nov 15 (Nov 16-17 investor conferences; Nov 12 share-capital filing: 50.97M shares at Oct 31; NANORAY-312 final analysis still event-driven)",
"sources": [
"https://www.sec.gov/Archives/edgar/data/0001760854/000117184326007272/exh_991.htm",
"https://www.sec.gov/Archives/edgar/data/0001760854/000117184326007398/exh_991.htm"
],
"changes": {}
},
"SYRE": {
"news": "no material news since Nov 15 (Dec 4 2026 inducement grants only; SKYLINE Part B induction topline still 2027)",
"sources": [
"https://spyre.gcs-web.com/news-events/news-releases",
"https://www.hcplive.com/view/spy003-meets-primary-endpoint-in-phase-2-trial-for-ulcerative-colitis",
"https://www.biospace.com/press-releases/spyre-announces-potential-best-in-class-spy002-anti-tl1a-part-a-induction-results-from-skyline-trial-in-moderate-to-severe-ulcerative-colitis-patients"
],
"changes": {
"resolved_catalysts": [
"'SPY002 (TL1A) + SPY003 (IL-23) data' marked 'not yet reported' is stale: SPY002 Part A reported Jun 15 2026 (33% clinical remission, 42% endoscopic improvement, n=48) and SPY003 Part A Sep 8 2026 (RHI -10.0, p<0.0001; 20% remission)"
]
}
},
"ABSI": {
"news": "no material news since Nov 15: HEADLINE 13-week AGA interim efficacy still pending (guided December 2026). Only earlier items: Nov 12 Q3 results and a new CCO, and an inducement grant",
"sources": [
"https://finviz.com/news/421520/absci-reports-business-updates-and-third-quarter-2026-financial-and-operating-results",
"https://finviz.com/news/421482/absci-appoints-gerry-muhle-as-chief-commercial-officer-to-build-category-defining-brands-for-abs-201-and-its-broader-pipeline",
"https://www.nasdaq.com/articles/absi-soars-36-positive-interim-update-phase-i-hair-loss-study"
],
"changes": {
"pos": 0.12,
"peak_sales": 2500000000,
"rejudged": true,
"val_note": "PoS 12%: prolactin-receptor blockade for hair loss has only mouse data so far, and the human proof of concept is weeks away. That doubt belongs in the odds, so PoS stays low. Peak restored to $2.5B: androgenetic alopecia affects tens of millions of people, and a twice-yearly injection reaching ~0.7-1M mostly cash-pay patients at ~$2.5-3.5k/yr supports it; the 0.7x cut was mechanical."
}
},
"KRSA": {
"news": "no material news since Nov 15. Read-through: Roche presented updated trontinemab (TfR1 shuttle anti-amyloid) Ph1b/IIa data at CTAD Nov 16-19 2026, and its Ph3 PrevenTRON prevention trial is enrolling. This supports the shuttle concept but puts Roche years ahead",
"sources": [
"https://www.roche.com/media/releases/med-cor-2026-11-10",
"https://www.sec.gov/Archives/edgar/data/0001755237/000119312526389318/d178159dex991.htm"
],
"changes": {
"eff_short_append": "Read-through: Roche's trontinemab (TfR1 shuttle) showed updated rapid amyloid clearance at CTAD Nov 2026 and has started Ph3 PrevenTRON, which validates the shuttle approach but means a shuttled competitor launches years earlier."
}
},
"DMRA": {
"news": "no material news since Nov 15 (Nov 4 Q3: CLARITY-101 dose escalation enrolling, 2 PoC readouts from mid-2027; DMR-001 preclinical posters at ASH Dec 2026). Read-through: Incyte presented INCA033989 (first mutCALR antibody) Ph1 data at ASH Dec 12-14 2026 (MF and ET orals) and is running Ph3 EXCALIBUR-ET2",
"sources": [
"https://finviz.com/news/415833/damora-therapeutics-reports-third-quarter-2026-financial-results-and-recent-corporate-highlights",
"https://biospace.com/press-releases/incyte-to-present-new-data-highlighting-progress-across-its-hematology-portfolio-at-ash-2026",
"https://www.barchart.com/story/news/2456477/incyte-announces-new-positive-data-at-eha-2026-showed-inca033989-achieved-rapid-robust-and-sustained-clinical-and-molecular-responses-and-was-well-tolerated-in-patients-with-myelofibrosis-and-essential-thrombocythemia"
],
"changes": {
"pos": 0.1,
"eff_short_append": "Read-through: Incyte's INCA033989 has repeatedly shown clinical and molecular responses in CALR-mutant MF and ET (EHA Jun 2026; ASH Dec 2026 orals) and is in Ph3, which de-risks the mutCALR-antibody mechanism; Damora would be a second entrant.",
"val_note": "PoS raised 5.7% to 10%: a human-validated target (Incyte's mutCALR antibody works in both MF and ET) puts a first-in-human antibody against it above a typical Ph1 base rate. Execution and differentiation risk as a follower remains. Peak unchanged."
}
},
"COAG": {
"news": "No new HMB-002 data since Nov 15. Sutacimig FVIID Ph2b poster at ASH is today (Dec 14, 6-8pm CT), results not yet out. HMB-003 preclinical poster Dec 13. Nov 10 Q3: HMB-002 SAD gave 8 of 9 evaluable VWD patients zero treated bleeds in 28 days (mean ATBR 1.6 vs 20.1 baseline, descriptive); SOLARA Ph3 run-in Q4 2026; cash $430.2M, runway into 2029",
"sources": [
"https://finviz.com/news/419865/hemab-therapeutics-reports-third-quarter-2026-financial-results-and-provides-corporate-update",
"https://finviz.com/news/415513/hemab-therapeutics-to-present-clinical-and-preclinical-data-from-multiple-blood-coagulation-programs-at-the-68th-ash-annual-meeting-and-exposition",
"https://www.bleeding.org/news/trial-results-for-investigational-glanzmann-thrombasthenia-therapy-presented-at-ash"
],
"changes": {
"pos": 0.25,
"rejudged": true,
"eff_short_append": "Correction: the '>50% bleed reduction' figure is sutacimig in Glanzmann (ASH 2025); HMB-002 VWD SAD (Nov 2026) gave 8/9 evaluable patients zero treated bleeds over 28 days (ATBR 1.6 vs 20.1 baseline, descriptive, not powered).",
"val_note": "PoS 25% (from 10%): HMB-002's single-dose data, though small and uncontrolled, show near-elimination of treated bleeds. Rare-bleeding-disorder prophylaxis has a clear regulatory path on annualized bleed rate, and Hemab has already taken sutacimig into Ph3. The 'weak data' cap does not match the evidence. Peak unchanged."
}
},
"JBIO": {
"news": "No company news since Nov 15. EVERGREEN Ph3 start still guided Q4 2026 and not yet announced; JUNIPER interim Q2 2027 (Nov 13 Q3). Read-through: at ASN Kidney Week (reported Nov 25) the APRIL class showed hard-outcome benefit. Sibeprenlimab VISIONARY: 2-yr eGFR +9.2 mL/min vs placebo. Atacicept ORIGIN 3: 52-wk eGFR +5.6, composite HR 0.24",
"sources": [
"https://finviz.com/news/422502/jade-biosciences-reports-third-quarter-2026-financial-results-and-provides-corporate-update",
"https://www.healio.com/news/nephrology/20261125/positive-data-from-iga-nephropathy-drug-trials-headline-at-kidney-week"
],
"changes": {
"pos": 0.45,
"peak_sales": 1500000000,
"rejudged": true,
"eff_short_append": "Read-through: APRIL blockade now has eGFR/outcome validation (sibeprenlimab VISIONARY 2-yr eGFR +9.2 vs pbo; atacicept ORIGIN 3 HR 0.24, Kidney Week Nov 2026), so JADE101's ~70% IgA lowering is a well-validated surrogate. The market is crowded, however (Voyxact, Trutakna, povetacicept, telitacicept).",
"val_note": "PoS 45% (from 15%): the mechanism is proven on proteinuria and now on eGFR, JADE101 matches the class on IgA suppression, and a registrational Ph3 is starting, so the remaining risk is mainly execution and safety. Peak $1.5B: the APRIL class could treat ~60-80k IgAN patients in the US and more abroad at ~$100k net. A fourth or fifth entrant with quarterly dosing taking ~15% share supports $1.5B; the 0.7x cut ignored that dosing edge."
}
},
"RZLT": {
"news": "Nov 13 2026: upLIFT Ph3 (tumor HI) met its primary endpoint on preliminary data: 13 of 16 had >=50% IV-glucose reduction and 12 stopped IV glucose; no drug-related safety findings. Same day: ~$100M offering (22.04M sh at $3.87 + 3.8M pre-funded at $3.869), closing ~Nov 16. Dec 9: treatment period complete, full topline call Dec 16. Earlier (Nov 5): FDA recommended a BLA for congenital HI after an Oct pre-BLA meeting despite the sunRIZE miss",
"sources": [
"https://www.rttnews.com/3714563/rezolute-reports-positive-phase-3-results-for-ersodetug-prices-100m-offering.aspx",
"https://finviz.com/news/431844/rezolute-completes-phase-3-uplift-treatment-period-and-schedules-topline-results-for-december-16",
"https://finviz.com/news/417713/rezolute-reports-first-quarter-fiscal-2027-financial-results-and-provides-business-update"
],
"changes": {
"pos": 0.6,
"peak_sales": 150000000,
"rejudged": true,
"cat_date": "2026-12-16",
"catalyst": "upLIFT full topline call Dec 16 2026; FDA meetings Q1 2027; BLA (tumor HI + congenital HI) 2027",
"cash_add_usd": 94000000,
"shares_add": 25840000,
"resolved_catalysts": [
"upLIFT Ph3 primary endpoint: MET on preliminary Nov 5 data (13/16 responders, 12 off IV glucose), announced Nov 13 2026; full topline due Dec 16"
],
"eff_short_append": "Nov 13 2026: upLIFT met primary endpoint (13/16 >=50% GIR reduction, 12/16 off IV glucose); FDA has recommended a BLA filing for congenital HI despite the sunRIZE miss.",
"val_note": "PoS 60% (from 25%) blends tumor HI at ~75% (single-arm pivotal success with a near-binary hard endpoint in a disease with no therapy) and congenital HI at ~40% (FDA invited a BLA but sunRIZE missed). Peak $150M: ~150 tumor-HI patients a year (US+EU) at ~$350k is ~$50M, plus ~300 diazoxide-unresponsive congenital-HI patients on chronic therapy is ~$100M; the old $17.5M looks far too low. Cash: Sep 30 balance of $90M excludes the ~$94M net November raise; confirm the share count was not already updated."
}
},
"ALNY": {
"news": "Dec 3 2026: Alisha Alaimo (ex-Biogen) named Chief Commercialization Officer, effective Dec 14. Just before the window, Nov 10: HELIOS-B 5-yr data at AHA showed continuous vutrisiran cut death/recurrent CV events 41% overall and 48% in monotherapy. No other material news",
"sources": [
"https://finviz.com/news/429617/alnylam-appoints-alisha-alaimo-as-chief-commercialization-officer",
"https://www.rttnews.com/3712369/alnylam-s-amvuttra-shows-sustained-benefits-through-five-years-in-attr-cm.aspx?type=alleco"
],
"changes": {}
},
"GLSI": {
"news": "Dec 9 2026 (SABCS poster): open-label (non-HLA-A*02) FLAMINGO-01 arm, n=247, ~1.5-yr median follow-up: 1-yr IBCFS 98.3% (ITT), DDFS 99.6%. Uncontrolled and expected for treated HER2+ early breast cancer; the company has combined HLA groups in the randomized analysis to add power at the interim. No interim readout or financing found (cash ~$5.9M; financing risk remains); annual meeting Dec 18",
"sources": [
"https://www.rttnews.com/3721725/greenwich-lifesciences-glsi-showcases-preliminary-phase-3-immunotherapy-data-at-sabcs-2026.aspx",
"https://finviz.com/news/431577/greenwich-lifesciences-announces-sabcs-2026-poster-presentation-showing-reduced-recurrence-rate-and-well-tolerated-safety-for-open-label-arm-of-flamingo-01"
],
"changes": {
"eff_short_append": "SABCS Dec 2026: the open-label arm's 1-yr IBCFS of 98.3% is uncontrolled and in line with background HER2-therapy outcomes; it is not evidence of vaccine efficacy."
}
},
"AVLN": {
"news": "no material news since Nov 15 (Nov 12 Q3: MIST Ph2b fully enrolled, topline 2H 2027; AP02 Ph2 AURA topline late 2027; cash $386.6M, runway into 2029)",
"sources": [
"https://finviz.com/news/421644/avalyn-reports-third-quarter-2026-financial-results-and-recent-business-highlights"
],
"changes": {}
},
"ALEC": {
"news": "no material news since Nov 15 (Nov 5 Q3: AL137 IND-enabling complete, Australian HREC submitted Oct, FIH by Apr 2027, US IND Q2 2027). Data gap: the Sep 30 cash of $138.7M excludes the $100M Genentech AL050 upfront, the Oct 16 offering (36.6M sh at $2.05, $75M gross) and a $15M Spur option payment",
"sources": [
"https://finviz.com/news/417692/alector-reports-third-quarter-2026-financial-results-and-provides-business-update",
"https://finviz.com/news/403517/alector-announces-pricing-of-underwritten-offering"
],
"changes": {
"pos": 0.08,
"peak_sales": 2000000000,
"rejudged": true,
"cash_add_usd": 55000000.0,
"val_note": "PoS 8%: preclinical, but both legs are validated (amyloid removal by lecanemab/donanemab; TfR shuttling by trontinemab), so it sits a little above a generic preclinical rate, tempered by Alector's record. Peak $2B: a mature anti-amyloid market of ~$12-15B, with shuttles taking much of it, leaves ~10-15% for a later shuttle entrant, consistent with Korsana. Cash adds the Oct offering (~$70M net) less the $15M Spur payment; the Genentech upfront was booked in Q3 and is left out until it shows in the balance sheet."
}
},
"SANA": {
"news": "No material news since Nov 15. No SC451 IND filing or clearance announced; guidance was 'as early as 2026' (Nov 5 Q3), so the Q4 2026 catalyst is at risk of slipping into 2027. Cash $121.7M, runway only into mid-2027, so a financing is likely",
"sources": [
"https://finviz.com/news/417700/sana-biotechnology-reports-third-quarter-2026-financial-results-and-business-updates"
],
"changes": {
"pos": 0.1,
"rejudged": true,
"val_note": "PoS 10% (from 6%): UP421 shows hypoimmune-edited islets surviving and making insulin for 14 months without immunosuppression in a human, and Vertex's zimislecel shows stem-cell islets can restore insulin, so both halves of SC451 have human validation. Manufacturing scale-up of iPSC islets, dose and funding remain the risks. Peak $2.5B kept (a few thousand one-time treatments a year at ~$0.7-1M is conservative)."
}
},
"CTY": {
"news": "Dec 12 2026 (ASH oral): CITY-FXI SAD gave mean FXI knockdown of 61% at 15mg, 79% at 50mg and 88% at 150mg in healthy volunteers, and 95% at 300mg in FV Leiden/prothrombin-mutation carriers (7/8 dosed). Knockdown lasted ~6 months at low doses and modeling supports 300mg every 6 months; no SAEs. Next: Ph2 in knee arthroplasty mid-2027. Data gap: the $141.9M cash is the Sep 30 figure and excludes the Oct IPO (~$230M gross at $18 incl. option)",
"sources": [
"https://www.biopharmawatch.com/news/CTY/city-therapeutics-phase-1-data-city-fxi-city-tfr2-ash",
"https://finviz.com/news/426056/city-therapeutics-reports-third-quarter-2026-financial-results-and-business-highlights",
"https://www.renaissancecapital.com/IPO-Center/News/122265/City-Therapeutics-prices-upsized-IPO-at-$18-the-midpoint-of-the-range"
],
"changes": {
"cash_add_usd": 181500000.0,
"catalyst": "CITY-FXI Ph2 (total knee arthroplasty) start and additional SAD data mid-2027",
"cat_date": "2027-06-30",
"resolved_catalysts": [
"CITY-FXI Ph1 SAD ASH oral Dec 12 2026: positive, dose-dependent 61-95% FXI knockdown, ~6-month durability, clean safety"
],
"eff_short_append": "ASH Dec 2026: dose-dependent FXI knockdown up to 88% (150mg HV) and 95% (300mg, thrombophilia cohort), ~6-month durability supporting twice-yearly dosing, no SAEs. Clinical value of FXI lowering remains mixed (asundexian positive in stroke; milvexian failed LIBREXIA-ACS, Aug 2026).",
"val_note": "PoS and peak unchanged: the ASH data confirm potent, durable FXI knockdown (61-95%, ~6 months), but clinical-outcome evidence for the FXI class is mixed (asundexian positive in stroke, milvexian failed LIBREXIA-ACS), so higher odds need event data. Cash adds the Oct IPO net (~$181.5M); the share count already includes the IPO shares."
}
},
"DMAC": {
"news": "no material news since Nov 15 (Nov 12 Q3: ReMEDy2 reached 200 patients for the interim; DSMB interim after 90-day follow-up, expected Q1 2027, with options to stop for futility or re-size to 300-728; preeclampsia Part 1b/2 enrolling by YE26; cash $34.9M, runway into Q4 2027)",
"sources": [
"https://finviz.com/news/422280/diamedica-therapeutics-reports-third-quarter-2026-financial-results-and-provides-business-highlights"
],
"changes": {
"peak_sales": 900000000,
"rejudged": true,
"val_note": "PoS kept at 13%: acute-stroke neuroprotective/vasoactive drugs fail often, ReMEDy1 missed its primary, and only Chinese use of urinary KLK1 offers support. Peak restored to $900M: the drug targets the large group of ischemic-stroke patients not given thrombolysis/thrombectomy (hundreds of thousands a year in the US alone); ~10% uptake at a ~$8-10k course supports it, and the 0.7x cut was mechanical."
}
},
"AKTS": {
"news": "no material news since Nov 15 (Nov 12 Q3: NECTINIUM-2 dose escalation ongoing, backfill at 6 MBq up to 30 pts; preliminary AKY-1189 data Q1 2027; no imaging/dosimetry update; cash $492.9M, runway into 2029)",
"sources": [
"https://finviz.com/news/421632/aktis-oncology-reports-third-quarter-financial-results-and-highlights-clinical-trial-progress",
"https://www.urotoday.com/conference-highlights/asco-gu-2026/asco-gu-2026-bladder-cancer/166990-asco-gu-2026-nectinium-2-first-in-human-study-of-225ac-ac-aky-1189-in-patients-with-advanced-solid-tumors.html"
],
"changes": {
"pos": 0.12,
"peak_sales": 800000000,
"rejudged": true,
"val_note": "PoS 12%: Nectin-4 is a validated urothelial target (enfortumab vedotin), and alpha radioligands are clinically proven, but there are no efficacy data yet and patients will mostly have had EV first. This is above an oncology Ph1 base rate but far below the old 42%. Peak $800M: ~4k post-EV/pembro metastatic urothelial patients a year (US/EU/JP) at ~$200k a course, plus some other Nectin-4 tumors."
}
},
"DSGN": {
"news": "No material company news since Nov 15. The Q4 2026 registrational-path update is not yet issued; 12-wk RESTORE-FA data Q1 2027 (Nov 4 Q3). Read-through: Larimar completed its rolling BLA for nomlabofusp (Nov 9 2026), seeking accelerated approval on skin frataxin as a surrogate; FDA said it is willing to consider frataxin (FXN), with acceptance expected early 2027",
"sources": [
"https://finviz.com/news/415763/design-therapeutics-announces-third-quarter-2026-financial-results-and-recent-business-updates",
"https://www.sec.gov/Archives/edgar/data/0001374690/000119312526453586/lrmr-ex99_1.htm",
"https://www.sec.gov/Archives/edgar/data/0001374690/000119312526462054/lrmr-ex99_1.htm"
],
"changes": {
"pos": 0.17,
"peak_sales": 875000000,
"rejudged": true,
"eff_short_append": "Read-through: Larimar filed a BLA (Nov 2026) seeking accelerated approval on frataxin as a surrogate. If FDA accepts it, a frataxin-restoring drug like DT-216P2 gains a shorter regulatory path, but would also face a frataxin-replacement competitor first.",
"val_note": "PoS 17% (from 15%): FDA's openness to frataxin as a surrogate (Larimar's BLA) gives a possible accelerated path for a drug that raises endogenous frataxin, though DT-216P2's own data are short and small. Peak restored to $875M: ~25-30% of ~8k treatable FA patients in the US/EU at ~$300-350k, competing with Skyclarys and nomlabofusp; the 0.7x cut was mechanical."
}
},
"AVBP": {
"news": "no material news since Nov 15 (ALPACCA Ph3 enrolling; FURVENT review update guided Q1 2027)",
"sources": [
"https://www.biospace.com/press-releases/arrivent-biopharma-reports-third-quarter-2026-financial-results"
],
"changes": {
"pos": 0.28,
"peak_sales": 400000000,
"yrs_appr": 3,
"rejudged": true,
"val_note": "Re-judged (removed-rule values): firmonertinib now rests on ALPACCA (1L PACC vs chemo). TKI-vs-chemo in a TKI-sensitive EGFR subset usually wins PFS, but FURVENT (ex20ins) missed (HR 0.75, p=0.065) so 28% not higher. Peak: ~3.5K US 1L PACC pts/yr, ~50% share at ~$200K/yr net ~= $350M US + ~$50-100M ex-US/ex-China = ~$400M. Approval ~2029 if ALPACCA interim ORR/PFS reads out 2027-28."
}
},
"BBTX": {
"news": "no material news since Nov 15",
"sources": [
"https://www.biospace.com/press-releases/bambusa-therapeutics-announces-highly-positive-healthy-volunteer-results-and-first-atopic-dermatitis-patient-dosed-in-phase-i-trial-of-bbt001"
],
"changes": {
"rejudged": false
}
},
"IAM": {
"news": "2026-11-16 Q3 report: Sep 30 cash ~$252M; pro forma ~$455M incl. ~$156M net Oct IPO proceeds ($172.5M gross at $16) and $47M AbbVie upfront; IAM1363 registrational HER2+ BC study start 2027; IAM-C1 IND still guided Q4 2026; IAM217 (KIF18A) IND cleared",
"sources": [
"https://www.globenewswire.com/news-release/2026/11/16/3403472/0/en/index.html"
],
"changes": {
"rejudged": false
}
},
"PYXS": {
"news": "no material news since Nov 15 (Dec 2026 1L MICVO+pembro update not yet released as of Dec 14)",
"sources": [
"https://finviz.com/news/416727/pyxis-oncology-reports-third-quarter-2026-financial-results-and-highlights-progress-toward-pivotal-development-of-micvotabart-pelidotin-micvo"
],
"changes": {
"pos": 0.12,
"peak_sales": 550000000,
"yrs_appr": 4,
"rejudged": true,
"val_note": "Re-judged: 36% cORR/6.2mo mPFS mono in 2L+ HNSCC (n=33) is genuinely competitive vs ~10-15% SoC and in line with petosemtamab (Merus/Genmab), which is years ahead with Ph3s; early-phase oncology plus only ~3 quarters of cash -> 12%. Peak: ~2.5K treated/yr US 2L+ at ~$150K per course + ex-US ~= $450-550M; 1L combo is upside not yet evidenced. Ph3 start mid-2027 -> approval ~2030."
}
},
"CGEM": {
"news": "no material news since Nov 15; December CLN-978 multi-dose SLE/RA/SjD data not yet reported as of Dec 14",
"sources": [
"https://biospace.com/press-releases/cullinan-therapeutics-provides-corporate-update-and-reports-third-quarter-2026-financial-results"
],
"changes": {
"eff_short_append": "Read-through: Dec 14 Cabaletta paused all RESET CD19 CAR-T trials after a fatal ICANS case in myositis - relative positive for off-the-shelf CD19 T-cell engagers like CLN-978 (no conditioning, no cell product), though TCE neurotoxicity will be scrutinized.",
"rejudged": false
}
},
"TRXB": {
"news": "no material news since Nov 15 (Q3 report Nov 13: Ph1a HV clean with reproducible Treg expansion; Ph1b AD topline mid-2027; ~$197M cash post-IPO, runway into 2H29)",
"sources": [
"https://biospace.com/press-releases/trexbio-reports-third-quarter-2026-financial-results-and-recent-business-highlights"
],
"changes": {
"pos": 0.05,
"peak_sales": 1500000000,
"yrs_appr": 6,
"rejudged": true,
"val_note": "Re-judged: Treg-expansion agonism has no clinical efficacy proof in any inflammatory disease (IL-2 muteins from Lilly/Amgen failed in SLE/UC), so 5% PoS from Ph1 stands. Peak cut to $1.5B: a late entrant to a crowded AD market (Dupixent, IL-13s, OX40/OX40L, JAKs) - ~60K pts/yr at ~$25K net only if it shows durable off-drug remission. Which view: risk-adjusted pipeline value (~$75M pre-discount) plus Lilly TRB-051 optionality is well below the ~$375M EV, so the 'Short' valuation thesis is right; WATCH is defensible only on timing (no catalyst until mid-2027, cash into 2029, no dilution overhang). Keep Short on value, low urgency."
}
},
"OVID": {
"news": "no material news since Nov 15 (AES Dec 2026 poster only)",
"sources": [
"https://s201.q4cdn.com/176459324/files/doc_downloads/Posters/2026/AES-2026-Poster.pdf",
"https://finviz.com/news/419858/ovid-therapeutics-reports-business-updates-and-third-quarter-2026-financial-results"
],
"changes": {
"pos": 0.18,
"peak_sales": 1000000000,
"yrs_appr": 5,
"rejudged": true,
"val_note": "Re-judged: GABA-AT inhibition is clinically validated (vigabatrin) so mechanism risk is low; risk is whether OV329 hits efficacious exposure without retinal toxicity, still unproven beyond Ph1 TMS biomarkers -> 18% (above the 15% rule cap). Peak: vigabatrin-class drug free of REMS/visual-field limits in refractory focal epilepsy + rare developmental epilepsies, ~25K pts at ~$40K net ~= $1.0B. PPR readout Q1 2027, focal Ph2 2H27, approval ~2031."
}
},
"SRZN": {
"news": "no material news since Nov 15 (first DUET Ph1b patient dosed, reported in early-Nov Q3 release)",
"sources": [
"https://biospace.com/press-releases/surrozen-reports-third-quarter-2026-financial-results-and-provides-business-update"
],
"changes": {
"pos": 0.08,
"peak_sales": 1000000000,
"yrs_appr": 6,
"stage": "Phase 1b",
"rejudged": true,
"val_note": "Re-judged: Wnt/Fzd4 agonism for barrier restoration is supported preclinically and by Merck's EyeBio deal (MK-3000/Restoret, Ph2b/3 ahead), but SZN-8141 has no human data -> 8%. Peak: DME/wAMD market ~$15B; a later Wnt+anti-VEGF entrant behind Merck plausibly takes ~5-7% -> ~$1.0B. Ph1b data 2H27, Ph2a 2028, approval ~2032. Stage corrected to Ph1b (first patient dosed)."
}
},
"STTK": {
"news": "no material news since Nov 15",
"sources": [
"https://biospace.com/press-releases/shattuck-labs-reports-third-quarter-2026-financial-results-and-recent-business-highlights"
],
"changes": {
"pos": 0.13,
"peak_sales": 1200000000,
"yrs_appr": 5,
"rejudged": true,
"val_note": "Re-judged: TL1A/DR3 pathway is validated in IBD (tulisokibart, duvakitug, afimkibart Ph2s), lowering mechanism risk; receptor-side blockade is untested for efficacy and SL-325 has only Ph1 HV data -> 13%. Peak: 4th-5th entrant in pathway behind Merck/Roche/Sanofi-Teva; ~25K Crohn's pts/yr at ~$45K net ~= $1.1-1.2B (kept). Ph2b data 1H28, approval ~2031."
}
},
"CADL": {
"news": "2026-11-30: Candel disclosed Type B meeting minutes in which FDA said the proposed aglatimagene BLA is insufficient to support filing because missing 2-yr biopsies may have hidden DFS events; Candel disagrees (biopsy rates 60.5% vs 60.6%), still plans mid-2027 BLA; stock -44 to -61%",
"sources": [
"https://www.fiercebiotech.com/biotech/fda-dims-candels-hopes-prostate-cancer-drug-approval-sinking-stock",
"https://finviz.com/news/427917/candel-therapeutics-shares-fall-44-after-fda-raises-concerns-over-prostate-cancer-treatment-application"
],
"changes": {
"pos": 0.18,
"rejudged": true,
"resolved_catalysts": [
"FDA Type B pre-BLA meeting (minutes disclosed Nov 30): FDA view = current data insufficient to file"
],
"eff_short_append": "Nov 30: FDA Type B minutes say the proposed BLA is insufficient to file (missing biopsies could mask DFS events); Candel will file mid-2027 anyway.",
"val_note": "The Nov 30 move IS the FDA-minutes event already in the val_note (no second event). Odds further trimmed 25%->18%: filing over an explicit FDA 'insufficient' view risks RTF/CRL, and fixing it likely needs extra follow-up or a new trial; DFS HR 0.70 is real but the agency questions its ascertainment. Peak unchanged."
}
},
"ACRV": {
"news": "2026-12-09: Interim of all-comer serous endometrial Arms 3+4 of the ACR-368 (prexasertib) registrational-intent Ph2b missed the prespecified efficacy bar; ACR-368 trial discontinued, resources shifted to ACR-2316 (WEE1/PKMYT1; more data and Ph2 path by mid-2027), ACR-525, ACR-7280",
"sources": [
"https://finviz.com/news/431983/acr-368-interim-analysis-of-phase-2-without-patient-selection-did-not-meet-clinical-bar-company-refocusing-resources-towards-wholly-owned-clinical-programs",
"https://www.globenewswire.com/news-release/2026/12/09/3418748/0/en/index.html",
"https://www.panabee.com/news/acrivon-discontinues-acr-368-after-all-comer-arms-miss-interim-efficacy-threshold"
],
"changes": {
"pos": 0.01,
"lead_failed": true,
"stage": "Phase 2 (lead discontinued)",
"catalyst": "ACR-2316 dose-expansion data and Ph2 registrational path decision (mid-2027)",
"cat_date": "2027-06-30",
"rejudged": true,
"resolved_catalysts": [
"ACR-368 Arms 3+4 interim (Q4 2026): FAILED - did not meet clinical bar; trial discontinued"
],
"eff_short_append": "Dec 9: ACR-368 all-comer arms missed interim bar; trial discontinued.",
"val_note": "Lead failed: ACR-368 trial discontinued Dec 9 (OncoSignature+ arm not pursued), so PoS 1% = value as cash shell (~$78M cash vs ~$17M mkt cap) plus early ACR-2316 optionality."
}
},
"SLGL": {
"news": "2026-11-30: Pivotal Ph3 SGT-610-01 (n=113) met primary: new facial BCCs -53% vs vehicle at M12 (0.76 vs 1.61, p=0.0135; PP -66%, p=0.0019); key secondary (surgically eligible BCCs) not significant (-30%, p=0.15); clean safety. NDA Q2 2027, potential approval Q4 2027. Nov 30 Armistice exercised 256K warrants at $58.50 (~$15M)",
"sources": [
"https://www.biospace.com/press-releases/sol-gel-technologies-announces-positive-top-line-results-from-pivotal-phase-3-clinical-trial-of-sgt-610-patidegib-gel-2-in-gorlin-syndrome",
"https://finviz.com/news/428586/sol-gel-technologies-announces-15-million-in-proceeds-from-warrant-exercise-on-original-terms",
"https://www.rttnews.com/3719114/sol-gel-slgl-surges-217-in-premarket-as-phase-3-gorlin-trial-meets-primary-endpoint.aspx"
],
"changes": {
"pos": 0.72,
"peak_sales": 180000000,
"yrs_appr": 1,
"stage": "Phase 3 (positive topline; NDA Q2 2027)",
"catalyst": "Patidegib gel NDA submission (Q2 2027); potential FDA approval Q4 2027",
"cat_date": "2027-06-30",
"cash_add_usd": 15000000,
"shares_add": 256000,
"rejudged": true,
"resolved_catalysts": [
"SGT-610 Ph3 topline (Nov 30 2026): POSITIVE - primary met (-53% new facial BCCs, p=0.0135); key secondary missed"
],
"eff_short_append": "Nov 30: Ph3 met primary (-53% new facial BCCs vs vehicle, p=0.0135); surgically-eligible BCC secondary NS; well tolerated.",
"val_note": "Ph3 positive with BTD/orphan; risks are single pivotal trial at p=0.0135 with missed key secondary -> 72%. Peak: ~11K US Gorlin pts; ~25-30% with recurrent facial BCC burden using a chronic gel ~= 3K pts at ~$50-60K net = ~$165M US + small ex-US -> ~$180M (Sol-Gel's share of any ex-US partner economics not verified)."
}
},
"NTHI": {
"news": "2026-11-24: FDA agreed (per company, pending minutes) a single randomized study with interim ORR/DoR analysis could support accelerated approval of oral NEO212 in recurrent GBM; 2026-12-04 shareholder letter attributes the ~41% drop to a pre-IPO holder dumping most of ~600K shares for tax-loss harvesting; early Dec Israeli MoH clearance for NEO100/NEO212 studies. No NEO100 EOP2 outcome disclosed; no new financing",
"sources": [
"https://finviz.com/news/426709/neonc-announces-fda-agreement-on-single-study-design-and-accelerated-approval-pathway-for-neo212",
"https://finviz.com/news/430394/neonc-technologies-holdings-inc-nasdaq-nthi-issues-letter-to-shareholders",
"https://finviz.com/news/429675/neonc-technologies-receives-approval-from-israeli-ministry-of-health-to-begin-clinical-studies-of-neo100-and-neo212"
],
"changes": {
"pos": 0.08,
"peak_sales": 40000000,
"yrs_appr": 4,
"rejudged": true,
"resolved_catalysts": [
"NEO212 End-of-Phase-1 Type B meeting (Nov 23): company reports FDA agreement on single randomized study w/ accelerated-approval interim (recurrent GBM)"
],
"val_note": "Re-judged NEO100: single-arm n=24 vs historical 6-mo PFS benchmark in recurrent IDH1-mut HGG is weak evidence for an intranasal perillyl alcohol -> 8%. Peak: ~1-1.5K US recurrent IDH-mut HGG pts/yr, ~30% use at ~$100K = ~$40M. Only ~$6M cash: heavy dilution or going-concern risk dominates. NEO212 FDA path is positive but early."
}
},
"EPRX": {
"news": "2026-12-07: RESOLVE Ph2b interim - 120 mg EP-104GI met primary (EoEHSS grade+stage vs placebo, 24 wk); DSQ -9.3 pts vs pbo; but placebo remission rose to 33% vs 46% at wk24 and a key biomarker narrowly missed; interim n=73 at wk24; 120 mg chosen, EOP2/Ph3 planning; stock -57 to -62%",
"sources": [
"https://www.rttnews.com/3720921/eupraxia-reports-positive-interim-phase-2b-results-for-ep-104gi-in-eoe-stock-down.aspx",
"https://www.finanztrends.de/news/eupraxia-pharmaceuticals-aktie-studienerfolg-ohne-applaus/",
"https://finviz.com/news/430486/eupraxia-pharmaceuticals-achieves-statistical-significance-in-the-primary-endpoint-and-in-multiple-secondary-endpoints-on-interim-analysis-of-its-resolve-2b-trial"
],
"changes": {
"pos": 0.2,
"peak_sales": 500000000,
"yrs_appr": 4,
"catalyst": "RESOLVE Ph2b full dataset and End-of-Phase-2 FDA meeting / Ph3 design (2027)",
"cat_date": "2027-06-30",
"rejudged": true,
"resolved_catalysts": [
"RESOLVE Ph2b interim (Dec 7 2026): primary met at 120 mg, but modest placebo-adjusted remission (46% vs 33% at wk24) and biomarker miss"
],
"eff_short_append": "Dec 7: Ph2b interim met primary at 120 mg (EoEHSS), but placebo remission 33% vs 46% at wk24; biomarker narrowly missed.",
"val_note": "Re-judged: positive but modest separation that narrows over time; proven local-steroid mechanism -> 20% to approval (Ph3 still needed). Peak cut to $500M: periodic endoscopic injection competing with Dupixent, Eohilia and oral steroids ~ 20-25K pts/yr at ~$20K net."
}
},
"CABA": {
"news": "2026-12-14: Voluntary pause of all RESET trials after a Grade 5 (fatal) event - adult antisynthetase-syndrome patient in RESET-Myositis developed Grade 1 CRS then rapidly progressive ICANS ~9 days post rese-cel; unusual pre-conditioning immune activation; batch met release specs; guidance withdrawn; no FDA hold disclosed",
"sources": [
"https://www.sec.gov/Archives/edgar/data/0001759138/000119312526495254/d179503dex991.htm",
"https://www.sec.gov/Archives/edgar/data/0001759138/000119312526495254/d179503d8k.htm"
],
"changes": {
"pos": 0.12,
"peak_sales": 700000000,
"yrs_appr": 4,
"catalyst": "Root-cause investigation outcome, regulator interaction and updated RESET plans/guidance (restart of dosing)",
"cat_date": "2027-03-31",
"rejudged": true,
"eff_short_append": "Dec 14: all RESET trials paused after fatal ICANS in a myositis patient; guidance withdrawn. Read-through: autologous CD19 CAR-T in autoimmunity (Kyverna KYV-101/miv-cel, BMS zola-cel, Novartis rapcabtagene) faces higher safety scrutiny; CD19 TCEs (Cullinan CLN-978) relatively favored.",
"val_note": "Fatal ICANS in a non-oncology population hits benefit-risk and timelines: pause + guidance withdrawal pushes registrational topline/BLA (was 2H27/1Q28) out ~1 year and raises odds of a clinical hold or label/REMS burden -> 12%. Peak cut to $0.7B: ~1,500 pts/yr at ~$450K as safety favors TCEs/no-conditioning competitors."
}
},
"CUE": {
"news": "No company-specific catalyst found for the Nov 18 +68% move; the only news in the window is the 2026-11-16 Q3 report (cash $57.9M; FDA cleared CUE-221 food-allergy IND; higher-exposure CSU work and half-life extension; ImmunoScape payment raised to $5.5M). Price-aggregator data for the window is inconsistent, so treat the move as unexplained/flow-driven",
"sources": [
"https://finviz.com/news/423599/cue-biopharma-reports-third-quarter-2026-financial-results-and-recent-business-highlights",
"https://kalkine.com.au/news/healthcare/after-hives-study-results-can-cue-biopharma-nasdaqcue-sustain-its-23-surge"
],
"changes": {
"catalyst": "CUE-221 food allergy Ph2 start (IND cleared) and higher-exposure CSU study / Ph2b-3 plan",
"cat_date": "2027-06-30",
"rejudged": false,
"val_note": "No new clinical data; PoS/peak unchanged. Catalyst updated: food-allergy IND is cleared (Q3 report), and the next step is the trial start rather than an announcement in Jan 2027."
}
},
"VXRT": {
"news": "No company-specific catalyst found for the Nov 30 +64% move (no data, deal, BARDA or financing news located); the only items are the 2026-11-05 Q3 report (cash $65.5M, runway into Q2 2027, COVID Ph2b topline mid-2027) and the 2026-12-10 stockholder-engagement update",
"sources": [
"https://biospace.com/press-releases/vaxart-provides-business-update-and-reports-third-quarter-2026-financial-results",
"https://www.biopharmawatch.com/news/VXRT/vaxart-stockholder-engagement-update"
],
"changes": {
"pos": 0.05,
"peak_sales": 250000000,
"yrs_appr": 6,
"rejudged": true,
"val_note": "Re-judged norovirus: 2nd-gen oral tablet has only Ph1 immunogenicity (blocking Ab +94-141%), no efficacy, and no funded Ph2b; cash runs only into Q2 2027 -> 5%. Peak: if approved, mostly older adults/travelers against Moderna's mRNA-1403 (Ph3 ahead) ~ 2.5M doses x ~$100 = ~$250M. Approval not before ~2032. Separately, the BARDA-funded COVID Ph2b (topline mid-2027) is the real near-term catalyst."
}
},
"MBX": {
"news": "2026-12-09: MBX 4291 (monthly GLP-1/GIP prodrug) 12-wk Ph1 obesity data: up to 10.6% mean weight loss vs 0.3% pbo, minimal GI AEs, no SAEs; Ph2b start 2H27; stock +62%. 2026-12-10: priced $400M offering, 5.27M shares at $76 (closes Dec 14; 789,750-share option)",
"sources": [
"https://www.panabee.com/news/mbx-biosciences-reports-10-6-weight-loss-in-mbx-4291-phase-1-trial",
"https://finviz.com/news/431607/mbx-biosciences-reports-positive-topline-12-week-results-from-ongoing-phase-1-trial-of-mbx-4291-in-adults-with-obesity-supporting-potential-for-once-monthly-dosing",
"https://www.rttnews.com/3722476/mbx-biosciences-prices-400-million-public-offering-to-support-clinical-development-programs.aspx"
],
"changes": {
"pos": 0.55,
"peak_sales": 1600000000,
"yrs_appr": 3,
"cash_add_usd": 376000000,
"shares_add": 5270000,
"catalyst": "Canvuparatide Ph3 oPTimize enrollment/topline; MBX 4291 Ph2b obesity start 2H 2027",
"cat_date": "2027-12-31",
"rejudged": true,
"resolved_catalysts": [
"MBX 4291 12-wk MAD data (Dec 9 2026): POSITIVE - up to 10.6% weight loss at 12 wks, well tolerated"
],
"eff_short_append": "Dec 9: MBX 4291 monthly GLP-1/GIP showed up to 10.6% weight loss at 12 wks with low GI AEs; Dec 10 raised $400M at $76.",
"val_note": "Re-judged canvuparatide: PTH replacement is validated (Ascendis' Yorvipath approved) and Ph2 Avail was clean (63% vs 31% responders, 90% 1-yr retention) -> Ph3 to approval 55%. Peak: ~80K US chronic hypopara pts + ex-US; weekly dosing could win ~8K pts at ~$200K net = ~$1.6B (vs Yorvipath, AZ eneboparatide). Approval ~2029. Obesity asset adds value not in this lead-program peak. cash_add = $400M gross less ~6% fees."
}
},
"IVA": {
"news": "2026-12-09: NATiV3 (n~1,009) topline delayed - liver-biopsy reads (FDA-agreed 2+1 pathologist process) 'cannot be reliably interpreted', found after a small team was unblinded; not safety-related; FDA to be consulted on re-reads (incl. AI pathology); timeline update Q1 2027; cash runway through end-Q2 2027; EUR55M debt tranche needs a positive primary and must be drawn by Feb 15 2027; stock -84%",
"sources": [
"https://www.fiercebiotech.com/biotech/inventiva-delays-phase-3-mash-readout-over-uninterpretable-biopsy-readings",
"https://www.tikr.com/blog/inventiva-sinks-85-on-delayed-mash-trial-results-biopsy-reads-cannot-be-reliably-interpreted",
"https://www.hcplive.com/view/lanifibranor-nativ3-topline-results-delayed-over-unreliable-biopsy-readings",
"https://statnews.com/2026/12/08/inventina-mash-lanifibranor-clnical-trial-failure"
],
"changes": {
"pos": 0.12,
"peak_sales": 2000000000,
"yrs_appr": 3,
"catalyst": "Q1 2027 update on FDA-agreed NATiV3 biopsy re-read plan and topline timing; topline possibly mid-2027; EUR55M debt tranche deadline Feb 15 2027",
"cat_date": "2027-03-31",
"rejudged": true,
"resolved_catalysts": [
"NATiV3 Ph3 topline (guided Q4 2026): NOT delivered - biopsy reads unreliable; delayed to 2027"
],
"eff_short_append": "Dec 9: NATiV3 biopsy reads 'cannot be reliably interpreted' after partial unblinding; topline delayed, runway only to end-Q2 2027. Read-through: raises doubt about histology endpoints in other biopsy-based MASH Ph3s (GSK efimosfermin, Novo/Akero efruxifermin, Roche/89bio pegozafermin); Madrigal (+7%) benefits competitively.",
"val_note": "A strong drug effect would usually survive reader noise, so finding the reads uninterpretable after unblinding implies no robust fibrosis separation. Post-unblinding re-reads face FDA skepticism, and the trial may not be financed through readout -> 12%. Peak cut to $2.0B: even if approvable, a modest effect is an oral add-on behind semaglutide and resmetirom (~100K pts at ~$20K net)."
}
},
"CAPR": {
"news": "2026-11-20: second CRL for deramiocel - FDA cited 'serious clinical trial data integrity deficiencies' in HOPE-3 (post-hoc SAP changes, blinding violations) making the data unreliable; the -80% move is this event (already in inputs). 2026-12-01 call: Capricor disagrees and plans a Type A meeting and possibly formal dispute resolution; 2026-12-08 preprints: PUL2.0 significant in 169/190 re-analyses; job cuts reported",
"sources": [
"https://www.fiercebiotech.com/biotech/capricor-weathers-second-dmd-cell-therapy-snub-fda-alleges-serious-data-integrity-concerns",
"https://www.neurologylive.com/view/fda-issues-second-complete-response-letter-deramiocel-dmd",
"https://www.rttnews.com/3721476/capricor-therapeutics-capr-reports-consistent-deramiocel-benefit-across-190-hope-3-re-analyses.aspx?type=alleco",
"https://finviz.com/news/428035/capricor-therapeutics-to-host-conference-call-to-provide-deramiocel-program-update"
],
"changes": {
"catalyst": "Type A meeting with FDA on second CRL / possible formal dispute resolution",
"cat_date": "2027-03-31",
"rejudged": false,
"resolved_catalysts": [
"Deramiocel PDUFA (Nov 22 2026): CRL issued Nov 20 - HOPE-3 data integrity deficiencies"
],
"eff_short_append": "Nov 20: second CRL citing HOPE-3 data integrity deficiencies (post-hoc SAP changes, blinding violations); Capricor seeking Type A meeting / dispute resolution.",
"val_note": "The second CRL is already reflected (pos 5%, stage CRL); confirmed and kept. Data-integrity findings are rarely fixed by re-analysis - a new trial is likely. Only the stale PDUFA catalyst is replaced."
}
}
}''')
def qlab(d):
    y, m = int(d[:4]), int(d[5:7]); return f"{(m-1)//3+1}Q{str(y)[2:]}"
STOP = set('the and for of in on a to with data ph1 ph2 ph3 phase topline fda q4 4q26 2026 2027 by vs'.split())
def toks(s): return {w for w in re.findall(r'[a-z0-9-]{3,}', (s or '').lower()) if w not in STOP}
D = json.load(open(path)); n = 0
for r in D:
    e = EV.get(r['ticker'])
    if not e: continue
    c = dict(e['changes']); n += 1
    for k in ('pos', 'peak_sales', 'pos_comm', 'yrs_appr', 'stage', 'val_note'):
        if k in c: r[k] = c[k]
    if 'peak_sales' in c or 'pos' in c: r['probadj_sales'] = (r.get('peak_sales') or 0) * (r.get('pos') or 0)
    if c.get('catalyst'):
        r['catalyst'] = c['catalyst']
        if c.get('cat_date'): r['cat_date'] = c['cat_date']; r['cat_timing'] = qlab(c['cat_date'])
    elif c.get('cat_date'): r['cat_date'] = c['cat_date']
    if c.get('eff_short_append'):
        es = r.get('eff_short') or ''
        if c['eff_short_append'][:40] not in es: r['eff_short'] = (es.rstrip() + ' ' + c['eff_short_append']).strip()
    inp = r.setdefault('inputs', {})
    if c.get('cash_add_usd'): r['cash'] = (r.get('cash') or 0) + c['cash_add_usd']
    if c.get('debt_add_usd'): r['debt'] = (r.get('debt') or 0) + c['debt_add_usd']
    if c.get('shares_add') and inp.get('fd_shares_m'):
        inp['fd_shares_m'] = round(inp['fd_shares_m'] + c['shares_add'] / 1e6, 4); r['mc'] = r['price'] * inp['fd_shares_m'] * 1e6
    for nm, pv in (c.get('program_pos') or {}).items():
        for p in r.get('programs') or []:
            if p.get('name') == nm: p['pos'] = pv
    for txt in c.get('resolved_catalysts') or []:
        hit = None
        for x in r.get('cat_sched') or []:
            if x.get('st') != 'done' and len(toks(x.get('e')) & toks(txt)) >= 2: hit = x; break
        if hit: hit['st'] = 'done'; hit['e'] = (hit['e'] + ' — ' + txt.split(':', 1)[-1].strip())[:220]
        else: (r.setdefault('cat_sched', [])).append({'t': 'done', 'e': txt[:220], 's': TODAY, 'd': TODAY, 'lab': 'Dec 14', 'p': 3, 'st': 'done'})
    if c.get('lead_failed'): r['effsig'] = 1
    if c.get('rejudged') or (r.get('inp_review') and ('pos' in c or 'peak_sales' in c)):
        r.pop('inp_review', None); r['inp_review_done'] = TODAY
    r['inputs_reviewed'] = TODAY; r['last_verified'] = TODAY
    inp['date'] = TODAY; inp['events'] = ('Dec 14 2026 check: ' + (e.get('news') or ''))[:600]
# Dec 1 2026 universe review wrote its review date into inp_review instead of inp_review_done; those inputs were judged then.
m = 0
for r in D:
    v = r.get('inp_review')
    if isinstance(v, str) and re.match(r'2026-\d\d-\d\d$', v): r['inp_review_done'] = v; r.pop('inp_review'); m += 1
json.dump(D, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
print('patched', n, 'names; moved', m, 'dated inp_review flags to inp_review_done')
