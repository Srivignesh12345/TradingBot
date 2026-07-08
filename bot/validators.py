"""
Input validation for trading bot CLI arguments.
"""
from typing import Optional


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.
    
    Args:
        symbol: Trading symbol (e.g., BTCUSDT).
        
    Returns:
        Validated symbol in uppercase.
        
    Raises:
        ValidationError: If symbol is invalid.
    """
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    symbol = symbol.upper().strip()
    
    if len(symbol) < 6 or not symbol.endswith("USDT"):
        raise ValidationError(
            f"Invalid symbol '{symbol}'. Must be a valid USDT pair (e.g., BTCUSDT)"
        )
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY or SELL).
        
    Returns:
        Validated side in uppercase.
        
    Raises:
        ValidationError: If side is invalid.
    """
    if not side:
        raise ValidationError("Side cannot be empty")
    
    side = side.upper().strip()
    
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side '{side}'. Must be BUY or SELL")
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET or LIMIT).
        
    Returns:
        Validated order type in uppercase.
        
    Raises:
        ValidationError: If order type is invalid.
    """
    if not order_type:
        raise ValidationError("Order type cannot be empty")
    
    order_type = order_type.upper().strip()
    
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT")
    
    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity.
        
    Returns:
        Validated quantity.
        
    Raises:
        ValidationError: If quantity is invalid.
    """
    if quantity <= 0:
        raise ValidationError(f"Invalid quantity '{quantity}'. Must be greater than 0")
    
    return quantity


def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    """
    Validate order price.
    
    Args:
        price: Order price (required for LIMIT orders).
        order_type: Order type.
        
    Returns:
        Validated price.
        
    Raises:
        ValidationError: If price is invalid.
    """
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders")
        if price <= 0:
            raise ValidationError(f"Invalid price '{price}'. Must be greater than 0")
        return price
    return None


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None
) -> tuple:
    """
    Validate all order inputs.
    
    Args:
        symbol: Trading symbol.
        side: Order side.
        order_type: Order type.
        quantity: Order quantity.
        price: Order price (optional for MARKET, required for LIMIT).
        
    Returns:
        Tuple of validated inputs (symbol, side, order_type, quantity, price).
        
    Raises:
        ValidationError: If any input is invalid.
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    validated_price = validate_price(price, validated_order_type)
    
    return (
        validated_symbol,
        validated_side,
        validated_order_type,
        validated_quantity,
        validated_price
    )
