# Live Over Bot · Signal Ledger

Append-only record of every signal Live Over Bot posted. Paper signals: no bets are placed.

| Metric | Value |
|---|---|
| Signals | 2 |
| Settled | 0 |
| Pending | 2 |
| Wins / Losses / Void | 0 / 0 / 0 |
| Win rate | – |
| ROI (flat 1u) | – |
| Net units | +0.00u |
| Max drawdown | 0.00u |

Updated 2027-01-01 10:04 UTC · 2 events · last hash `778bedc249c640a5a8c6bd37413563200490e6959bb8eaf4f54fcfd0cd05cfd1`

## Files
- `ledger.csv`: one row per signal
- `events.jsonl`: every event with its hash; each hash includes the previous one
- `verify_chain.py`: recompute the chain yourself (`python verify_chain.py events.jsonl`)

## Rules
- Stake: 1 unit per signal, settled at the posted odds, on the 90-minute score.
- WIN = (odds − 1) units, LOSS = −1 unit, VOID / EXPIRED = 0.
- VOID: match abandoned or cancelled, or the signal could not be posted live in time. EXPIRED: no official result within 72 hours.

_18+ · Past results do not guarantee future results._
