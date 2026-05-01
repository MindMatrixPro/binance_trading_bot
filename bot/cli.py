import argparse
from bot.validators import validate_inputs
from bot.client import place_order
from bot.logging_config import logger


def print_divider():
    print("=" * 45)


def print_header(text):
    print_divider()
    print(f"  {text}")
    print_divider()


def print_order_summary(symbol, side, order_type, quantity, price):
    print_header("ORDER SUMMARY")
    print(f"  Symbol     : {symbol.upper()}")
    print(f"  Side       : {side.upper()}")
    print(f"  Type       : {order_type.upper()}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print_divider()


def print_success(result):
    print_header("** ORDER PLACED SUCCESSFULLY **")
    print(f"  Order ID   : {result.get('orderId')}")
    print(f"  Status     : {result.get('status')}")
    print(f"  Executed   : {result.get('executedQty')}")
    print(f"  Avg Price  : {result.get('avgPrice', 'N/A')}")
    print_divider()


def print_failure(msg):
    print_divider()
    print(f"  !! ORDER FAILED: {msg}")
    print_divider()


def print_error(label, msg):
    print_divider()
    print(f"  !! {label}: {msg}")
    print_divider()


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet - Trading Bot"
    )

    parser.add_argument("--symbol",   required=True,              help="Trading pair. Example: BTCUSDT")
    parser.add_argument("--side",     required=True,              help="BUY or SELL")
    parser.add_argument("--type",     required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True,              help="Order quantity. Example: 0.01")
    parser.add_argument("--price",    required=False, default=None, help="Limit price (only for LIMIT orders)")

    args = parser.parse_args()

    try:
        # Run all checks before touching the API
        validate_inputs(args.symbol, args.side, args.order_type, args.quantity, args.price)

        # Show a summary of what we are about to send
        print_order_summary(args.symbol, args.side, args.order_type, args.quantity, args.price)

        # Send the order to Binance
        result = place_order(args.symbol, args.side, args.order_type, args.quantity, args.price)

        if "orderId" in result:
            print_success(result)
        else:
            # Binance returned an error message instead of an order
            error_msg = result.get("msg", str(result))
            print_failure(error_msg)
            logger.error(f"Order failed: {result}")

    except ValueError as e:
        print_error("VALIDATION ERROR", str(e))
        logger.error(f"Validation failed: {e}")

    except Exception as e:
        print_error("UNEXPECTED ERROR", str(e))
        logger.error(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()