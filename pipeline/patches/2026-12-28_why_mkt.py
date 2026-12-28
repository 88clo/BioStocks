"""Dec 28 2026: first "why the market is wrong" lines (r.why_mkt) for the Top-20, the paper book and Candel, the names whose
odds differ from the price's by 20+ points. Each line says what the market seems to price and the concrete fact behind our view;
facts are from each record's own sourced inputs (company releases, SEC filings) as of this date. Where the price sits below our
value even if the lead fails ("priced 0%"), the disagreement is about the base business or cash, and the line says so."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data/data.json"
D = json.load(open(p)); IX = {r["ticker"]: r for r in D}
W = {
 "GPCR": "Market prices ~9% as if oral small molecules can't compete; Ph2b gave 16.3% placebo-adjusted loss at 44 weeks, no plateau, and cash is about the cap",
 "AGIO": "Price is below approved PKD/thalassemia sales plus cash; the market doubts SCD approval after the REMS extension, but Hb response was 40.6% vs 2.9%",
 "OCUL": "Market fears a slipping NDA and anti-VEGF price pressure; SOL-1 was the first superiority win over aflibercept (74.1% vs 65.9%, p=0.0006)",
 "SNDX": "Price values only ~$240M of relapsed-AML sales; ASH frontline data (CR 67-75% with aza/ven, CRc 94-100% with chemo) point to first-line use",
 "NTLA": "Market prices ~5% despite a met Ph3 (NEJM) and a Mar 10 PDUFA under priority review; the real debate is uptake of a one-time CRISPR drug",
 "RGNX": "Price is below cash and pipeline even if RGX-202 fails; its pivotal met (93% of boys >10% micro-dystrophin) despite the class's safety scares",
 "FDMT": "Market at ~13% doubts gene therapy in wet AMD after class setbacks; PRISM cut aflibercept injections 78% over 2 years and both Ph3s are enrolled",
 "LEGN": "Price is below our value of Carvykti alone (~$2.8B run-rate, +36% y/y); the market discounts J&J's share and the new anito-cel rival",
 "INVA": "Price is below GSK royalties ($58M a quarter) plus $43M a quarter of product sales growing 45%; the market assumes royalties fade fast",
 "NKTR": "Market prices ~9% after a mixed alopecia read; the lead eczema Ph2b (n=393, p<0.001, Lancet) hit, with durable control on maintenance",
 "ALNY": "Market sold off (-25%) on slower new-patient adds; HELIOS-B cut death and CV events 28% and Q3 Amvuttra sales were $1.13B, +65%",
 "PHAT": "Market prices ~20% for reaching our peak; VOQUEZNA already runs $339M a year with approvals in erosive and non-erosive GERD",
 "BCRX": "Price is below ORLADEYO alone ($625-645M 2026 guide); the market prices $817M of debt and new HAE rivals such as one-time lonvo-z",
 "TARA": "At about cash, the market prices nothing for a 43% 12-month CR in BCG-unresponsive bladder cancer, above past approval bars",
 "ALT": "Below cash, the market prices nothing after the 24-week biopsy miss; 48-week data kept weight falling, fibrosis markers improved, Breakthrough held",
 "DMRA": "Market pays ~$1.6B over cash for a mutant-CALR antibody with no human data until mid-2027, while Incyte's rival antibody is ahead",
 "XERS": "Market prices Recorlev growth and XP-8121 as done; the weekly levothyroxine Ph3 has not started and reads late 2028",
 "SRRK": "Market treats the SMA launch as a sure blockbuster; +1.8 HFMSE vs placebo is modest and payers will push back at ~$0.5M a year",
 "VRDN": "Market prices Lumvoa and elegrobart as winners; both must take share from Tepezza, and the first launch quarter brought $24.7M",
 "ABSI": "Market pays $1.5B on an interim Ph2a (+30.6 hairs/cm2 at the lowest dose; higher doses only trend); the full 26-week read is 2Q27",
 "ACAD": "Price is below Nuplazid + Daybue ($1.27-1.30B 2026 guide) plus $976M cash; the market assumes Nuplazid loses exclusivity in 2030",
 "WVE": "Market prices nothing for WVE-N531 (dystrophin 7.8% at 48 weeks in 11 boys) after WVE-007 missed on weight (0.9%)",
 "ZLAB": "Price is below the China business ($108M a quarter) plus zoci (81.8% ORR first-line SCLC); the market waits for DLLEVATE in 2H27",
 "CADL": "FDA called the BLA insufficient over missing biopsies, but they were equal by arm (60.5% vs 60.6%) under an SPA, so DFS HR 0.70 should stand",
}
SRC = {"CADL": "https://www.sec.gov/Archives/edgar/data/1841387/000119312526482061/d149558d8k.htm"}
for t, w in W.items():
    assert len(w) <= 160, (t, len(w))
    r = IX[t]; r["why_mkt"] = w; r["why_mkt_asof"] = "2026-12-28"; r["why_mkt_src"] = SRC.get(t, "this record's sourced inputs (company releases, SEC filings)")
json.dump(D, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
print("why_mkt:", len(W))
