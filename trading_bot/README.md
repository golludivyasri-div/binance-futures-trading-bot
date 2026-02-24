# Binance Futures Testnet Trading Bot

## Setup

1. Clone repository
2. Create virtual environment
3. Install dependencies:
   pip install -r requirements.txt
4. Add .env file with:
   BINANCE_API_KEY=...
   BINANCE_API_SECRET=...

## Run Examples

Market Order:
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

Limit Order:
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 62000

## Assumptions
- USDT-M Futures only
- Binance minimum notional = 100 USDT
- LIMIT price must follow Binance rules