"""Recompute the hash chain.  Usage: python verify_chain.py events.jsonl
Each event: hash = sha256(prev_hash + canonical JSON of {signal_id, event, utc_ts, data}).
If any past event was edited, removed or reordered, the chain breaks and this script says where."""
import hashlib
import json
import sys


def main(path):
    prev, n = "0" * 64, 0
    with open(path, encoding="utf-8") as f:
        for line in filter(str.strip, f):
            n += 1
            ev = json.loads(line)
            body = json.dumps({k: ev[k] for k in ("signal_id", "event", "utc_ts", "data")}, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            if ev["prev_hash"] != prev or hashlib.sha256((prev + body).encode("utf-8")).hexdigest() != ev["hash"]:
                print(f"BROKEN at event {n} ({ev['signal_id']} {ev['event']})")
                return 1
            prev = ev["hash"]
    print(f"OK: {n} events, chain intact. Last hash: {prev}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "events.jsonl"))
