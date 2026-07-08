"""
CLI entry point for the trading bot.
"""
import argparse
import sys
from typing import Optional
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import validate_order_inputs, ValidationError
from bot.config import Config
from bot.logger import logger


def parse_arguments() -> argparse.Namespace:
    """
    Parse command line arguments.
    
    Returns:
        Parsed arguments namespace.
    """
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a MARKET BUY order
  python cli.py BTCUSDT BUY MARKET 0.001
  
  # Place a LIMIT SELL order
  python cli.py BTCUSDT SELL LIMIT 0.001 --price 50000
  
  # Place a MARKET SELL order
  python cli.py ETHUSDT SELL MARKET 0.01
        """
    )
    
    parser.add_argument(
        "symbol",
        help="Trading symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    
    parser.add_argument(
        "side",
        help="Order side: BUY or SELL"
    )
    
    parser.add_argument(
        "order_type",
        help="Order type: MARKET or LIMIT"
    )
    
    parser.add_argument(
        "quantity",
        type=float,
        help="Order quantity"
    )
    
    parser.add_argument(
        "--price",
        type=float,
        help="Order price (required for LIMIT orders)"
    )
    
    parser.add_argument(
        "--time-in-force",
        default="GTC",
        choices=["GTC", "IOC", "FOK"],
        help="Time in force for LIMIT orders (default: GTC)"
    )
    
    return parser.parse_args()


def print_order_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None
) -> None:
    """
    Print order request summary.
    
    Args:
        symbol: Trading symbol.
        side: Order side.
        order_type: Order type.
        quantity: Order quantity.
        price: Order price (if applicable).
    """
    print("\n" + "="*50)
    print("ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"Symbol:      {symbol}")
    print(f"Side:        {side}")
    print(f"Order Type:  {order_type}")
    print(f"Quantity:    {quantity}")
    if price is not None:
        print(f"Price:       {price}")
    print("="*50 + "\n")


def main() -> int:
    """
    Main entry point for the CLI.
    
    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        # Parse command line arguments
        args = parse_arguments()
        
        # Validate configuration
        try:
            Config.validate()
        except ValueError as e:
            logger.error(f"Configuration error: {str(e)}")
            print(f"ERROR: {str(e)}")
            print("\nPlease ensure BINANCE_API_KEY and BINANCE_API_SECRET are set in .env file")
            return 1
        
        # Validate inputs
        try:
            symbol, side, order_type, quantity, price = validate_order_inputs(
                symbol=args.symbol,
                side=args.side,
                order_type=args.order_type,
                quantity=args.quantity,
                price=args.price
            )
        except ValidationError as e:
            logger.error(f"Validation error: {str(e)}")
            print(f"ERROR: {str(e)}")
            return 1
        
        # Print order summary
        print_order_summary(symbol, side, order_type, quantity, price)
        
        # Initialize client and order manager
        client = BinanceFuturesClient()
        order_manager = OrderManager(client)
        
        # Place the order
        response = order_manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            time_in_force=args.time_in_force
        )
        
        # Print order response
        print("\n" + "="*50)
        print("ORDER RESPONSE")
        print("="*50)
        print(OrderManager.format_order_response(response))
        print("="*50 + "\n")
        
        print("SUCCESS: Order placed successfully!")
        logger.info("Order placement completed successfully")
        
        return 0
        
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        print("\nOperation cancelled by user")
        return 1
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        print(f"\nERROR: {str(e)}")
        print("Check logs/trading_bot.log for details")
        return 1


if __name__ == "__main__":
    sys.exit(main())
