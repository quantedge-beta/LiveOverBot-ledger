# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 6 |
| Settled | 6 |
| Pending | 0 |
| Wins / Losses / Void | 3 / 3 / 0 |
| Win rate | 50.0% |
| ROI (flat 1u) | -8.7% |
| Net units | −0.53u |
| Max drawdown | 3.00u |

Updated 2027-01-01 15:48 UTC · 12 events · last hash `6c3ba4f07eae1303ccb341c0971636c02fda5c5b80fc1f7f83a90cb729e103aa`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
