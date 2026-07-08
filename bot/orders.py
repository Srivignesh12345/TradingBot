"""
Order placement logic for the trading bot.
"""
from typing import Dict, Any, Optional
from bot.client import BinanceFuturesClient
from bot.logger import logger


class OrderManager:
    """Manager for placing and tracking orders."""
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize the order manager.
        
        Args:
            client: Binance Futures client instance.
        """
        self.client = client
        logger.debug("Initialized OrderManager")
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        """
        Place a market order.
        
        Args:
            symbol: Trading symbol.
            side: Order side (BUY or SELL).
            quantity: Order quantity.
            
        Returns:
            Order response from Binance.
        """
        logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        
        try:
            response = self.client.place_order(
                symbol=symbol,
                side=side,
                order_type="MARKET",
                quantity=quantity
            )
            
            logger.info(f"MARKET order placed successfully. Order ID: {response.get('orderId')}")
            return response
            
        except Exception as e:
            logger.error(f"Failed to place MARKET order: {str(e)}")
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading symbol.
            side: Order side (BUY or SELL).
            quantity: Order quantity.
            price: Order price.
            time_in_force: Time in force (GTC, IOC, FOK, etc.).
            
        Returns:
            Order response from Binance.
        """
        logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
        
        try:
            response = self.client.place_order(
                symbol=symbol,
                side=side,
                order_type="LIMIT",
                quantity=quantity,
                price=price,
                time_in_force=time_in_force
            )
            
            logger.info(f"LIMIT order placed successfully. Order ID: {response.get('orderId')}")
            return response
            
        except Exception as e:
            logger.error(f"Failed to place LIMIT order: {str(e)}")
            raise
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Place an order (MARKET or LIMIT).
        
        Args:
            symbol: Trading symbol.
            side: Order side (BUY or SELL).
            order_type: Order type (MARKET or LIMIT).
            quantity: Order quantity.
            price: Order price (required for LIMIT orders).
            time_in_force: Time in force for LIMIT orders.
            
        Returns:
            Order response from Binance.
        """
        if order_type == "MARKET":
            return self.place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            return self.place_limit_order(symbol, side, quantity, price, time_in_force)
        else:
            raise ValueError(f"Unsupported order type: {order_type}")
    
    @staticmethod
    def format_order_response(response: Dict[str, Any]) -> str:
        """
        Format order response for display.
        
        Args:
            response: Order response from Binance.
            
        Returns:
            Formatted string representation.
        """
        lines = [
            "Order Response:",
            f"  Order ID: {response.get('orderId', 'N/A')}",
            f"  Symbol: {response.get('symbol', 'N/A')}",
            f"  Side: {response.get('side', 'N/A')}",
            f"  Type: {response.get('type', 'N/A')}",
            f"  Status: {response.get('status', 'N/A')}",
            f"  Quantity: {response.get('origQty', 'N/A')}",
            f"  Executed Quantity: {response.get('executedQty', 'N/A')}",
            f"  Average Price: {response.get('avgPrice', 'N/A')}",
            f"  Price: {response.get('price', 'N/A')}",
            f"  Time: {response.get('transactTime', 'N/A')}"
        ]
        return "\n".join(lines)
