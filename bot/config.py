"""
Configuration management for Binance Futures Testnet API credentials.
"""
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for Binance API credentials and settings."""
    
    # Binance Futures Testnet Configuration
    BASE_URL: str = "https://testnet.binancefuture.com"
    
    # API Credentials (loaded from environment variables)
    API_KEY: str = os.getenv("BINANCE_API_KEY", "")
    API_SECRET: str = os.getenv("BINANCE_API_SECRET", "")
    
    # Logging Configuration
    LOG_DIR: Path = Path("logs")
    LOG_FILE: Path = LOG_DIR / "trading_bot.log"
    
    @classmethod
    def validate(cls) -> bool:
        """
        Validate that required configuration is present.
        
        Returns:
            bool: True if configuration is valid, False otherwise.
        """
        if not cls.API_KEY:
            raise ValueError("BINANCE_API_KEY not found in environment variables")
        if not cls.API_SECRET:
            raise ValueError("BINANCE_API_SECRET not found in environment variables")
        return True
    
    @classmethod
    def ensure_log_dir(cls) -> None:
        """Ensure the log directory exists."""
        cls.LOG_DIR.mkdir(parents=True, exist_ok=True)
