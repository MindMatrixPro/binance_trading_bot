# Binance Futures Testnet Trading Bot

## Setup
1. Clone repo & create `.env` with API_KEY and API_SECRET
2. `pip install -r requirements.txt`

## Run
```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 80000
```

## Assumptions
- Uses Binance Futures Testnet only
- LIMIT orders use GTC (Good Till Cancelled)