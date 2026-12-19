"""Draft input updates for stale names (Dec 18 2026) -> data/input-drafts.json.
For every 'stale_inputs' flag in data/stale-flags.json (tier-1 news - a readout, FDA action, halt / discontinuation, M&A,
partnership ended, strategic review, going concern - newer than the name's inputs_reviewed), read the company's release
(cache/8k/<accession>.json: headline + opening text, written by triage / postmortem; the tier-1 log's lead as a fallback) and
draft what the inputs should become:
  {t, event, date, src, kind, fields_to_check: [...], draft: {field: suggested value or null}, reason}
Suggested values are mechanical and conservative (an approval sets stage and approved_on; a failed lead readout suggests
odds of 5% or less; an offering adds net proceeds to cash and new shares to the count; an acquisition records the deal
price); null means the field needs judgement. A schedule row that matches the event is drafted as done with the result.
Drafts are NEVER applied here. The scheduled daily run reads this file, verifies each draft against its source, and applies
the verified ones as a dated patch (pipeline/patches/<date>_daily.py), setting inputs_reviewed; see pipeline/RUNBOOK.md.
Run: python3 scripts/input_drafts.py          (daily.py runs it after stale_scan.py)
     python3 scripts/input_drafts.py --all    (draft every tier-1 event of the last 90 days, flagged or not: for testing)"""
import json, re, sys, pathlib, datetime as dt
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
from catalyst_rules import BAD, GOOD, about_lead, classify_release
D = {r["ticker"]: r for r in json.load(open(root / "data/data.json"))}
FL = (json.load(open(root / "data/stale-flags.json")) if (root / "data/stale-flags.json").exists() else {}).get("flags", {})
LOG = (json.load(open(root / "data/tier1-log.json")) if (root / "data/tier1-log.json").exists() else {}).get("rows", [])
LEADS = {x.get("url"): x.get("lead") for x in LOG if x.get("url")}
items = [(t, x) for t, xs in FL.items() for x in xs if str(x.get("what", "")).startswith("tier-1")]
if "--all" in sys.argv:
    cut = (dt.date.today() - dt.timedelta(days=90)).isoformat()
    items = [(x["t"], {"date": x["d"], "what": "tier-1 " + x["kind"], "headline": x.get("h") or "", "url": x.get("url")}) for x in LOG
             if x.get("t") in D and (x.get("d") or "") >= cut and x.get("kind") != "financing"]
def release(url):
    """headline + opening text of the press release behind a filing URL (cached by triage / postmortem)"""
    m = re.search(r"/(\d{18})/?$", str(url or ""))
    if m:
        f = root / f"cache/8k/{m.group(1)}.json"
        if f.exists():
            try: j = json.load(open(f)); return (j.get("title") or "") + " " + (j.get("lead") or "")
            except Exception: pass
    return LEADS.get(url) or ""
def money(s):
    """first '$X million/billion' in the text, in dollars"""
    m = re.search(r"\$\s?(\d[\d,]*(?:\.\d+)?)\s*(million|billion|M\b|B\b)", s, re.I)
    if not m: return None
    v = float(m.group(1).replace(",", "")); return v * (1e9 if m.group(2).lower().startswith("b") else 1e6)
def match_row(r, text):
    """the open schedule row this news most likely resolves: shared distinctive words (drug codes, trial names)"""
    words = {w.lower() for w in re.findall(r"[A-Za-z]*\d[A-Za-z0-9-]*|[A-Z][A-Za-z]{4,}", text)}
    best, bs = None, 0
    for e in r.get("cat_sched") or []:
        if re.search("done", str(e.get("st") or ""), re.I): continue
        ew = {w.lower() for w in re.findall(r"[A-Za-z]*\d[A-Za-z0-9-]*|[A-Z][A-Za-z]{4,}", str(e.get("e") or ""))}
        sc = len(words & ew)
        if sc > bs: best, bs = e, sc
    return best if bs >= 1 else None
out = []
for t, x in items:
    r = D.get(t)
    if not r: continue
    kind = str(x.get("what", ""))[7:]; h = x.get("headline") or ""; body = release(x.get("url")); txt = (h + " " + body)[:2500]
    lead = about_lead(r, h) if h else False
    fields, draft, why = [], {}, []
    oc = classify_release(h, body); good, bad = oc == "good", oc == "bad"
    # an approval is read from the headline only, and not an IND / trial / filing acceptance / shareholder vote
    approval = bool(re.search(r"\bapprov(?:al|es|ed)\b|granted (?:marketing )?authori[sz]ation", h, re.I)) and not re.search(
        r"accept|\bIND\b|trial|study|shareholder|auditor|clearance|submission|filing|priority review|PDUFA|resubmi|complete response|\bCRL\b|not approved|seeking", h, re.I)
    result = approval or bool(re.search(r"complete response|\bCRL\b|topline|top-line|results|data|discontinu|terminat|halt|pause|clinical hold|acqui|merger|completes? (?:the )?acquisition", h, re.I)) \
        and not re.search(r"enrol|expected|to announce|will announce|to report|initiat|dos(?:ed|ing) (?:the )?(?:first|last)|to (?:host|present)|will present|quarter|financial results", h, re.I)
    if kind == "FDA" or approval or re.search(r"complete response|\bCRL\b|PDUFA|AdCom|advisory committee|CHMP", txt, re.I):
        if approval and lead and not re.match(r"approved|commercial", str(r.get("stage") or ""), re.I):
            fields += ["stage", "approved_on", "pos", "pos_comm", "yrs_appr", "cat_sched"]
            draft.update({"stage": "Approved", "approved_on": x["date"], "pos": 1.0, "pos_comm": None, "yrs_appr": 0}); why.append("approval of the lead: launch odds need judging (pos_comm)")
        elif approval:
            fields += ["peak_sales", "programs", "pos_comm"]; why.append("approval of a new indication / label / program: check the peak and the program list")
        elif re.search(r"complete response|\bCRL\b", txt, re.I):
            fields += ["pos", "yrs_appr", "cat_sched", "call_reason"]; draft.update({"pos": None, "yrs_appr": None})
            why.append("CRL: lower the odds and push approval out by the resubmission time; manufacturing-only CRLs move timing more than odds")
        else:
            m = re.search(r"PDUFA[^.]{0,60}?((?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2},? 20\d\d)", txt)
            fields += ["cat_sched", "pos", "yrs_appr"]; why.append("regulatory step (acceptance, priority review, AdCom, CHMP): update the decision date; odds move only on new information")
            if m: draft["decision_date"] = m.group(1)
    elif kind == "data":
        fields += ["pos", "cat_sched", "call_reason", "efficacy"]
        if bad and not good and lead:
            draft["pos"] = round(min(float(r.get("pos") or 0.05), 0.05), 3); fields += ["stage", "peak_sales"]; why.append("lead readout missed: odds 5% or less unless another trial carries the label")
        elif good and not bad:
            draft["pos"] = None; why.append("positive readout: raise the odds by the evidence (controlled? effect vs standard of care?)")
        else: why.append("mixed or unclear result: read the release")
        if not lead: why.append("the news may be about a program other than the lead: check r.programs")
    elif kind == "halt":
        fields += ["pos", "cat_sched", "programs", "call_reason"]; draft["pos"] = 0.0 if lead and re.search(r"discontinu|terminat", txt, re.I) else None
        why.append("discontinuation / hold: remove or cut the program's value")
    elif kind == "M&A":
        m = re.search(r"\$\s?(\d+(?:\.\d+)?)\s*(?:per|a) share", txt, re.I)
        fields += ["call", "call_reason", "price"]; draft["deal_price"] = float(m.group(1)) if m else None; why.append("acquisition: value is the deal price plus any CVR, less the time and risk to close")
    elif kind in ("strategic review", "going concern"):
        fields += ["cash", "debt", "call_reason"]; why.append("strategic review / going concern: check runway and liquidation value")
    elif kind == "partnership ended":
        fields += ["programs", "cash", "call_reason"]; why.append("partnership ended: remove partner economics (data/partners.json) and value the returned rights")
    if re.search(r"(?:underwritten|public|registered direct) offering|private placement|priced", txt, re.I):
        g = money(txt); sh = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*(million)?\s+(?:shares|ADSs|American Depositary Shares)", txt, re.I)
        n = float(sh.group(1).replace(",", "")) * (1e6 if sh and sh.group(2) else 1) if sh else None
        fields += ["cash", "shares"]
        if g: draft["cash"] = round((r.get("cash") or 0) + 0.94 * g)
        if n and r.get("shares"): draft["shares"] = round(r["shares"] + n)
        why.append("offering: add net proceeds (~94% of gross) and the new shares, on the same date (balance_refresh.py may already have)")
    row = match_row(r, h) if result else None                      # only a result closes a schedule row
    if row is not None:
        oc = "good" if good and not bad else "bad" if bad and not good else None
        draft["cat_sched"] = {"match": str(row.get("e") or "")[:120], "st": "done", "dd": x["date"], "out": h[:150], "src": x.get("url"), "outcome": oc}
        if "cat_sched" not in fields: fields.append("cat_sched")
    draft["inputs_reviewed"] = None
    out.append({"t": t, "call": r.get("call"), "event": h[:200], "date": x["date"], "src": x.get("url"), "kind": kind, "about_lead": lead,
                "fields_to_check": list(dict.fromkeys(fields)), "draft": draft, "reason": "; ".join(why) or "read the release and update what it changes"})
out.sort(key=lambda d: (not re.search("BUY|LONG|SHORT", d.get("call") or ""), d["date"]))
json.dump({"built": dt.date.today().isoformat(), "n": len(out), "applied": False,
           "how": "Never applied automatically. The daily run verifies each draft against its source, applies verified ones as a dated patch and sets inputs_reviewed.",
           "drafts": out}, open(root / "data/input-drafts.json", "w"), ensure_ascii=False, indent=1)
print(f"input drafts: {len(out)} for {len({d['t'] for d in out})} names (data/input-drafts.json)")
