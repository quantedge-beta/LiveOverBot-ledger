# The Scouter · Signal Ledger

Append-only record of every signal The Scouter posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 7 |
| Settled | 7 |
| Pending | 0 |
| Wins / Losses / Void | 3 / 4 / 0 |
| Win rate | 42.9% |
| ROI (flat 1u) | -21.8% |
| Net units | −1.52u |
| Max drawdown | 3.50u |

Updated 2027-01-02 09:25 UTC · 14 events · last hash `ea7ad49985fb1a34a4ce9b5b1c4519a36de43c011592b2583dccd0b4bbced408`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
