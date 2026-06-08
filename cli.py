import argparse

from rich.console import Console
from rich.panel import Panel

from bot.orders import OrderService

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

console = Console()


def print_success(response):

    console.print(
        Panel.fit(
            f"""
Order ID      : {response.get('orderId')}
Status        : {response.get('status')}
Executed Qty  : {response.get('executedQty')}
""",
            title="ORDER SUCCESS"
        )
    )


def main():

    parser = argparse.ArgumentParser(
        description=
        "Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True
    )

    parser.add_argument(
        "--price",
        required=False
    )

    args = parser.parse_args()

    try:

        symbol = (
            args.symbol.upper()
        )

        side = validate_side(
            args.side
        )

        order_type = (
            validate_order_type(
                args.type
            )
        )

        quantity = (
            validate_quantity(
                args.quantity
            )
        )

        service = OrderService()

        console.print(
            Panel.fit(
                f"""
Symbol   : {symbol}
Side     : {side}
Type     : {order_type}
Quantity : {quantity}
""",
                title="ORDER REQUEST"
            )
        )

        if order_type == "MARKET":

            response = (
                service.place_market_order(
                    symbol,
                    side,
                    quantity
                )
            )

        else:

            price = (
                validate_price(
                    args.price
                )
            )

            response = (
                service.place_limit_order(
                    symbol,
                    side,
                    quantity,
                    price
                )
            )

        print_success(
            response
        )

    except Exception as e:

        console.print(
            Panel.fit(
                str(e),
                title="ERROR"
            )
        )


if __name__ == "__main__":
    main()