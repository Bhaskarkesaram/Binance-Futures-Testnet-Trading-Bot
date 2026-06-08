# Binance Futures Testnet Trading Bot

## Overview

This project is a CLI-based Trading Bot developed in Python for Binance Futures Testnet (USDT-M).

The bot allows users to place MARKET and LIMIT orders on Binance Futures Testnet while providing input validation, structured logging, exception handling, and a clean code structure.

This project was developed as part of the Python Developer Application Task.

---

## Features

* Place MARKET Orders
* Place LIMIT Orders
* Support BUY and SELL sides
* Binance Futures Testnet Integration
* Command Line Interface (CLI)
* Input Validation
* Request and Response Logging
* Exception Handling
* Modular Code Structure

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   ├── market_order.log
│   └── limit_order.log
│
├── .env
├── .gitignore
├── cli.py
├── README.md
└── requirements.txt
```

---

## Requirements

* Python 3.9+
* Binance Futures Testnet Account
* Binance Futures Testnet API Key
* Binance Futures Testnet Secret Key

---

## Installation

### Clone Repository

```bash
git clone <repository_url>
cd trading_bot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_SECRET_KEY=YOUR_SECRET_KEY
```

---

## Binance Futures Testnet

This project uses the Binance Futures Testnet environment.

Base URL:

```text
https://testnet.binancefuture.com
```

Generate API credentials from Binance Futures Testnet before running the application.

---

## Usage

### MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

---

## Input Parameters

| Parameter | Description               | Example |
| --------- | ------------------------- | ------- |
| symbol    | Trading pair              | BTCUSDT |
| side      | BUY or SELL               | BUY     |
| type      | MARKET or LIMIT           | MARKET  |
| quantity  | Order quantity            | 0.001   |
| price     | Required for LIMIT orders | 120000  |

---

## Validation

The application validates:

* Order Side (BUY / SELL)
* Order Type (MARKET / LIMIT)
* Quantity > 0
* Price > 0 for LIMIT Orders
* Required CLI Arguments

---

## Logging

All API requests and responses are logged.

Generated log files:

```text
logs/
├── market_order.log
└── limit_order.log
```

Example Log Entry:

```text
2026-06-08 10:15:23 | INFO | REQUEST | BTCUSDT | BUY | MARKET | 0.001

2026-06-08 10:15:24 | INFO | RESPONSE | {
    'orderId': 123456789,
    'status': 'FILLED'
}
```

---

## Error Handling

The application handles:

* Invalid User Input
* Missing Arguments
* Binance API Errors
* Network Failures
* Invalid Order Parameters

---

## Sample Output

```text
===========================================
ORDER REQUEST
===========================================

Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

===========================================
ORDER SUCCESS
===========================================

Order ID      : 123456789
Status        : FILLED
Executed Qty  : 0.001
```

---

## Assumptions

* User has a valid Binance Futures Testnet account.
* User has generated Binance Futures Testnet API credentials.
* Testnet account contains sufficient virtual balance.
* Internet connection is available during execution.
* Binance Futures Testnet services are operational.

---

## Dependencies

```text
python-binance
python-dotenv
rich
```

---

## Future Improvements

* Stop-Limit Order Support
* OCO Order Support
* Interactive CLI Menu
* Real-Time Price Display
* Order History Tracking
* Portfolio Monitoring

---

## Author

Bhaskar Kesaram

Binance Futures Testnet Trading Bot
