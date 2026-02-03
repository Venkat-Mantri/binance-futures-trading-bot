# Binance Futures Testnet Trading Bot

## Overview
A command-line Python application to place Market and Limit orders on
Binance Futures Testnet (USDT-M). The project is designed with a clean,
modular structure focusing on input validation, error handling, and
comprehensive logging.

This assignment demonstrates backend engineering practices such as
separation of concerns, secure credential management, and traceable
API interactions.

---

## Tech Stack
- Python 3.x
- python-binance
- argparse
- python-dotenv
- logging

---

## Project Structure
trading_bot_anything_ai/
│
├── bot/
│ ├── client.py # Binance Futures client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ └── logging_config.py # Centralized logging setup
│
├── cli.py # CLI entry point
├── .env # Environment variables (not committed)
├── requirements.txt
└── trading.log


---

## Setup
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies:
pip install -r requirements.txt

4. Create a `.env` file in the project root:
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret_key


---

## Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01


### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000


---

## Logging
All API requests, responses, and errors are logged to `trading.log`
for traceability and debugging.

---

## Validation & Error Handling
- User input is validated before any API call
- API and network errors are handled gracefully
- Invalid inputs fail fast with clear error messages

---

## Testnet API Note
During setup, Binance Futures Testnet prompted identity verification
while generating API keys across multiple login methods.

The application is fully implemented against Binance Futures Testnet
endpoints and is designed to work seamlessly once valid testnet
credentials are provided.

All core functionality—including CLI validation, request construction,
logging, and error handling—has been implemented as per the assignment
requirements.

---

## Assumptions
- Only USDT-M Futures pairs are supported
- The application is intended for Binance Futures Testnet usage only