"""Dec 2 2026 one-liner stress test: every call now comes from the model. The 74 manual call overrides are removed and the
view behind each is written into the judged inputs instead (PoS, peak sales, launch odds, sales multiple, other programs, a
judged no-short reason, or a pending deal). Run once: python3 scripts/patch_inputs_2026-12-02.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
P = {
 # longs the take argues, with inputs that carry the argument
 "CRVS": dict(pos=0.30, programs=[{"name":"Soquelitinib in atopic dermatitis (Ph2, 200 pts)","peak":2.5e9,"pos":0.25,"y":5},
          {"name":"Other T-cell diseases (asthma, HS, alopecia): ITK sits upstream of Th2/Th17","peak":2.0e9,"pos":0.08,"y":7}],
          val_note="ITK is upstream of Th2 and Th17 signalling, so one oral drug can reach several T-cell diseases; AD Ph2 odds 25%, others 8%."),
 "KURA": dict(peak_sales=900e6, pos_comm=0.55, val_note="Komzifti is winning most new NPM1 starts; peak raised to $900M (relapsed + KMT2A), frontline combos on top."),
 "PHAR": dict(rev_q=96e6, peak_sales=650e6, pos_comm=0.6, ps_mult=3.0, programs=[{"name":"Leniolisib in CVID with immune dysregulation (Ph3 planned; >13K US pts)","peak":900e6,"pos":0.35,"y":4}],
          val_note="Revenue ~$385M/yr (Ruconest + Joenja) at 3x; CVID Ph2 positive Nov 30 2026, Ph3 at 35% odds for a ~26x larger population than APDS."),
 "INBX": dict(programs=[{"name":"INBRX-106 (OX40) + pembro, 1L head and neck (cORR 48% vs 27%)","peak":1.5e9,"pos":0.2,"y":4}]),
 "PVLA": dict(programs=[{"name":"QTORIN rapamycin in cutaneous venous malformations and other mTOR skin diseases","peak":800e6,"pos":0.4,"y":4}]),
 "VSTM": dict(pos=0.30, peak_sales=2.5e9, val_note="G12D is ~35-40% of pancreatic cancer plus colorectal and lung; 41% response in 2L pancreatic; Ph3 odds 30%."),
 "CADL": dict(pos=0.25, val_note="After the Nov 23 FDA minutes (missing biopsies), approval odds cut to 25%; the stock trades near cash."),
 "VIR": dict(pos=0.60, val_note="Three-way race in hepatitis delta (Hepcludex approved, Mirum Ph3 won); odds 60%."),
 "IFRX": dict(pos=0.15, val_note="Avacopan (Tavneos) already validated C5aR1 in ANCA vasculitis; a more potent oral C5aR1 drug at cash gets 15% odds."),
 # views the old inputs overstated
 "ELVN": dict(), "KARD": dict(), "ENTX": dict(), "OBX": dict(),
 "AGEN": dict(pos=0.15, val_note="Uncontrolled neoadjuvant data, a prior FDA refusal and going-concern language: odds 15%."),
 "ENGN": dict(pos=0.30, peak_sales=120e6, val_note="24% 12-month CR trails cretostimogene and TAR-200: a small share at best."),
 "CELC": dict(pos_comm=0.55), "FTH": dict(pos=0.10), "BBOT": dict(pos=0.07), "TNYA": dict(pos=0.06), "GOSS": dict(pos=0.07),
 "PMVP": dict(peak_sales=120e6, val_note="TP53 Y220C is ~1% of solid tumors; ovarian first: peak $120M."),
 "CHRS": dict(pos_comm=0.30), "KOD": dict(peak_sales=3.5e9, val_note="Third long-acting wet AMD entrant: peak cut to $3.5B."),
 "FBIO": dict(peak_sales=150e6, pos_comm=0.30), "TLSA": dict(pos=0.12), "PRME": dict(pos=0.20),
 "MLTX": dict(pos=0.45, peak_sales=1.0e9, val_note="VELA-2 missed its primary and HiSCR75 only matches Bimzelx: odds 45%, peak $1B."),
 "CUE": dict(pos=0.08), "PYPD": dict(peak_sales=120e6, pos_comm=0.35), "CRMD": dict(ps_mult=1.0, val_note="DefenCath's add-on payment period ends, so today's earnings fall; valued at 1x sales."),
 "SIGA": dict(ps_mult=2.0), "KMDA": dict(ps_mult=2.0), "AMRN": dict(ps_mult=0.8), "HRMY": dict(ps_mult=1.5),
 "BIOA": dict(pos=0.04), "AVXL": dict(pos=0.01), "VYGR": dict(pos=0.02), "ATHE": dict(pos=0.18),
 "CING": dict(peak_sales=80e6, pos_comm=0.30), "NRXP": dict(peak_sales=60e6, pos_comm=0.30), "VNDA": dict(peak_sales=300e6, pos_comm=0.30),
 "CUVL": dict(pos_comm=0.30), "MDWD": dict(pos=0.30), "IRWD": dict(pos=0.20), "ZVRA": dict(pos_comm=0.40), "XBIT": dict(pos=0.05),
 "VKTX": dict(peak_sales=1.2e9, val_note="A late, undifferentiated incretin: peak $1.2B."),
 # judged reasons not to short (the take says why)
 "ZYME": dict(no_short="royalty floor from an approved, growing drug"), "BBIO": dict(no_short="three approvals and a growing launch"),
 "ERAS": dict(no_short="62% response in G12X lung cancer: holders will not sell"), "ANL": dict(no_short="first human pan-RAS data in 1H 2027 could surprise"),
 "ACRS": dict(no_short="funded to 2029 with a lichen planus Ph2b"), "COLL": dict(no_short="profitable and cash-generative"),
 "ATTO": dict(no_short="82% vs 22% itch response in Ph1b"), "FHTX": dict(no_short="trades at cash"),
 "DRTS": dict(no_short="strong pancreatic local-control data and a device pathway"),
 "INSM": dict(deal="Sanofi $175 cash"),
}
D = json.load(open(root / "data/data.json")); B = {r["ticker"]: r for r in D}
for r in D: r.pop("call_override", None)
for t, kv in P.items():
    r = B[t]
    for k, v in kv.items(): r[k] = v
    r["inp_review_done"] = 1
json.dump(D, open(root / "data/data.json", "w"), separators=(",", ":"), ensure_ascii=False)
print("updated", len(P), "names; overrides removed")
