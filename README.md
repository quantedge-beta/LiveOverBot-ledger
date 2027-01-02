# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 12 |
| Settled | 8 |
| Pending | 4 |
| Wins / Losses / Void | 4 / 4 / 0 |
| Win rate | 50.0% |
| ROI (flat 1u) | -5.3% |
| Net units | −0.42u |
| Max drawdown | 3.50u |

Updated 2027-01-02 14:24 UTC · 20 events · last hash `00e3b39350114a173d0e8311a10b02685c970dc5403f72fe13042e7066fcec83`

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
