# Live Over Bot · Signal Ledger

Append-only record of every signal Live Over Bot posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 2 |
| Settled | 2 |
| Pending | 0 |
| Wins / Losses / Void | 2 / 0 / 0 |
| Win rate | 100.0% |
| ROI (flat 1u) | +98.8% |
| Net units | +1.98u |
| Max drawdown | 0.00u |

Updated 2027-01-01 11:05 UTC · 4 events · last hash `b27c7767e7adc5b2670a6ea8891f9ce97b0670167f0c2bb32ebbefee46f27a34`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
