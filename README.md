# makefun-solana-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Jonyzsiu/makefun-solana-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Jonyzsiu/makefun-solana-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A Python program that writes a practical AI workflow formula for automating daily Solana market research and alerting: a 06:00 UTC loop that ingests SOL spot/perps (CoinGecko, Binance), on-chain volume/TVL/wallets (Helius), DEX flows (Birdeye), funding/OI (Coinglass) and sentiment (Santiment), scores signals with GPT-5 (z-score > 2 or whale tx > $1M), alerts on Telegram with named thresholds, dedup and quiet hours, logs every signal to Postgres for weekly backtesting, and fails safely on rate limits, stale data and cost caps. 584 characters, inside the 1–600 gate.

## Run it

```sh
python3 main.py
```

It writes the 584-character formula to `/output/entry.txt` (no trailing newline, so the gate counts exactly 584 characters).

---

<sub>Entered on [make.fun](https://make.fun/?ref=vf6yenpr&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
