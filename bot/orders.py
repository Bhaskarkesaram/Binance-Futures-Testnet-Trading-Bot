from binance.exceptions import (
    BinanceAPIException,
    BinanceRequestException
)

from bot.client import BinanceClient
from bot.logging_config import get_logger


class OrderService:

    def __init__(self):
        self.client = BinanceClient()

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        logger = get_logger(
            "market_order.log"
        )

        try:

            logger.info(
                f"REQUEST | {symbol} | "
                f"{side} | MARKET | {quantity}"
            )

            response = (
                self.client.create_market_order(
                    symbol,
                    side,
                    quantity
                )
            )

            logger.info(
                f"RESPONSE | {response}"
            )

            return response

        except (
            BinanceAPIException,
            BinanceRequestException
        ) as e:

            logger.error(str(e))
            raise

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        logger = get_logger(
            "limit_order.log"
        )

        try:

            logger.info(
                f"REQUEST | {symbol} | "
                f"{side} | LIMIT | "
                f"{quantity} | {price}"
            )

            response = (
                self.client.create_limit_order(
                    symbol,
                    side,
                    quantity,
                    price
                )
            )

            logger.info(
                f"RESPONSE | {response}"
            )

            return response

        except (
            BinanceAPIException,
            BinanceRequestException
        ) as e:

            logger.error(str(e))
            raise