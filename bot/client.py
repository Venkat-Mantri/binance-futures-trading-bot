import os
from binance.client import Client
from dotenv import load_dotenv

from bot.logging_config import setup_logger

logger = setup_logger("BinanceClient")


def get_futures_client() -> Client:
    """
    Creates and returns an authenticated Binance Futures Testnet client.
    """
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("Binance API key or secret not found in environment variables")
        raise EnvironmentError("Missing Binance API credentials")

    client = Client(
        api_key=api_key,
        api_secret=api_secret,
        testnet=True
    )

    logger.info("Binance Futures Testnet client initialized successfully")

    return client
