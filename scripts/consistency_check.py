"""Data consistency check (Dec 17 2026) -> data/consistency.json.
Why: Replimune showed 'Approved' with 50% odds and a works value under its cap, and free-text notes kept quoting old caps,
odds and outcomes after the live numbers moved. This script lists every place where the stored inputs disagree with each
other, so the weekly run (and the digest) surfaces them instead of the PM finding them on a card.
Checks (severity high / med / low):
  launch_odds        approved/commercial lead with no judged launch odds (pos_comm): the model uses the 50% default
  failed_not_applied efficacy/stage text says the lead failed or was discontinued, but the odds were not cut
  pdufa_vs_stage     a PDUFA marked done/approved while the stage is still Filed; approved but a PDUFA still ahead
  text_cap / text_cash / text_peak  a free-text field quotes a cap / cash / peak more than 30% off the live number
  text_odds          a free-text field quotes 'our' odds more than 10 points off the live PoS
  call_words         a text field argues the opposite side of the current call
  truncated          stored text that ends mid-word, with an ellipsis or an open parenthesis
  peak_build         patients x net price more than 25% off the peak sales we use
  peak               peak fails a plausibility check: patients vs the eligible pool, one-time therapy pool use, price range, no basis (scripts/peak_check.py)
  next_cat_past      the next catalyst's window has already closed
  next_cat_due       the next catalyst's guided window closes within 7 days with no result (Dec 28 2026)
  next_cat_none      a long/short call with no dated upcoming event (Dec 28 2026)
  market_gap         a long/short call 20+ points from the price's odds with no written reason (why_mkt) (Dec 28 2026)
  stale_inputs       the stale scan holds the name out (news after our inputs)
  alias_dup          a pipeline program that is the lead under another name, not folded on the card
  garbled_number     numbers split by a stray space ('n=2, 221')
Run: python3 scripts/consistency_check.py   (after stale_scan.py in scripts/weekly.py)"""
import json, re, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
D = [r for r in json.load(open(root / "data/data.json")) if r.get("ta") not in ("Acquired / Inactive", "Acquired")]
TH = json.load(open(root / "data/theses.json")).get("theses", {})
ST = (json.load(open(root / "data/stale-flags.json")) if (root / "data/stale-flags.json").exists() else {}).get("flags", {})
AL = json.load(open(root / "data/drug-aliases.json")) if (root / "data/drug-aliases.json").exists() else {}
PA = json.load(open(root / "data/pipeline_assets.json")).get("assets", []) if (root / "data/pipeline_assets.json").exists() else []
TODAY = dt.date.today().isoformat()
import glob as _g
_ef = sorted(p for p in _g.glob(str(root / "data/expect/20*.json")))
EXP = {x["t"]: x for x in json.load(open(_ef[-1]))["rows"]} if _ef else {}
out = []
def add(t, check, sev, detail, fields): out.append({"t": t, "check": check, "severity": sev, "detail": detail, "fields": fields})
NUM = r"\$\s?(\d+(?:\.\d+)?)\s?([BbMm])\b"
def val(m): return float(m.group(1)) * (1e9 if m.group(2).lower() == "b" else 1e6)
# a number counts only when the word sits right next to it: "$1.2B cap", "cap of $1.2B", "at $1.2B (", "$625M cash",
# "cash of $625M", "$1.2B peak", "peak sales of $1.2B" (historic raises, targets and deal sizes are not matched)
PAT = {
    "cap": [NUM + r"\s+(?:market\s+)?cap\b", r"\b(?:market\s+)?cap(?:italization)?\s+(?:of\s+|is\s+|at\s+)?(?:~|about\s)?" + NUM, r"\bAt\s+(?:~|about\s)?" + NUM + r"(?=\s*(?:\(|,|with|vs|against|the|on))"],
    "cash": [NUM + r"\s+(?:of\s+)?(?:net\s+)?cash\b(?!\s+(?:burn|raise|upfront|payment))", r"\b(?:net\s+)?cash\s+(?:of\s+|is\s+)?(?:~|about\s)?" + NUM + r"(?!\s*(?:raise|upfront|/q|a quarter|per quarter))"],
    "peak": [NUM + r"\s+(?:US\s+|WW\s+|global\s+)?peak\b", r"\bpeak(?:\s+sales)?\s+(?:of\s+|is\s+|at\s+)?(?:~|about\s)?" + NUM],
}
def found(kind, s): return [(val(m), m.group(0)) for p in PAT[kind] for m in re.finditer(p, s, re.I)]
TXT = ["val_note", "val_risk", "call_reason", "pitch", "ol_sum", "peak_basis", "value_driver", "sci_risk"]
LONGC, SHORTC = ("LONG", "STRONG BUY"), ("SHORT", "STRONG SHORT")
assets_by_t = {}
for a in PA: assets_by_t.setdefault(a.get("ticker"), []).append(a)
for r in D:
    t = r["ticker"]; st = str(r.get("stage") or ""); call = str(r.get("call") or "").upper()
    th = TH.get(t, {}); texts = {k: str(r.get(k) or "") for k in TXT}
    for k in ("th_view", "th_miss", "th_cat"): texts[k] = re.sub(r"<[^>]+>", " ", str(th.get(k) or ""))
    eff = str(r.get("efficacy") or "") + " " + str(r.get("stage_full") or "")
    # launch odds
    if re.match(r"Approved|Commercial|Marketed", st) and not isinstance(r.get("pos_comm"), (int, float)):
        rq = r.get("rev_q"); run = 4 * rq if isinstance(rq, (int, float)) and rq > 0 else 0; pk = r.get("peak_sales") or 0
        if not (pk and run >= .7 * pk):
            add(t, "launch_odds", "med" if call in LONGC + SHORTC else "low",
                f"{st}: launch odds not judged (model uses 50%); run-rate ${run/1e6:.0f}M vs peak ${pk/1e6:.0f}M", ["pos_comm"])
    # failed lead not applied
    lead = re.split(r"[\s(—,/-]", str(r.get("drug") or ""))[0].lower()
    for sent in re.split(r"(?<=[.;|])\s+", eff):
        if lead and len(lead) > 3 and lead in sent.lower() and re.search(r"\b(FAILED|did not meet|missed (?:its|the) primary|discontinued(?! (?:after|in)))\b", sent, re.I) \
                and not re.search(r"discontinuations?\b|met (?:its|the) primary|positive", sent, re.I) and (r.get("pos") or 0) > .2 and not str(r.get("inputs_reviewed") or ""):
            add(t, "failed_not_applied", "high", f"lead text says '{sent.strip()[:90]}' but odds are {r.get('pos')}", ["efficacy", "pos"]); break
    # PDUFA vs stage
    cs = r.get("cat_sched") or []
    if st.startswith("Filed") and any(re.search(r"PDUFA|approv", str(e.get("e")), re.I) and e.get("st") == "done" and re.search(r"approv", str(e.get("e")) + str(e.get("out") or e.get("note") or ""), re.I) for e in cs):
        add(t, "pdufa_vs_stage", "high", "a PDUFA/approval is marked done but the stage is still Filed", ["stage", "cat_sched"])
    if re.match(r"Approved", st):
        drug = str(r.get("drug") or "").split(" ")[0].lower()
        ahead = [e for e in cs if e.get("st") == "up" and re.search(r"PDUFA", str(e.get("e"))) and drug and drug in str(e.get("e")).lower()]
        if ahead: add(t, "pdufa_vs_stage", "low", f"approved but a PDUFA for {drug} is still ahead ({ahead[0].get('lab')}): new indication?", ["cat_sched"])
    # free-text numbers vs live
    mc, cash, pk, pos = r.get("mc"), r.get("cash"), r.get("peak_sales"), r.get("pos")
    for k, s in texts.items():
        if not s: continue
        for kind, live, tol, sev in (("cap", mc, .3, "med"), ("cash", cash, .4, "low"), ("peak", pk, .3, "med")):
            if not live or (kind == "peak" and k not in ("val_note", "peak_basis", "value_driver", "call_reason", "pitch", "ol_sum", "th_view", "th_miss")): continue
            for v, raw in found(kind, s):
                if abs(v / live - 1) > tol: add(t, "text_" + kind, sev, f"{k} says '{raw}'; live {kind} ${live/1e6:,.0f}M", [k]); break
        for m in re.finditer(r"(?:we (?:use|have|see|put|give)|our)\s+(?:~|about\s)?(\d{1,3})%", s, re.I):
            if isinstance(pos, (int, float)) and abs(int(m.group(1)) / 100 - pos) > .10 and not re.search(r"weight|share|stake|of (?:the )?(?:book|nav|fund)", s[m.end():m.end() + 25], re.I):
                add(t, "text_odds", "med", f"{k} says {m.group(0)}; live odds {round(pos*100)}%", [k])
    # call words
    for k in ("call_reason", "pitch", "ol_sum", "th_view"):
        s = texts.get(k, "").strip()
        if not s: continue
        if call in SHORTC and re.match(r"(?:We are long|Long\b|Buy\b|Strong buy)", s, re.I): add(t, "call_words", "high", f"{k} opens long but the call is {call}", [k])
        if call in LONGC and re.match(r"(?:We are short|Short\b|Sell\b|Avoid\b)", s, re.I): add(t, "call_words", "high", f"{k} opens short but the call is {call}", [k])
    # truncated text
    for k in TXT + ["efficacy", "eff_short", "moa", "drug", "indication", "benchmark", "threat"]:
        s = str(r.get(k) or "").strip()
        if len(s) < 25: continue
        if s.endswith(("…", "...")) or s.count("(") > s.count(")") or re.search(r"\s[a-z]{1,2}$", s) and not re.search(r"\b(?:mg|kg|ml|vs|q|iv|sc|po|in|of|or|on|to)$", s):
            add(t, "truncated", "low", f"{k} looks cut off: '…{s[-40:]}'", [k])
    # peak build
    tr, npz = r.get("treated"), r.get("net_price")
    if (r.get("peak_math") or {}).get("status") in ("sourced", "partial", "skip"): pass  # Dec 19 2026: the cited build supersedes
    elif isinstance(tr, (int, float)) and isinstance(npz, (int, float)) and pk and tr * npz and abs(tr * npz / pk - 1) > .25:
        add(t, "peak_build", "low", f"{tr:,.0f} x ${npz:,.0f} = ${tr*npz/1e6:,.0f}M vs peak ${pk/1e6:,.0f}M", ["treated", "net_price", "peak_sales"])
    nc = r.get("next_cat") or {}
    if nc.get("d") and nc["d"] < TODAY: add(t, "next_cat_past", "med", f"next catalyst '{str(nc.get('e'))[:60]}' window ended {nc['d']}", ["cat_sched", "next_cat"])
    # Dec 28 2026: guided windows about to close with no result, and calls with nothing dated ahead (GPCR / RGNX 4Q26 toplines)
    elif nc.get("d") and (dt.date.fromisoformat(nc["d"]) - dt.date.fromisoformat(TODAY)).days <= 7 and nc.get("s", nc["d"]) < nc["d"]:
        add(t, "next_cat_due", "low", f"guided window for '{str(nc.get('e'))[:60]}' closes {nc['d']} with no result recorded: check for a slip", ["cat_sched", "next_cat"])
    if call in LONGC + SHORTC and not nc.get("d") and not any(x.get("st") == "up" and x.get("d") and x["d"] >= TODAY for x in r.get("cat_sched") or []):
        add(t, "next_cat_none", "med", "no dated upcoming event in the schedule: the call has no test on file", ["cat_sched", "next_cat"])
    # Dec 28 2026: we value at our own odds; where they differ from the price's by 20+ points on a long/short call, the card
    # should say why the market is wrong (r.why_mkt), and post-mortems score that reason when the event resolves
    _sc = (EXP.get(t) or {}).get("sc") or {}
    if call in LONGC + SHORTC and _sc.get("pImp") is not None and _sc.get("p") is not None and abs(_sc["p"] - _sc["pImp"]) >= .2 and not str(r.get("why_mkt") or "").strip():
        add(t, "market_gap", "low", f"our odds {_sc['p']:.0%} vs {_sc['pImp']:.0%} priced in: write why the market is wrong (why_mkt)", ["why_mkt"])
    if t in ST: add(t, "stale_inputs", "high", "; ".join(f"{x['date']} {x['what']}" for x in ST[t][:2]), ["inputs_reviewed"])
    drug = re.split(r"\s\+|\(\+|\bplus\b|;", str(r.get("drug") or ""))[0]   # the lead's own names, not the '+ other program' tail
    for a in assets_by_t.get(t, []):
        nm = str(a.get("asset") or "")
        if a.get("lead") or len(nm) < 4 or nm in AL.get(t, []): continue
        if not re.search(r"\d|(?:mab|nib|cept|tide|tinib|stat|sen|ran|gene|cel)\b", nm, re.I): continue   # a code name or an INN, not a description
        if re.search(r"\b" + re.escape(nm) + r"\b", drug, re.I): add(t, "alias_dup", "low", f"program '{nm}' is the lead under another name but listed separately", ["drug"])
    for k in ("efficacy", "eff_short", "pitch", "call_reason"):
        if re.search(r"\b\d{1,3}, \d{3}\b(?!\s*(?:and|patients?\b))", str(r.get(k) or "")) and re.search(r"n\s?=\s?\d{1,3}, \d{3}", str(r.get(k) or "")):
            add(t, "garbled_number", "low", f"{k}: split number", [k])
# peak plausibility (scripts/peak_check.py -> data/peak-flags.json): patients vs pool, one-time therapies, price range,
# big peaks with no basis. Medium on names we act on (long/short calls), low elsewhere.
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("peak_check", root / "scripts/peak_check.py"); _pc = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_pc)
_PM = {r["ticker"]: (r.get("peak_math") or {}).get("status") for r in D}
for _t, _f in _pc.run()["flags"].items():
    if _PM.get(_t) in ("sourced", "partial", "skip"): continue  # Dec 19 2026: a cited pool x share x price build supersedes the table check
    # pool_missing (Dec 18 2026): the lead indication has no entry in the shared pool table - low, its own check
    if "pool_missing" in _f["rules"]: add(_t, "pool_missing", "low", "lead indication not in the shared pool table (data/indication-pools.json): add an entry or set pool_key_fixed", ["pool_key"])
    _d = "; ".join(x for x in _f["detail"].split("; ") if not x.startswith("lead indication not in the shared pool table"))
    if _d: add(_t, "peak", "med" if _f.get("call") in LONGC + SHORTC else "low", _d, ["peak_sales", "treated", "net_price"])
# tags (Dec 18 2026, after AGEN was tagged 'Cell therapy'): modality and therapy area set the DCF cost category, so a tag that
# contradicts the drug description is a valuation error. Medium on long/short names, low elsewhere; waive via consistency-ok.json.
_ONC = re.compile(r"cancer|tumou?r|carcinoma|lymphoma|leuk|myeloma|melanoma|sarcoma|gliom|glioblastoma|NSCLC|\bAML\b|\bMDS\b|myelofibrosis|neoplas", re.I)
for r in D:
    t = r["ticker"]; m = str(r.get("modality") or ""); x = " ".join(str(r.get(k) or "") for k in ("drug", "moa"))
    mab = re.search(r"\w+mab\b|antibod|bispecific|\bADC\b|conjugate|fusion|\bFc\b|Fc-|protein|agonist\b.*biologic", x, re.I)
    cell = re.search(r"CAR[- ]?(?:T|NK)|cell therap|\bTIL\b|TCR[- ]?T|iPSC|autologous|allogeneic|stem cell|T[- ]cell (?:therapy|platform)", x, re.I)
    gene = re.search(r"\bAAV|gene therap|gene edit|CRISPR|base edit|prime edit|lentivir|plasmid|in vivo edit", x, re.I)
    sev = "med" if r.get("call") in LONGC + SHORTC else "low"
    if re.search("Cell therapy", m) and not cell and not gene: add(t, "tag_modality", sev, f"tagged '{m}' but the drug reads: {x[:70]}", ["modality"])
    elif re.search("Gene therapy", m) and not gene and not cell: add(t, "tag_modality", sev, f"tagged '{m}' but the drug reads: {x[:70]}", ["modality"])
    elif re.search("Small molecule", m) and (mab or gene or cell) and not re.search(r"small molecule|oral|tablet|inhibitor|degrader", x, re.I): add(t, "tag_modality", sev, f"tagged '{m}' but the drug reads: {x[:70]}", ["modality"])
    ind = " ".join(str(r.get(k) or "") for k in ("indication", "indgroup"))
    if _ONC.search(ind) and not str(r.get("ta") or "").startswith("Cancer") and not re.search("Platform|Acquired", str(r.get("ta") or "")):
        add(t, "tag_area", sev, f"lead indication reads as cancer ({ind[:50]}) but therapy area is '{r.get('ta')}'", ["ta"])
# balance sheet (Dec 18 2026, scripts/balance_refresh.py -> data/balance.json): what it could not apply automatically -
# our share count far from the SEC count (possible unapplied split), cash that disagrees with the SEC balance sheet, debt above
# what SEC tags show - plus a direct check that market cap matches price x the SEC share count.
_BAL = json.load(open(root / "data/balance.json")) if (root / "data/balance.json").exists() else {}
_BD = {r["ticker"]: r for r in D}
_ADR = re.compile(r"\b(?:plc|Ltd|Limited|AG|N\.?V\.?|S\.?A\.?|SE|A/S|ASA|AB|Oyj)\b\.?$", re.I)
for _f in _BAL.get("flags", []):
    _r = _BD.get(_f["t"]) or {}
    # Dec 18 2026: a flag computed against an older value of ours is stale once the field has been re-checked by hand
    # ... and a value re-verified by hand against the filings after the SEC pull (inputs_reviewed on or after balance.json's date,
    # with a written cash_note/debt_note, or a share count reviewed the same day) supersedes the tag comparison
    _bd = str(_BAL.get("built") or _BAL.get("asof") or "")
    if _bd and str(_r.get("inputs_reviewed") or "") >= _bd[:10] and (("debt" in _f["detail"] and _r.get("debt_note")) or ("cash" in _f["detail"] and (_r.get("cash_note") or True)) or _f["check"] == "shares" or "market cap" in _f["detail"]): continue
    _m = re.search(r"our (debt|cash) \$([\d,]+)M", _f["detail"])
    if _m and isinstance(_r.get(_m.group(1)), (int, float)) and abs(_r[_m.group(1)] / 1e6 - float(_m.group(2).replace(",", ""))) > max(2, 0.05 * float(_m.group(2).replace(",", ""))): continue
    _big = _f["check"] == "shares" or re.search(r"\$(\d[\d,]*)M vs SEC[^$]*\$(\d[\d,]*)M", _f["detail"]) and (lambda m: (lambda a, c: a and c and (a / c > 1.5 or c / a > 1.5))(float(m.group(1).replace(",", "")), float(m.group(2).replace(",", ""))))(re.search(r"\$(\d[\d,]*)M vs SEC[^$]*\$(\d[\d,]*)M", _f["detail"]))
    add(_f["t"], "balance", "med" if (_r.get("call") in LONGC + SHORTC and _big and not _ADR.search(str(_r.get("name") or ""))) else "low", _f["check"] + ": " + _f["detail"], [{"shares": "inputs", "cash": "cash", "debt": "debt"}.get(_f["check"], "mc")])
for _t, _b in (_BAL.get("rows") or {}).items():
    _r = _BD.get(_t) or {}; _px, _mc, _sh = _r.get("price"), _r.get("mc"), _b.get("basic_shares")
    if _px and _mc and _sh and str(_b.get("cover_date") or "") >= (dt.date.today() - dt.timedelta(days=200)).isoformat() and not (0.8 <= _mc / (_px * _sh) <= 2.0):
        add(_t, "balance", "med" if _r.get("call") in LONGC + SHORTC and not _ADR.search(str(_r.get("name") or "")) else "low", f"market cap ${_mc/1e6:,.0f}M vs price x SEC shares ${_px*_sh/1e6:,.0f}M", ["mc"])
# whole company (Dec 18 2026; universe-wide version of the book's rule 5): revenue the model does not value. Valued revenue =
# today's run-rate when the lead is approved or the company is on a judged sales multiple, plus an existing business (book_add),
# plus separately valued marketed products / royalties (r.programs kind 'marketed'), plus a lead with partner terms on file.
# Flags (a) trailing revenue (SEC, data/opex.json) above valued revenue by >$50M and >50%; (b) an approved lead with marketed
# programs but no r.rev_other_q (the same sales may be counted twice); (c) an approved, established product (run-rate >60% of peak)
# still on the default 50% launch odds. Collaboration / licence revenue is waived per name in consistency-ok.json with the reason.
_OPEX = json.load(open(root / "data/opex.json")) if (root / "data/opex.json").exists() else {}
_PART = json.load(open(root / "data/partners.json")) if (root / "data/partners.json").exists() else {}
for r in D:
    t = r["ticker"]; sev = "med" if r.get("call") in LONGC + SHORTC else "low"
    ttm = (_OPEX.get(t) or {}).get("rev") or 0; run = 4 * (r.get("rev_q") or 0)
    appr = bool(re.search(r"^(approved|commercial)", str(r.get("stage") or ""), re.I))
    mk = [p for p in (r.get("programs") or []) if p.get("kind") == "marketed"]
    valued = (run if (appr or isinstance(r.get("ps_mult"), (int, float)) or r.get("book_add")) else 0) + sum((p.get("rev") or (p.get("peak") or 0) / (0.3 if p.get("royalty") else 1)) for p in mk)
    if t in _PART: valued = max(valued, ttm)
    if ttm > 5e7 and ttm - valued > max(5e7, 0.5 * valued):
        add(t, "wholeco", sev, f"${ttm/1e6:,.0f}M trailing revenue vs ${valued/1e6:,.0f}M valued: a base business, royalty or product may be missing", ["programs"])
    if appr and mk and not r.get("rev_other_q") and any(not p.get("royalty") for p in mk):
        add(t, "wholeco", "low", "approved lead plus separately valued marketed products, but no rev_other_q: check the lead's run-rate does not include them", ["rev_other_q"])
    pk = r.get("peak_sales") or 0
    # Dec 18 2026 (audit round 2, KRYS at $509M/yr on 55% launch odds): any approved lead already at >=40% of peak is an
    # established product; flag it when its launch odds are the default or judged below 60%, judged multiple or not
    pc = r.get("pos_comm")
    if appr and pk and run >= 0.4 * pk and run < 0.7 * pk and (pc is None or (isinstance(pc, (int, float)) and pc < 0.6 and not r.get("pos_comm_why"))):
        add(t, "wholeco", sev, f"established product (run-rate ${run/1e6:,.0f}M vs ${pk/1e6:,.0f}M peak) on {'default' if pc is None else f'{pc:.0%}'} launch odds: judge pos_comm against the launch so far", ["pos_comm"])
# odds framework (Dec 18 2026; data/odds-framework.json, scripts/odds_framework.py): every not-yet-approved lead needs its
# evidence recorded (r.odds_ev), and a judged pos that differs from the framework by more than the tolerance needs a
# written r.pos_override_why. Medium on long/short names, low elsewhere.
import importlib.util as _ilu2
_so = _ilu2.spec_from_file_location("odds_framework", root / "scripts/odds_framework.py"); _of = _ilu2.module_from_spec(_so); _so.loader.exec_module(_of)
_TOL = _of.FW["limits"]["override_tolerance"]
for r in D:
    t = r["ticker"]; sev = "med" if r.get("call") in LONGC + SHORTC else "low"
    c = _of.compute(r.get("stage"), r.get("ta"), r.get("modality"), r.get("drug"), r.get("prevalence"), r.get("odds_ev"), r.get("odds_stage_override"))
    if not c: continue
    if not r.get("odds_ev"):
        add(t, "odds", sev, f"no odds evidence recorded (framework base {c['pos_base']*100:.0f}% vs our {round((r.get('pos') or 0)*100)}%)", ["odds_ev"]); continue
    if c["errors"]: add(t, "odds", sev, "odds evidence: " + "; ".join(c["errors"]), ["odds_ev"])
    if isinstance(r.get("pos"), (int, float)) and abs(r["pos"] - c["pos_fw"]) > _TOL and not r.get("pos_override_why"):
        add(t, "odds", sev, f"our odds {r['pos']*100:.0f}% vs framework {c['pos_fw']*100:.0f}% with no written override reason", ["pos"])
# peak arithmetic (Dec 19 2026, scripts/peak_build.py): every lead's peak must be reproducible as pool x eligible x share x net
# price, with a source for the pool and for the price; medium on long/short names, low elsewhere
for r in D:
    pm = r.get("peak_math"); t = r["ticker"]; sev = "med" if r.get("call") in LONGC + SHORTC else "low"
    if not pm or not r.get("peak_sales"): continue
    if pm.get("status") == "skip": continue
    if pm.get("status") != "sourced": add(t, "peak_math", sev, "peak arithmetic not sourced: " + str(pm.get("text"))[:90], ["peak_build"])
    elif not pm.get("ok"): add(t, "peak_math", sev, f"arithmetic gives ${pm.get('calc',0)/1e6:,.0f}M vs our ${r['peak_sales']/1e6:,.0f}M peak", ["peak_build", "peak_sales"])
# reviewed exceptions (data/consistency-ok.json): "TICKER|check" or "TICKER|check|field" -> reason; kept out of the counts
OK = json.load(open(root / "data/consistency-ok.json")).get("ok", {}) if (root / "data/consistency-ok.json").exists() else {}
waived = [o for o in out if f"{o['t']}|{o['check']}" in OK or f"{o['t']}|{o['check']}|{o['fields'][0]}" in OK]
out = [o for o in out if o not in waived]
CK = {}
for o in out: CK.setdefault(o["check"], [0, 0]); CK[o["check"]][0] += 1; CK[o["check"]][1] += o["severity"] == "high"
summary = {"issues": len(out), "waived": len(waived), "high": sum(o["severity"] == "high" for o in out), "names": len({o["t"] for o in out}), "by_check": {k: v[0] for k, v in sorted(CK.items())}}
json.dump({"built": TODAY, "summary": summary, "rows": out}, open(root / "data/consistency.json", "w"), ensure_ascii=False, indent=0)
print(f"consistency: {summary['issues']} issues ({summary['high']} high) across {summary['names']} names; " + ", ".join(f"{k} {v}" for k, v in summary["by_check"].items()))
