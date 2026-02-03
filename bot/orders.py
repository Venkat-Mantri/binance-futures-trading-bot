from typing import Dict, Any

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import get_futures_client
from bot.logging_config import setup_logger

logger = setup_logger("OrderEngine")


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None
) -> Dict[str, Any]:
    """
    Places a futures order on Binance Testnet.
    Returns the raw response from Binance.
    """

    client = get_futures_client()

    params: Dict[str, Any] = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    logger.info(f"SENT ORDER PARAMS: {params}")

    try:
        response = client.futures_create_order(**params)
        logger.info(f"RECEIVED RESPONSE: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e.message}")
        raise

    except BinanceRequestException as e:
        logger.error(f"Network error while contacting Binance: {str(e)}")
        raise

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise
