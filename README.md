# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 13 |
| Settled | 11 |
| Pending | 2 |
| Wins / Losses / Void | 5 / 5 / 1 |
| Win rate | 50.0% |
| ROI (flat 1u) | -7.7% |
| Net units | −0.78u |
| Max drawdown | 3.50u |

Updated 2027-01-02 15:16 UTC · 24 events · last hash `a132ee80d1ef6c38e13cf9623c01e53a3f576153b4b94f354e9ea2063479af81`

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
