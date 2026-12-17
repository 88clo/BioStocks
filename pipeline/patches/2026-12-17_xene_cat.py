"""XENE catalyst fields, Dec 17 2026. After the event-updates patch the next event showed as a vague "MDD / bipolar programs"
row dated to the whole of 2027 (s 2027-01-01, d 2027-12-31), which the card read as "Dec 31 '27". That row is superseded by
two dated events already in the schedule: the FDA meeting on psychiatry (1Q27, resume X-NOVA3 / bipolar enrollment) and the
azetukalner focal-onset epilepsy PDUFA (Sep 17 2027, key event). Changes, XENE catalyst fields only:
  - drop the vague "MDD / bipolar programs" row;
  - next_cat = the PDUFA (the key event the lead value rides on); cat_lab / cat_mos follow it;
  - catalyst text no longer lists the X-NOVA2 topline (done Dec 16) as upcoming.
"""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[2] / "data" / "data.json"
D = json.loads(p.read_text(encoding="utf-8"))
R = D if isinstance(D, list) else D.get("rows")
r = [x for x in R if x.get("ticker") == "XENE"][0]
r["cat_sched"] = [c for c in r.get("cat_sched", []) if c.get("e") != "MDD / bipolar programs"]
r["next_cat"] = {"lab": "Sep 17 '27", "d": "2027-09-17", "s": "2027-09-17", "e": "azetukalner FOS PDUFA Sep 17, 2027", "k": 1, "n": 5}
r["cat_lab"] = "Sep 17 '27"
r["cat_mos"] = 9.0
r["catalyst"] = "FDA meeting on psychiatry 1Q27 (resume X-NOVA3 / bipolar); azetukalner FOS PDUFA Sep 17, 2027"
p.write_text(json.dumps(D, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("XENE catalyst fields updated")
