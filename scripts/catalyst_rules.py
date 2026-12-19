"""Shared rules for dated binary catalysts (Dec 18 2026): which schedule rows are binary events, whether an event is about
the lead program, and the outcome read from the recorded result text. Used by scripts/postmortem.py and scripts/calibrate.py."""
import re
BIN = re.compile(r"topline|top-line|readout|read-out|\bdata\b|results?\b|PDUFA|approval decision|FDA decision|FDA action|\bAdCom\b|advisory committee|CHMP|EC decision|approval\b", re.I)
NOT = re.compile(r"initiat|first (?:patient|participant)|dosed|dosing|enrol|launch|sales|revenue|earnings|quarter|IND\b|filing\b|submission|submit|start\b|begin", re.I)
DECIDE = re.compile(r"PDUFA|CHMP|AdCom|advisory|decision|topline|top-line|readout", re.I)
BAD = re.compile(r"\bmiss(?:ed|es)?\b|did not (?:meet|achieve|reach|show)|failed|fail to|not met|futility|\bCRL\b|complete response letter|negative (?:opinion|topline|trend)|discontinu|terminat|clinical hold|\brejected|not approved|refus|no (?:significant|statistically)", re.I)
GOOD = re.compile(r"\bmet (?:its|the|both|all|co-?primary|primary|key)|\bpositive\b|label expan|expanded (?:the )?label|\bapproved\b|approval (?:granted|received)|granted (?:approval|accelerated|full|marketing)|statistically significant|achieved (?:its|the|both|statistical|primary)|recommend(?:ed|s)? (?:approval|granting)|positive CHMP", re.I)
def text_outcome(x):
    o = str(x.get("outcome") or "").lower()
    if o in ("good", "bad"): return o, "manual"
    t = str(x.get("out") or "")
    if not t or t == "None": return None, None
    g, b = bool(GOOD.search(t)), bool(BAD.search(t))
    return ("good" if g and not b else "bad" if b and not g else None), "text"
def lead_tokens(r):
    head = re.split(r"\s[—–-]\s|\(|;|,", str(r.get("drug") or ""))[0]
    return [w.lower() for w in re.findall(r"[A-Za-z]*\d[A-Za-z0-9-]*|[A-Za-z]{5,}", head) if len(w) >= 4 and w.lower() not in ("with", "plus", "oral", "dose", "weekly", "therapy", "vaccine")]
DRUG = re.compile(r"\b(?:[A-Z]{2,5}-?\d{2,5}[A-Za-z]?|[a-z]{3,}(?:mab|nib|cel|gene|tide|stat|sen|cept|tug|ast|lisib|sertib|mig|tamig|vec)(?:-[a-z]+)?)\b", re.I)
def about_lead(r, text):
    """The event is about the lead: it names no drug other than the lead (a trial name such as REGAL or IMpactMF counts)."""
    x = str(text or ""); tok = lead_tokens(r)
    if any(m.group(0).lower() not in tok for m in DRUG.finditer(x)): return False    # names another drug (also when it names the lead too)
    return True
def binary(e): x = str(e.get("e") or ""); return bool(BIN.search(x)) and (not NOT.search(x) or bool(DECIDE.search(x)))
STRONG_BAD = re.compile(r"not met|did not (?:meet|achieve)|failed to|fail(?:ed)? (?:its|the) primary|futility|complete response letter|\bCRL\b|negative (?:opinion|topline)", re.I)
def classify_release(headline, body=""):
    """good / bad / None for a press release: the headline decides when it is clear; otherwise the opening text, where a
    stated failure (endpoint not met, CRL, futility) outweighs positive wording elsewhere in it"""
    g, b = bool(GOOD.search(headline or "")), bool(BAD.search(headline or ""))
    if g != b: return "good" if g else "bad"
    if STRONG_BAD.search(body or ""): return "bad"
    g, b = bool(GOOD.search(body or "")), bool(BAD.search(body or ""))
    return "good" if g and not b else "bad" if b and not g else None
