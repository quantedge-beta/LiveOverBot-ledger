# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 5 |
| Settled | 5 |
| Pending | 0 |
| Wins / Losses / Void | 2 / 3 / 0 |
| Win rate | 40.0% |
| ROI (flat 1u) | -20.5% |
| Net units | −1.02u |
| Max drawdown | 3.00u |

Updated 2027-01-01 14:56 UTC · 10 events · last hash `95ed2a7ff8620e2b3870d19276c7e84e0731469baf9c2214fdc343afc0777a5f`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
