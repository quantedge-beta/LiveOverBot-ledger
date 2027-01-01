# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 5 |
| Settled | 4 |
| Pending | 1 |
| Wins / Losses / Void | 2 / 2 / 0 |
| Win rate | 50.0% |
| ROI (flat 1u) | -0.6% |
| Net units | −0.03u |
| Max drawdown | 2.00u |

Updated 2027-01-01 14:42 UTC · 9 events · last hash `d6895c891d0b8510b0e35b4708c97f1cc6053def4786ca195325ce20af2e514c`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
