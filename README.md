# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 15 |
| Settled | 14 |
| Pending | 1 |
| Wins / Losses / Void | 6 / 7 / 1 |
| Win rate | 46.2% |
| ROI (flat 1u) | -13.5% |
| Net units | −1.75u |
| Max drawdown | 3.73u |

Updated 2027-01-02 17:09 UTC · 29 events · last hash `67ed7f9eda6dfacaa226bb1074f7a7e9b030d5f222cf162d159c481b8c2ceb4d`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- Quarter lines (x.25, x.75) split the stake in two: HALF WIN = (odds − 1) / 2, HALF LOSS = −0.5. They count as WIN / LOSS in the win rate.
- Whole lines (x.0) can PUSH: stake returned, 0 units, counted under Void.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
