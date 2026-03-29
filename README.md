# Binance Futures Testnet Trading Bot

## Overview
This is a simplified trading bot built in Python that places Market, Limit, and Stop orders on Binance Futures Testnet (USDT-M).  
The application is built with a modular structure, CLI interface, input validation, logging, and error handling.

## Features
- Place MARKET orders
- Place LIMIT orders
- Place STOP orders (Bonus)
- CLI input using argparse
- Input validation
- Logging of API requests and responses
- Error handling
- Modular structure (client, orders, validators, logging, CLI)

## Project Structure

trading_bot/
│
├── bot/
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ ├── logging_config.py
│
├── cli.py
├── logs/
├── .env
├── requirements.txt
└── README.md


## Setup Instructions

1. Create Binance Futures Testnet account
2. Generate API Key and Secret
3. Add keys in `.env` file:


BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
BASE_URL=https://testnet.binancefuture.com


4. Install dependencies:

pip install -r requirements.txt


## Usage Examples

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01


### Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000


### Stop Order (Bonus)

python cli.py --symbol BTCUSDT --side SELL --type STOP --quantity 0.01 --price 64000


## Output
The CLI prints:
- Order request summary
- Order response details (orderId, status, executedQty, avgPrice)
- Success/Failure message

## Logs
All API requests, responses, and errors are logged in:

logs/trading_bot.log


## Assumptions
- Only USDT-M Futures are used
- Only BTCUSDT symbol tested
- Stop order implemented as Stop-Limit

## Author
Python Trading Bot – Internship Assignment Submission