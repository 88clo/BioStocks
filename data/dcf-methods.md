# DCF framework (framework-v2, Dec 18 2026)

One engine, in `pipeline/template.html` (`dcfRun`, `dcfBest`, `valParts`, `scen`), is used by every view. The assumptions and their reasons are in `data/dcf-assumptions.json`.

## Valuation

**Works** = lead DCF if approved + other programs + net cash − funding.
- **Lead DCF.** Every year's cash flow, with no odds inside.
  - Sales follow an S-curve ramp to our peak, hold until loss of exclusivity, then erode.
  - Costs: COGS, SG&A (a % of sales, with a launch sales-force floor), R&D to approval, then a 5% post-launch tail. Tax is 21%, using NOLs from the model's own losses.
  - Discounted at 10%. Clinical risk sits in the odds only; the old 15% rate on top of the odds counted that risk twice.
- **Other programs.** Each is its own DCF, weighted by its odds.
- **Funding.** If the works case needs more cash than the company has before it turns profitable, the shortfall is raised after success at an 8% cost. A raise needed before the event is charged at ~20%, as before.

**Fails** = cash left after burning to the event × 0.8 + other programs at half.
- On the 0.8: below-cash biotechs trade at a median 0.67× *reported* net cash (n=45, IQR 0.47–0.84). Reported cash is stale and still burning, so on cash *after* burn the equivalent is higher. We kept 0.8. The plausible range is 0.6–0.9.
- Existing caps are kept: fails ≤ 75% of the price, and ≥ 50% of it unless cash backs it.

**Expected** = blended odds × works + (1 − blended odds) × fails.
- Blended odds = W × ours + (1 − W) × the price's, where W (≈0.47) is our calibration record against the market.
- The price's odds are solved from the same works and fails values.

**Approved products** run two DCFs from today's sales: one where sales reach our peak, one where they stall at today's level. The launch odds choose between them.

**Judged multiples:** the 19 names with a judged `ps_mult` (mature or declining franchises) stay on it.

## Adjustments

| Adjustment | Rule | Why |
|---|---|---|
| Categories | orphan, specialty, primary, oncology, cell/gene, vaccine. Mapped from modality, area, prevalence and net price. Oncology is checked before vaccine. | Cost structure, ramp and erosion differ by market. A $1B primary-care drug needs a $250M/yr sales force; an orphan drug needs ~$60M. |
| Peak is net | No gross-to-net applied | Peak = patients × net price. |
| Best owner | value = max(launch alone, development + 50% of an established seller's DCF with no sales-force floor) | A $120M drug can't carry its own launch, but it is worth something to a buyer. 50% is a neutral split; real deals run ~30–70%. |
| Timing from a dated filing | An NDA/BLA submission dated within 2 years sets years to approval (filing + ~1 yr) unless `yrs_appr` is judged | Registrational Phase 2s (PMVP) were valued as six years out. |
| Development spend | The remaining stages' costs, not odds-weighted (in the works case every stage happens) | |
| Later entrant | +1 year of ramp when the threat names an approved rival and the drug isn't first in class | |
| Partner economics | Judged `partner_terms` (LEGN 50%). Otherwise flagged when our notes mention a partner, licence or royalty. | There are no structured partner fields. |

## When we act (book = Strong buy / Strong short)

1. **Edge beyond the error band:** all 18 grid cases stay on the call's side. The grid is peak ±30%, a year later, and odds ±10 pts.
2. **A dated test within 18 months.**
3. **Longs only, evidence A/B:**
   - A = approved, or randomized/controlled data;
   - B = a single-arm trial with n ≥ 50 past Phase 1, or an accepted filing;
   - C = everything else, capped at Long.
4. **Holdable size ≥ 0.5% of NAV.**
5. **Shorts:** borrow is flagged (not checked; >15% of float short = crowded).

Within eligible names, the ranking is Kelly growth per year at the size we can hold. Desktop and phone cards show the failing test.

## Known weaknesses

- **Systematic negative tilt.** The median expected return across the universe fell from −3% to −13%.
  - Near-certain names (Filed, median 0%) and profitable large caps (−14% to +1%) look fair.
  - Phase 2–3 names (−11% to −14%) look too low. The likely causes: no starting NOLs, no lifecycle revenue, a short exclusivity life, and full stage costs even where a trial is already under way.
  - Use relative ranks rather than absolute shorts in those stages until this is calibrated.
- **Peak dependence.** The works value is roughly proportional to peak; ±30% peak moves the expected return by about ±40–60% of itself.
- **Discount rate.** 10% vs 12% changes a 5-year-out DCF by about 10%.
- **Category mapping** comes from text and fields, so a wrong modality or prevalence moves a name into the wrong cost structure.
- **Partner terms** are unknown for most names.
- **Evidence grade** is read from our notes, so it can misgrade.
- **Benchmarks** come from survivors: launch ramps and cost shares describe drugs that launched.
