import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv
import os

from bot.logging_config import logger

load_dotenv()

# Binance Futures Testnet base URL
BASE_URL = "https://testnet.binancefuture.com"

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")


def _sign_request(params: dict) -> str:
    # Binance requires every request to be signed with HMAC SHA256
    query_string = urlencode(params)
    signature = hmac.new(
        API_SECRET.encode("utf-8"),
        query_string.encode("utf-8"),
        hashlib.sha256
    )
    return signature.hexdigest()


def place_order(symbol, side, order_type, quantity, price=None):
    endpoint = "/fapi/v1/order"

    # Build the base request body
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
        "timestamp": int(time.time() * 1000),  # Binance needs milliseconds
    }

    # LIMIT orders need a price and timeInForce
    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"  # Good Till Cancelled

    # Sign and attach signature at the end
    params["signature"] = _sign_request(params)

    headers = {"X-MBX-APIKEY": API_KEY}

    logger.info(f"Placing order -> {params}")

    try:
        response = requests.post(
            BASE_URL + endpoint,
            params=params,
            headers=headers,
            timeout=10  # fail fast if server is slow
        )
        data = response.json()
        logger.info(f"Response received -> {data}")
        return data

    except requests.exceptions.ConnectionError:
        logger.error("Could not connect to Binance. Check your internet.")
        raise
    except requests.exceptions.Timeout:
        logger.error("Request timed out. Binance did not respond in time.")
        raise