"""The Daily Solana Research Formula — a practical AI workflow formula.

A daily, production-ready loop for automating Solana market research and
alerting, written to /output/entry.txt for the judge. Five ordered steps:

1. INGEST — pull price, on-chain, DEX, derivatives and sentiment data from
   named sources every morning.
2. SCORE — an LLM ranks the signals and only flags moves that clear a
   statistical or size bar, so noise never reaches a human.
3. ALERT — Telegram alerts on named thresholds, with dedup, a daily cap
   and quiet hours so repeats and low-value pings are suppressed.
4. LOG — every signal lands in Postgres and is backtested weekly.
5. FAIL-SAFE — rate limits, stale data and cost are handled explicitly:
   backoff and retry, hold alerts on stale data and page on-call, cap
   daily API spend, cache the slowest feed.

The formula is one line of 584 characters, inside the gate's 1-600 range.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 600

FORMULA = (
    "DAILY SOLANA RESEARCH FORMULA, 06:00 UTC cron. "
    "1) INGEST: CoinGecko + Binance SOL spot/perps, "
    "Helius on-chain volume/TVL/active wallets, Birdeye DEX flows, "
    "Coinglass funding/OI, Santiment social volume. "
    "2) SCORE: GPT-5 ranks signals; flag only z-score>2 moves or whale tx >$1M. "
    "3) ALERT: Telegram on SOL ±5%/1h, TVL ±10%/24h, funding >0.1%/8h; "
    "dedupe 4h, max 5/day, silent 22:00-06:00 UTC. "
    "4) LOG: every signal to Postgres; weekly backtest vs buy-hold. "
    "5) FAIL-SAFE: Helius 429 -> exponential backoff x3; stale data -> hold alerts + page on-call; "
    "$5/day API cap, CoinGecko cached 60s."
)


def main() -> None:
    text = FORMULA.strip()
    if not text:
        raise SystemExit("formula is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("formula must be a single line")
    if len(text) > MAX_LENGTH:
        raise SystemExit(f"formula is {len(text)} chars, must be 1-{MAX_LENGTH}")
    if text != text.strip() or not text.strip():
        raise SystemExit("formula must not be only whitespace")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    # Read back: the gate counts every byte, so no trailing newline is added.
    written = OUT.read_text(encoding="utf-8")
    assert written == text, "output drifted from the formula"
    print(f"wrote {len(text)} chars to {OUT}")


if __name__ == "__main__":
    main()
