# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 8 |
| Settled | 7 |
| Pending | 1 |
| Wins / Losses / Void | 3 / 4 / 0 |
| Win rate | 42.9% |
| ROI (flat 1u) | -21.8% |
| Net units | −1.52u |
| Max drawdown | 3.50u |

Updated 2027-01-02 12:34 UTC · 15 events · last hash `e104b0b0c984bd179981c8a320b83291947b3edbf1145797b943961057462016`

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
