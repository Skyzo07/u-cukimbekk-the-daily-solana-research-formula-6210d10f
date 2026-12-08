#!/usr/bin/env python3
"""The Daily Solana Research Formula — writes the formula to /output/entry.txt.

Deterministic, stdlib only, no network, no secrets.
"""
import os

FORMULA = (
    "SOLANA DAILY RESEARCH PIPELINE, cron 07:00 UTC. INGEST: CoinGecko price/mcap, "
    "Birdeye DEX volume + new pairs, Helius whale transfers + program calls, Dune "
    "TVL/fees, Pyth oracle prices, LunarCrush sentiment — all to Postgres. SCORE: "
    "30d z-scores; triggers SOL ±5%/24h, volume 3x median, whale >$1M, funding "
    "±0.05%, new-token liquidity <$50k. DECIDE: LLM (GPT-4o-mini) ranks triggers "
    "1–10, keeps ≥7. ALERT: Telegram digest 07:30 UTC; severity ≥9 pages "
    "instantly; event-hash dedupe + 6h cooldown kills repeats. AUDIT: retry 3x "
    "backoff, stale feed >15min pages, every run logged, cost capped at $2/day."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text) <= 600, "entry must be 1-600 chars, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
