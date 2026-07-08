# Binance Futures Testnet Trading Bot

A simplified Python trading bot for placing orders on Binance Futures Testnet (USDT-M) with proper logging, error handling, and a clean CLI interface.

## Features

- Place MARKET and LIMIT orders on Binance Futures Testnet
- Support both BUY and SELL orders
- Input validation with clear error messages
- Structured logging to file
- Exception handling for API errors and network failures
- Clean CLI interface with argparse

## Project Structure

```
trading_bot/
│── bot/
│     ├── __init__.py       # Package initialization
│     ├── client.py         # Binance API wrapper
│     ├── orders.py         # Order placement logic
│     ├── validators.py     # Input validation
│     ├── logger.py         # Logging configuration
│     └── config.py         # Configuration management
│
├── logs/                   # Log files directory
├── cli.py                  # CLI entry point
├── .env                    # API credentials (not in git)
├── .env.example           # Example .env file
├── .gitignore             # Git ignore rules
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup

### 1. Prerequisites

- Python 3.7 or higher
- Binance Futures Testnet account

### 2. Get Binance Testnet API Credentials

1. Register and activate a Binance Futures Testnet account at: https://testnet.binancefuture.com
2. Generate API credentials (API Key and Secret Key)
3. Note down your API Key and Secret Key

### 3. Clone or Download the Project

```bash
git clone <repository-url>
cd Trading Bot
```

### 4. Create Virtual Environment (Recommended)

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Unix/MacOS:
source venv/bin/activate
```

### 5. Install Dependencies

**On Windows (if `python` is not recognized):**
```bash
py -m pip install -r requirements.txt
```

**On Unix/MacOS:**
```bash
pip install -r requirements.txt
```

### 6. Configure API Credentials

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your Binance Testnet API credentials:
```
BINANCE_API_KEY=your_actual_api_key
BINANCE_API_SECRET=your_actual_api_secret
```

## Usage

### Place a MARKET BUY Order

**On Windows:**
```bash
py cli.py BTCUSDT BUY MARKET 0.001
```

**On Unix/MacOS:**
```bash
python cli.py BTCUSDT BUY MARKET 0.001
```

### Place a LIMIT SELL Order

**On Windows:**
```bash
py cli.py BTCUSDT SELL LIMIT 0.001 --price 50000
```

**On Unix/MacOS:**
```bash
python cli.py BTCUSDT SELL LIMIT 0.001 --price 50000
```

### Place a MARKET SELL Order

**On Windows:**
```bash
py cli.py ETHUSDT SELL MARKET 0.01
```

**On Unix/MacOS:**
```bash
python cli.py ETHUSDT SELL MARKET 0.01
```

### CLI Arguments

- `symbol`: Trading symbol (e.g., BTCUSDT, ETHUSDT) - **Required**
- `side`: Order side (BUY or SELL) - **Required**
- `order_type`: Order type (MARKET or LIMIT) - **Required**
- `quantity`: Order quantity - **Required**
- `--price`: Order price (required for LIMIT orders) - **Optional**
- `--time-in-force`: Time in force for LIMIT orders (GTC, IOC, FOK) - **Optional, default: GTC**

### Help

```bash
python cli.py --help
```

## Examples

### Example 1: MARKET BUY Order

```bash
python cli.py BTCUSDT BUY MARKET 0.001
```

Output:
```
==================================================
ORDER REQUEST SUMMARY
==================================================
Symbol:      BTCUSDT
Side:        BUY
Order Type:  MARKET
Quantity:    0.001
==================================================

INFO: Placing MARKET order: BUY 0.001 BTCUSDT
INFO: MARKET order placed successfully. Order ID: 123456789

==================================================
ORDER RESPONSE
==================================================
Order ID: 123456789
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Status: FILLED
Quantity: 0.001
Executed Quantity: 0.001
Average Price: 43250.50
Price: 0.0
Time: 1699999999999
==================================================

SUCCESS: Order placed successfully!
```

### Example 2: LIMIT SELL Order

```bash
python cli.py BTCUSDT SELL LIMIT 0.001 --price 44000
```

Output:
```
==================================================
ORDER REQUEST SUMMARY
==================================================
Symbol:      BTCUSDT
Side:        SELL
Order Type:  LIMIT
Quantity:    0.001
Price:       44000.0
==================================================

INFO: Placing LIMIT order: SELL 0.001 BTCUSDT @ 44000.0
INFO: LIMIT order placed successfully. Order ID: 123456790

==================================================
ORDER RESPONSE
==================================================
Order ID: 123456790
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Status: NEW
Quantity: 0.001
Executed Quantity: 0.0
Average Price: 0.0
Price: 44000.0
Time: 1699999999999
==================================================

SUCCESS: Order placed successfully!
```

## Logging

All API requests, responses, and errors are logged to `logs/trading_bot.log`.

The log file includes:
- Timestamp for each log entry
- Log level (DEBUG, INFO, ERROR)
- Detailed information about API calls
- Error messages and stack traces for debugging

Example log entry:
```
2024-01-15 10:30:45 - trading_bot - INFO - Placing MARKET order: BUY 0.001 BTCUSDT
2024-01-15 10:30:45 - trading_bot - DEBUG - Making POST request to https://testnet.binancefuture.com/fapi/v1/order with params: {...}
2024-01-15 10:30:46 - trading_bot - DEBUG - Response: {'orderId': '123456789', 'symbol': 'BTCUSDT', ...}
2024-01-15 10:30:46 - trading_bot - INFO - MARKET order placed successfully. Order ID: 123456789
```

## Error Handling

The bot handles various error scenarios:

1. **Configuration Errors**: Missing or invalid API credentials
2. **Validation Errors**: Invalid symbol, side, order type, quantity, or price
3. **API Errors**: Invalid requests, rate limits, authentication failures
4. **Network Errors**: Connection timeouts, network failures

All errors are logged to the log file with detailed information for debugging.

## Assumptions

1. The bot uses Binance Futures Testnet (USDT-M) exclusively
2. API credentials are stored in a `.env` file (not committed to version control)
3. Orders are placed with default time-in-force (GTC) for LIMIT orders
4. Quantity precision should match the symbol's requirements on Binance
5. The bot does not manage position sizing or risk management

## Code Quality

- **Structure**: Separation of concerns with distinct modules for client, orders, validation, logging, and configuration
- **Readability**: Clear function names, docstrings, and type hints
- **Error Handling**: Comprehensive exception handling with descriptive error messages
- **Logging**: Structured logging with appropriate log levels
- **Validation**: Input validation before API calls to prevent invalid requests

## Troubleshooting

### "Configuration error: BINANCE_API_KEY not found in environment variables"
- Ensure you have created a `.env` file with your API credentials
- Check that the `.env` file is in the project root directory

### "Invalid symbol" error
- Ensure the symbol is a valid USDT pair (e.g., BTCUSDT, ETHUSDT)
- Check that the symbol is available on Binance Futures Testnet

### "Invalid quantity" error
- Ensure the quantity is greater than 0
- Check the symbol's minimum order quantity requirements on Binance

### "HTTP Error: 400" or similar API errors
- Check the log file for detailed error information
- Verify your API credentials are correct
- Ensure you have sufficient balance in your testnet account

## License

This project is provided as-is for the hiring assessment task.

## Contact

For questions about this assessment, please contact the Primetrade.ai hiring team.
