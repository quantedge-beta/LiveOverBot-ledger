# Live Over Bot · Signal Ledger

Append-only record of every signal Live Over Bot posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 2 |
| Settled | 1 |
| Pending | 1 |
| Wins / Losses / Void | 1 / 0 / 0 |
| Win rate | 100.0% |
| ROI (flat 1u) | +110.0% |
| Net units | +1.10u |
| Max drawdown | 0.00u |

Updated 2027-01-01 10:32 UTC · 3 events · last hash `25088e3b0c85247228bbb7996b30839e246359405b5471fef3707a2098e81986`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
