"""
Binance Futures Testnet API client wrapper.
"""

import requests
from typing import Dict, Any, Optional
import hmac
import hashlib
import time
from bot.config import Config
from bot.logger import logger


class BinanceFuturesClient:
    """Client for interacting with Binance Futures Testnet API."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        api_secret: Optional[str] = None
    ):
        """
        Initialize the Binance Futures client.

        Args:
            api_key: Binance API key (defaults to Config.API_KEY).
            api_secret: Binance API secret (defaults to Config.API_SECRET).
        """
        self.api_key = api_key or Config.API_KEY
        self.api_secret = api_secret or Config.API_SECRET
        self.base_url = Config.BASE_URL

        # Validate credentials
        if not self.api_key:
            raise ValueError("BINANCE_API_KEY is empty or not loaded!")

        if not self.api_secret:
            raise ValueError("BINANCE_API_SECRET is empty or not loaded!")

        logger.debug(f"Initialized Binance Futures client for {self.base_url}")

    def get_server_time(self) -> int:
        """
        Get Binance Futures server time in milliseconds.
        
        Returns:
            Server time in milliseconds.
        """
        response = requests.get(
            f"{self.base_url}/fapi/v1/time",
            timeout=30
        )
        response.raise_for_status()
        return response.json()["serverTime"]

    def _generate_signature(self, params: Dict[str, Any]) -> str:
        """
        Generate HMAC SHA256 signature.
        """
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])

        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

        return signature

    def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = False
    ) -> Dict[str, Any]:
        """
        Make a request to Binance Futures Testnet.
        """

        url = f"{self.base_url}{endpoint}"
        params = params or {}

        headers = {
            "Content-Type": "application/json",
            "X-MBX-APIKEY": self.api_key
        }

        if signed:
            params["timestamp"] = self.get_server_time()
            params["recvWindow"] = 60000
            params["signature"] = self._generate_signature(params)

        logger.debug(f"URL: {url}")
        logger.debug(f"Headers: X-MBX-APIKEY={self.api_key[:8]}...")
        logger.debug(f"Params: {params}")

        try:
            if method == "GET":
                response = requests.get(
                    url,
                    params=params,
                    headers=headers,
                    timeout=30
                )

            elif method == "POST":
                response = requests.post(
                    url,
                    params=params,
                    headers=headers,
                    timeout=30
                )

            elif method == "DELETE":
                response = requests.delete(
                    url,
                    params=params,
                    headers=headers,
                    timeout=30
                )

            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            response.raise_for_status()

            data = response.json()

            logger.debug(f"Response: {data}")

            return data

        except requests.exceptions.HTTPError as e:
            error_msg = (
                f"HTTP Error: {e.response.status_code} - "
                f"{e.response.text}"
            )
            logger.error(error_msg)
            raise requests.RequestException(error_msg) from e

        except requests.exceptions.RequestException as e:
            error_msg = f"Request failed: {e}"
            logger.error(error_msg)
            raise requests.RequestException(error_msg) from e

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
        Place an order.
        """

        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": str(quantity)
        }

        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")

            params["price"] = str(price)
            params["timeInForce"] = time_in_force

        logger.info(
            f"Placing {side} {order_type} order "
            f"for {symbol}, quantity: {quantity}"
        )

        return self._request(
            "POST",
            endpoint,
            params=params,
            signed=True
        )

    def get_account_info(self) -> Dict[str, Any]:
        """
        Get Futures account information.
        """

        endpoint = "/fapi/v2/account"

        logger.info("Fetching account information")

        return self._request(
            "GET",
            endpoint,
            signed=True
        )

    def get_symbol_info(self, symbol: str) -> Dict[str, Any]:
        """
        Get symbol information.
        """

        endpoint = "/fapi/v1/exchangeInfo"

        params = {
            "symbol": symbol
        }

        logger.info(f"Fetching symbol info for {symbol}")

        return self._request(
            "GET",
            endpoint,
            params=params
        )