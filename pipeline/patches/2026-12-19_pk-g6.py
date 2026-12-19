"""Dec 19 2026 peak arithmetic, group pk-g6: ABVX ANIK AVLN CELC CTY EQ HROW IRWD LRMR NBIX ORKA QTTB SLBT TRAX VXRT.
Sets r.peak_build (pool x elig x share x net price [x compliance], each with its source) for the lead program, and
corrects peak_sales / net_price / peak_basis where the sourced arithmetic disagrees with the stored number.
Region and price match: US+EU5 pools use a blended US/EU net price stated in price_what. Idempotent."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
p = root / "data/data.json"; D = json.load(open(p)); R = {r["ticker"]: r for r in D}
REV = "2026-12-19"

S = {
 "IBD": "https://doi.org/10.1053/j.gastro.2023.07.003",          # Lewis 2023 Gastroenterology: 2.39M US with IBD
 "IPF": "https://doi.org/10.1016/S2213-2600(14)70101-8",         # Raghu 2014 Lancet Respir Med: IPF 494.5/100K in US 65+
 "DED": "https://doi.org/10.1016/j.ajo.2017.06.033",             # Farrand 2017 AJO: ~16.4M US adults diagnosed DED
 "AA": "https://doi.org/10.2147/CCID.S245649",                   # Benigno 2020: AA 0.21%, moderate-severe 0.09% of US adults
 "GBM": "https://doi.org/10.1093/neuonc/noae145",                # CBTRUS 2017-2021 report: GBM 13.9% of all CNS tumors
 "SBS": "https://www.biospace.com/ironwood-late-breaker-oral-presentation-at-digestive-disease-week-reinforces-potential-of-once-weekly-apraglutide-for-adults-with-short-bowel-syndrome-with-intestinal-failure-sbs-if",
 "SKY": "https://www.drugdiscoverytrends.com/reata-sets-370000-annual-cost-for-new-nerve-disorder-drug/",
 "GATTEX": "https://www.drugs.com/price-guide/gattex",
 "OFEV": "https://www.drugs.com/price-guide/ofev",
 "SKYRIZI": "https://www.drugs.com/price-guide/skyrizi",
 "ITOVEBI": "https://www.drugs.com/price-guide/itovebi",
 "LITFULO": "https://cdn.pfizer.com/pfizercom/products/vtprescribers/long/LITFULOVTPriceDisclosureLongForm01042024.pdf",
}

UC_POOL = dict(pool=2100000, pool_what="people living with UC, US+EU5 (US ~1.2M, about half of 2.39M IBD; EU5 ~0.9M)",
               pool_src=S["IBD"] + " (US IBD 2.39M; UC ~half and EU5 ~0.9M judged)",
               elig=0.29, elig_what="moderate-to-severe on or eligible for advanced therapy (~350K US + ~260K EU5)",
               elig_src="judged: ~30% of UC is moderate-to-severe and advanced-therapy eligible")
UC_PRICE = dict(price=42700, per="year", region="US+EU5",
                price_what="blend of ~$55K US net (Rinvoq/Zeposia class after ~40% rebates) and ~$18K EU5")

B = {
 "ABVX": dict(UC_POOL, share=0.105, share_why="first oral miR-124 drug, best oral maintenance data; vs JAKs, S1Ps, biologics (US 12%, EU 8%)",
              **UC_PRICE, price_src="judged: oral advanced UC class (Rinvoq, Zeposia, Velsipity) lists ~$80-90K/yr US; ~40% net discount; EU ~1/3 of US"),
 "EQ": dict(UC_POOL, share=0.025, share_why="Phase 1 oral AhR agent; late entrant behind obefazimod, JAKs, S1Ps, TL1A",
            **UC_PRICE, price_src="judged: oral advanced UC class lists ~$80-90K/yr US (Rinvoq, Zeposia); ~40% net discount; EU ~1/3 of US",
            note="Stored net price was $100K, above any oral UC drug's net; now the same blended $42.7K as ABVX"),
 "ANIK": dict(pool=32500000, pool_what="US adults with osteoarthritis (living)", pool_src="https://www.cdc.gov/arthritis/osteoarthritis/index.html (CDC: ~32.5M US adults)",
              elig=0.10, elig_what="knee OA patients getting intra-articular injections in a year", elig_src="judged: ~3M+ US knee OA patients get HA/steroid injections yearly",
              share=0.033, share_why="single HA+steroid shot (~100K/yr) vs cheap generic steroid, Zilretta, HA (Monovisc)",
              price=1500, per="course", price_what="one injection; premium to Monovisc/Zilretta (~$1-1.5K)", price_src="judged: comparator Zilretta and Monovisc single injections cost ~$1-1.5K",
              region="US"),
 "AVLN": dict(pool=290000, pool_what="people living with IPF or progressive pulmonary fibrosis, US+EU5 (~140K US, ~150K EU5)",
              pool_src="https://www.nhlbi.nih.gov/health (pool table); US IPF 494.5/100K in Medicare 65+: " + S["IPF"],
              elig=0.6, elig_what="diagnosed and treated with an antifibrotic", elig_src="judged: ~40% of IPF/PPF patients go untreated",
              share=0.06, share_why="inhaled pirfenidone vs Ofev, generic oral pirfenidone, nerandomilast",
              price=60000, per="year", price_what="blend: ~$90K US net (Ofev lists ~$162K/yr; generic pirfenidone caps it) and ~$30K EU5",
              price_src="judged: comparator Ofev lists $13,475 for 60 x 150mg (one month) (" + S["OFEV"] + ")", region="US+EU5",
              note="Old basis put a $150K US price on a US+EU5 pool"),
 "CELC": dict(pool=110000, pool_what="new 2L+ HR+/HER2- metastatic breast cancer patients a year, US+EU5", pool_src="https://seer.cancer.gov/statfacts/html/breast.html (pool table hr_mbc: US ~50K, EU5 ~60K)",
              elig=0.6, elig_what="PIK3CA wild-type (the mutant cohort is a separate program)", elig_src="judged: ~40% of HR+/HER2- mBC carry PIK3CA mutations",
              share=0.25, share_why="HR ~0.24 in WT, NCCN Category 1; weekly IV the drag; vs everolimus, ADCs, oral SERDs",
              price=120000, per="year", compliance=0.8, price_what="blend: ~$200K US net (Itovebi lists ~$304K/yr) and ~$70K EU5",
              price_src="judged: comparator Itovebi lists $23,360 per 28 days (" + S["ITOVEBI"] + ")", region="US+EU5",
              note="compliance = ~0.8 years on drug per patient"),
 "CTY": dict(pool=6000000, pool_what="US adults on long-term oral anticoagulation (AF and extended VTE), living",
             pool_src="judged: CDC projects 12.1M US AF by 2030 (https://www.cdc.gov/heart-disease/about/atrial-fibrillation.html), ~half anticoagulated; VTE up to 900K/yr (https://www.cdc.gov/blood-clots/data-research/facts-stats/index.html)",
             share=0.10, share_why="twice-yearly FXI siRNA vs DOACs; bleeding edge unproven (OCEANIC-AF failed)",
             price=5000, per="year", price_what="Eliquis WAC ~$7K/yr less ~30% rebates; siRNA priced near parity",
             price_src="judged: comparator Eliquis lists ~$600 per month (drugs.com price guide)", region="US",
             note="First Ph2 is TKA prophylaxis (small, one-off); the peak assumes the chronic AF/VTE label the FXI class targets"),
 "HROW": dict(pool=16400000, pool_what="US adults with diagnosed dry eye disease (living)", pool_src=S["DED"],
              elig=0.18, elig_what="on a branded prescription dry-eye drug (~3M)", elig_src="judged: ~3M US on Restasis/Xiidra/Cequa/Miebo/Vevye",
              share=0.09, share_why="~270K at peak; Q3 2026 $39.7M (+35% q/q, ~$159M run-rate) vs Restasis generics, Xiidra, Miebo",
              price=1500, per="year", price_what="net per patient-year after rebates and partial refills (~3-4 bottles/yr)",
              price_src="judged: Q3 2026 VEVYE sales $39.7M imply ~$1.5K/patient-year at ~100K patients; branded cyclosporine lists ~$600-800/month",
              region="US"),
 "IRWD": dict(pool=18000, pool_what="adults with SBS-IF, US+Europe+Japan (living)", pool_src=S["SBS"],
              share=0.11, share_why="third weekly GLP-2 behind Gattex (daily) and glepaglutide; ~2K patients",
              price=300000, per="year", price_what="blend: ~$400K US net (Gattex lists ~$578K/yr) and ~$200K EU/JP",
              price_src="judged: comparator Gattex lists up to $48,132 per 30-vial kit (" + S["GATTEX"] + ")", region="US+EU+JP"),
 "LRMR": dict(pool=15000, pool_what="people with Friedreich ataxia, US (~5K) + EU (~10K), living",
              pool_src=S["SKY"] + " (~5,000 US); EU at ~1 in 50,000 (https://rarediseases.org/rare-diseases/)",
              share=0.12, share_why="frataxin replacement, daily SC; Skyclarys the incumbent; anaphylaxis risk",
              price=250000, per="year", price_what="blend: ~$330K US net (Skyclarys WAC $370K) and ~$200K EU",
              price_src="judged: comparator Skyclarys WAC $370K/yr (" + S["SKY"] + ")", region="US+EU"),
 "NBIX": {"skip": "peak_sales is today's three-product run-rate (INGREZZA, CRENESSITY, VYKAT XR; $1.12B in Q3 2026), not one lead indication; osavampator is valued as its own program"},
 "ORKA": dict(pool=15600000, pool_what="people living with psoriasis, US+EU5 (~7.6M US, ~8M EU5)", pool_src="https://www.aad.org/media/stats-numbers (pool table: ~7.5M+ US)",
              elig=0.2, elig_what="moderate-to-severe plaque psoriasis", elig_src="judged: ~20% of psoriasis is moderate-to-severe (AAD)",
              share=0.03, share_why="1-2 doses/yr IL-23p19; ~20% of IL-23 class use; 5th IL-23 vs Skyrizi, Tremfya",
              price=41900, per="year", price_what="blend: ~$55K US net (Skyrizi ~$101K/yr list) and ~$20K EU5",
              price_src="judged: comparator Skyrizi 150mg lists $23,293 per dose, q12w (" + S["SKYRIZI"] + ")", region="US+EU5"),
 "QTTB": dict(pool=480000, pool_what="adults with moderate-to-severe alopecia areata, US+EU5 (US 0.09% of adults ~235K)", pool_src=S["AA"] + " (EU5 at the same prevalence)",
              share=0.04, share_why="injectable IL-7R behind oral JAKs (Olumiant, Litfulo, Leqselvi)",
              price=35000, per="year", price_what="blend: ~$45K US net (Litfulo WAC ~$59K/yr) and ~$20K EU5",
              price_src="judged: comparator Litfulo WAC $4,523 per 28 capsules (" + S["LITFULO"] + ")", region="US+EU5"),
 "SLBT": dict(pool=13000, pool_what="new glioblastoma cases a year, US", pool_src=S["GBM"] + " (CBTRUS: GBM 13.9% of ~95K CNS tumors a year)",
              elig=0.5, elig_what="recurrent GBM fit for cell therapy", elig_src="judged: about half are fit enough at recurrence",
              share=0.1, share_why="preclinical γδ-T platform; no approved cell therapy in GBM",
              price=350000, per="course", price_what="one-time cell therapy; CAR-T lists ~$450-500K, ~25% net discount",
              price_src="judged: comparator Yescarta/Kymriah list ~$450-500K per infusion", region="US",
              note="Preclinical platform; GBM is the stated emerging focus"),
 "TRAX": dict(pool=2500000, pool_what="people with diagnosed celiac disease, US+EU5 (~1M US, ~1.5M EU5)", pool_src="https://www.niddk.nih.gov/health-information/health-statistics (pool table; ~1% have celiac, ~30% diagnosed)",
              elig=0.25, elig_what="ongoing symptoms or villous atrophy despite a gluten-free diet", elig_src="judged: ~20-30% of diagnosed celiac patients do not respond fully to the diet",
              share=0.12, share_why="first disease-modifying drug; injectable; no agreed registrational endpoint",
              price=30000, per="year", price_what="blend: ~$40K US net and ~$20K EU5; no approved comparator",
              price_src="judged: comparator Dupixent (EoE/atopic) lists ~$45K/yr US; first-in-class GI biologic", region="US+EU5",
              note="Old basis put a $60K US price on a US+EU pool"),
 "VXRT": dict(pool=60000000, pool_what="US adults aged 65+ (vaccine target group)", pool_src="judged: US Census 2020 counted 55.8M aged 65+, ~60M by 2026",
              share=0.035, share_why="~2.1M vaccinated a year; oral tablet, but Moderna mRNA-1403 likely first",
              price=120, per="course", price_what="per vaccination; RSV vaccines list ~$300, a norovirus tablet judged lower",
              price_src="judged: comparator Arexvy/Abrysvo RSV vaccines list ~$280-300 a dose (CDC vaccine price list)", region="US",
              note="CDC: norovirus causes ~19-21M US illnesses a year (https://www.cdc.gov/norovirus/data-research/index.html)"),
}

FIX = {
 "AVLN": {"peak_sales": 630000000.0, "net_price": 60000,
          "peak_basis": "IPF+PPF ~290K US+EU5; 60% treated x 6% inhaled pirfenidone x $60K blended net"},
 "ABVX": {"peak_basis": "UC 2.1M US+EU5 x 29% advanced-therapy x 10.5% x $42.7K blended (US $55K/EU $18K)"},
 "EQ": {"net_price": 55000, "peak_basis": "UC 2.1M US+EU5 x 29% advanced-therapy x 2.5% x $42.7K blended net (judged)"},
 "ANIK": {"peak_basis": "32.5M US OA x 10% knee injections x 3.3% (~100K) x $1.5K per injection"},
 "CELC": {"peak_basis": "2L+ HR+/HER2- ~110K/yr US+EU5 x 60% WT x 25% x 0.8 yr x $120K blended"},
 "CTY": {"peak_basis": "~6M US on chronic anticoagulation (AF/VTE) x 10% x $5K net (judged; first Ph2 is TKA)"},
 "HROW": {"peak_basis": "16.4M US dry eye x 18% on Rx x 9% (~270K) x $1.5K net; Q3 2026 run-rate ~$159M"},
 "IRWD": {"peak_basis": "SBS-IF ~18K US+EU+JP x 11% (~2K) x $300K blended net = $0.6B"},
 "LRMR": {"peak_basis": "Friedreich ataxia ~15K US+EU x 12% (1.8K) x $250K blended; Skyclarys the incumbent"},
 "ORKA": {"peak_basis": "Psoriasis 15.6M US+EU5 x 20% mod-severe x 3% x $41.9K blended net"},
 "QTTB": {"net_price": 35000, "peak_basis": "Mod-severe AA ~480K US+EU5 x 4% (~19K) x $35K blended net; behind oral JAKs"},
 "SLBT": {"peak_basis": "US GBM ~13K/yr x 50% recurrent-fit x 10% x $350K per course (judged; preclinical)"},
 "TRAX": {"net_price": 30000, "peak_basis": "Celiac 2.5M diagnosed US+EU5 x 25% non-responsive x 12% x $30K blended"},
 "VXRT": {"peak_basis": "60M US aged 65+ x 3.5% vaccinated a year x $120 net per dose (judged)"},
}

for t, b in B.items():
    r = R[t]
    r["peak_build"] = b
    for k, v in FIX.get(t, {}).items(): r[k] = v
    r["inputs_reviewed"] = REV
json.dump(D, open(p, "w"), ensure_ascii=False)
print("pk-g6 peak_build set:", len(B))
