# Value at success vs prize size (our data, 2026-12-18)

**(a) De-risked cross-section** (Approved/Commercial/Filed leads, EV / our peak), n=120: log-log slope 0.09 (95% CI -0.07 to 0.25), R² 0.01 — noisy, but the bin medians rise with the prize:

- $0M–$200M: n=14, median EV/peak 1.16x (IQR 0.53–3.52)
- $200M–$500M: n=25, median EV/peak 1.18x (IQR 0.38–2.36)
- $500M–$1B: n=22, median EV/peak 1.65x (IQR 0.67–2.34)
- $1B–$2B: n=30, median EV/peak 1.63x (IQR 0.58–3.59)
- $2B–$5B: n=23, median EV/peak 1.92x (IQR 1.19–3.47)
- $5B–: n=6, median EV/peak 3.06x (IQR 1.93–3.32)

**(b) Re-ratings on positive events** (n=12, quarter-end dates, noisy):

- $0M–$300M: n=3, post-event cap/peak 1.78x, median move -7%, median $ gain $-12M
- $300M–$1B: n=2, post-event cap/peak 0.83x, median move +11%, median $ gain $59M
- $1B–$3B: n=3, post-event cap/peak 1.41x, median move -3%, median $ gain $-90M
- $3B–: n=4, post-event cap/peak 2.67x, median move +14%, median $ gain $1361M

**(c) Takeouts:** 58 M&A deals in data/deals.json, median $2.6B; 12% under $1B. No peak sales per target, so no fit (and the list is biased to large announced deals).

**(d) Cash discount:** 45 covered names trade below net cash, median 0.67x (IQR 0.47–0.84). The model's failure floor (80% of cash left after burning to the event) is consistent with this, so it is unchanged.

**Chosen curve** (factor on the 3x base; half way from flat to the evidence, because the evidence is noisy and partly the market's own price):

- peak $0.2B: evidence 0.38, chosen 0.69 → 2.1x
- peak $1B: evidence 0.53, chosen 0.77 → 2.3x
- peak $3B: evidence 0.63, chosen 0.81 → 2.4x
- peak $5B: evidence 1.00, chosen 1.00 → 3.0x
