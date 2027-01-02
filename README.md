# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 13 |
| Settled | 10 |
| Pending | 3 |
| Wins / Losses / Void | 5 / 4 / 1 |
| Win rate | 55.6% |
| ROI (flat 1u) | +2.5% |
| Net units | +0.23u |
| Max drawdown | 3.50u |

Updated 2027-01-02 15:06 UTC · 23 events · last hash `8faf0798c91038bcb64c2087eff9d273bc0e5d27097ddac36136517ab6150168`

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
