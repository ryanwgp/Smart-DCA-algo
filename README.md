# Smart DCA

A small Python experiment to test one question: does "buying the dip" on top of a regular monthly investment beat plain dollar-cost averaging (DCA)?

The idea was a bot that invests a fixed amount in VOO every month, then adds extra money when market signals suggest prices are temporarily low. Before running it with real money, I built a backtest to see whether the extra rules were worth it. They weren't, so I stopped here. This repo is kept as a record of that test and what I learned building it.

## Status

Archived experiment. The backtest runs. The live trading path was never finished (see Known gaps), on purpose: the backtest answered the question first.

## How it works

**Baseline.** Invest a fixed amount ($1,000 by default) on the first trading day of each month.

**Extra buys.** Each signal below adds a set amount when it fires, then waits out a cooldown so one dip doesn't trigger a buy every day.

| Signal | Fires when | Extra buy | Cooldown |
|---|---|---|---|
| RSI | 14-day RSI drops below 30 | $250 | 5 days |
| VIX | VIX rises above 25 | $300 | 3 days |
| Price drop | VOO falls more than 10% over 5 trading days | $300 | 7 days |
| SMA | 50-day average is below the 200-day average | $200 | 10 days |
| MACD | MACD line is below its signal line | $200 | 10 days |

All thresholds, amounts and cooldowns live in `config.py`.

**Backtest.** `backtest.py` pulls VOO daily prices for 2018 through 2024 from Yahoo Finance, computes the indicators with pandas, replays the rules day by day, and prints the result next to a plain monthly DCA benchmark over the same period.

**Live bot (unfinished).** `main.py` was meant to run once a day as a Render cron job (`render.yaml`), check the signals (`calculate.py`, `indicators.py`), remember when each one last fired (`signal_memory.json`), and place orders through the Alpaca API (`helpers.py`, `trade.py`).

## Files

| File | Purpose |
|---|---|
| `backtest.py` | Historical simulation and DCA benchmark |
| `config.py` | Ticker, dates, thresholds, buy amounts, cooldowns |
| `strategy.py` | Earlier Backtrader version of the strategy (RSI only) |
| `main.py` | Daily entry point for the live bot |
| `calculate.py` | Checks signals against thresholds and cooldowns |
| `indicators.py` | Live RSI, VIX and Fear & Greed lookups |
| `helpers.py` | Alpaca market calendar check for the first trading day |
| `utils.py` | Reads and writes the signal memory file |
| `render.yaml` | Render cron job definition |

## Running the backtest

```bash
pip install yfinance pandas numpy
python backtest.py
```

Change the period, ticker or rules in `config.py`.

## Results

The short version: in the backtest (VOO, 2018 to 2024), the extra rules did not beat plain monthly DCA in a way that justified the added complexity. A steady monthly investment into a broad index fund was as good or better. I stopped the build there.

Why that result makes sense:

- **Markets rise more often than they fall.** Cash kept aside for dips usually misses gains while it waits. Signals that fire often add money at roughly random times, which is close to plain DCA anyway.
- **The two strategies invest different totals.** Smart DCA puts in more money than the benchmark, so a bigger ending balance doesn't mean it did better. Return per dollar is the fairer comparison, and even that ignores the cost of keeping cash ready for dips.
- **Several signals measure the same thing.** RSI, a sharp price drop and the SMA and MACD rules tend to fire together in a sell-off, so the strategy ends up making one big bet rather than several independent ones.
- **The test period mattered.** 2018 to 2024 had a few deep drops (late 2018, early 2020, 2022), each followed by a recovery. Results like this are sensitive to the window chosen.

## Known gaps

These are left as they are, since the project stopped at the backtest stage:

- `backtest.py` contains the same script three times, so it runs and prints three times.
- The VIX rule is in `config.py` but the backtest never downloads VIX data, so it never fires there.
- The SMA and MACD rules check whether one line is below the other, not the day it crosses. During a long downturn they fire every cooldown period, not once.
- The monthly baseline only buys when the 1st of the month is a trading day, in both the strategy and the benchmark, so some months are skipped.
- `main.py` and `calculate.py` import settings that `config.py` doesn't define yet (`BASELINE_MONTHLY_DCA`, `SIGNAL_THRESHOLDS`, Alpaca keys), and they call `get_spy_drop_pct`, which isn't written. `trade.py` is empty, so no orders are placed.
- The Fear & Greed lookup reads a CNN page that no longer exists.
- The cron schedule in `render.yaml` (`0 185 * * *`) isn't a valid hour.
- `MAX_PRINCIPAL` is set but not enforced.

## My conclusions

This was a learning project for Git, Python and working with market data and a brokerage API. It was also a practical case of testing an idea against a simple baseline before automating it. Here the baseline won, so the bot was never put in front of real money.

## Disclaimer

For learning only. Not investment advice.
