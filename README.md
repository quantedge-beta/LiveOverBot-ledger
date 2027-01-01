# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 4 |
| Settled | 2 |
| Pending | 2 |
| Wins / Losses / Void | 2 / 0 / 0 |
| Win rate | 100.0% |
| ROI (flat 1u) | +98.8% |
| Net units | +1.98u |
| Max drawdown | 0.00u |

Updated 2027-01-01 11:44 UTC · 6 events · last hash `b6da6b3b8cabe2706070c277541a63baaf3ebb39ef36568e6d3aed9e76c5760c`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
