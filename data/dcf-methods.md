# Valuation: risk-adjusted NPV (framework v3, Dec 18 2026)

There is one engine, `valParts` + `scen` in `pipeline/template.html`, and every view reads it. Assumptions, each with a reason, are in `data/dcf-assumptions.json`. `window.MODEL_VERSION = 'rnpv-2026-12-18'`.

## Value

**Upside = value per share ÷ price − 1.** It is the one expected return shown everywhere. There is no works/fails blend.

Value is the sum of the parts below.

**+ Lead program**

- **Pipeline lead.**
  - The commercial DCF if approved (`dcfRun` via `dcfBest`), weighted by the calibrated odds.
  - Less remaining development, risk-weighted (`dcfDevRisk`):
    - only what is left: the current stage runs to its next catalyst (`cat_mos`), so a running trial costs only its remaining months;
    - later stages take their typical length, scaled so approval lands at year L;
    - each year is weighted by the chance the program is still alive (stage base rates).
  - The program is funded the best of three ways (limited liability):
    - **alone:** odds × (DCF − launch funding) − development − financing;
    - **partner:** ½ × (odds × no-floor DCF − development);
    - **stop:** 0.
- **Approved product.** Two DCFs from today's sales, combined as stall + calibrated launch odds × (reach peak − stall):
  - one reaching our peak over the years to peak;
  - one stalling at today's sales.
  - Exclusivity left = category life − years since approval.

**+ Other programs** (`programs`, contributor or marketed): each is its own DCF × its odds. For pipeline programs, ~30% of typical spend to approval is subtracted.

**+ Net cash** (cash − debt).

**− Overhead (G&A) until launch, risk-weighted.**
- Overhead = 20% of burn ($8–60M a year) × the lead's share of R&D (at least 30%).
- Programs we don't value carry their own share, i.e. they count at zero NPV.

**− Financing** of the shortfall (risk-weighted need beyond net cash) × 15%: a discount plus fees on stock sold before the outcome.

**+ Tax losses**, inside the DCF.
- Disclosed federal NOLs from the 10-K tax note, else 70% of the accumulated deficit (flagged as an estimate). Source: `data/nol.json` from SEC XBRL via `scripts/fetch_nols.py`.
- Used only when there are profits, so only in the success path.

**+ Lifecycle credit:** +10% of the lead's commercial value, only when our notes show a label expansion under way (sNDA/sBLA, or a frontline/adjuvant/pediatric registrational trial). The card flags it with the evidence.

## Odds

- **Price-implied odds** solve value(p) = market cap (bisection; value rises with p).
- **Calibrated odds** = W × ours + (1 − W) × the price's, where W (≈0.47) is our record against the market on resolved events. These are the odds inside the value, and they show as "used" on the card, Valuation tab and one-pager.

## DCF inputs (category)

| Category | Mapping |
|---|---|
| Orphan | prevalence < 200K, or net price ≥ $100K |
| Specialty | everything else |
| Primary care | prevalence > 2M, or net price < $15K |
| Oncology | oncology indications (checked before vaccine) |
| Cell/gene | cell or gene therapy modality |
| Vaccine | vaccine/anti-infective modality |

Each category sets COGS, SG&A (a % of sales with a launch sales-force floor), ramp, life and erosion. Common to all:
- peak sales are net;
- 5% R&D tail after launch;
- 21% tax;
- 10% discount rate.

Adjustments:
- **Later entrant** (an approved rival): +1 year of ramp.
- **Dated NDA/BLA filing:** sets the timing.
- **Partner share:** a judged `partner_terms` entry (LEGN 50%); otherwise partnered names are flagged.
- **Best owner:** when a drug can't carry its own sales force, it is valued at 50% of an established seller's no-floor DCF.
- **Judged multiples:** the 19 names with a judged `ps_mult` (mature, declining or near-generic franchises) stay on the multiple, because the category DCF assumes a full exclusivity life.

## Risk (sizing only, never shown as upside)

- **If the lead fails (cash floor):** 80% of the cash left after the event + half of the other programs. The success value for Kelly is set so that the two-outcome mean equals the rNPV value.
- **Sensitivity grid (`edgeBand`), 54 cases:**
  - peak ×0.7 / ×1 / ×1.3;
  - on time or a year later;
  - our odds −10 / 0 / +10 pts;
  - discount 9% / 10% / 12%.

## Calls

| Call | Rule |
|---|---|
| LONG / SHORT | upside at least ±15%, a quarter-Kelly bet of at least 1% of NAV, and at least 2/3 of the 54 cases on the call's side; otherwise WATCH |
| Strong buy / Strong short (the book) | all 54 cases, plus a dated event within 18 months, evidence A/B (longs), and a holdable size of at least 0.5% of NAV |

Shorts' borrow is flagged, not checked. Ranking is Kelly growth per year at the size we can hold. Existing `call_override`s are kept.

## Calibration check (Dec 18 2026)

Median upside by stage, before → after:

| Stage | Before | After |
|---|---|---|
| Approved | −14% | −1% |
| Filed | +15% | +3% |
| Phase 3 | +6% | −9% |
| Phase 2 | +2% | −14% |
| Phase 2/3 | +21% | −31% |
| Phase 1/2 | −16% | −29% |
| Phase 1 | −23% | −28% |
| Preclinical | −31% | −49% |

- **Profitable companies over $5B:** median −16%. Eight of 14 are within ±10%.
- **The misses** (KRYS, KNSA, ASND, TGTX, ROIV) are names where the market pays for more than our peak or pipeline.

## Known weaknesses

1. **Early stages are valued below price.** The market pays option and platform value that a lead-only rNPV doesn't capture. Read early-stage shorts with that in mind; the sensitivity rule and coverGap block the weakest.
2. **Peak dependence.** Value moves almost in proportion to peak. Peaks flagged on Dec 18: ANNX, TARS, NTLA, NBTX, SYRE.
3. **Stage base rates for development spend** aren't company-specific. Running-trial cost is approximated by months to the catalyst.
4. **NOLs from the accumulated deficit are an estimate** (70%; ignores Sec. 382 limits). 45 companies have disclosed NOLs; foreign filers have none.
5. **The lifecycle credit is keyword-triggered.**
6. **Partner terms** are known for one name (LEGN).
7. **Approved companies' ongoing pipeline R&D isn't charged**, and the pipeline isn't valued: both count as zero NPV.
