def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None
) -> None:
    """
    Validates order parameters before placing an order.
    Raises ValueError if validation fails.
    """

    if not symbol or not symbol.endswith("USDT"):
        raise ValueError("Invalid symbol. Only USDT-M pairs are supported (e.g., BTCUSDT).")

    if side not in {"BUY", "SELL"}:
        raise ValueError("Invalid side. Must be BUY or SELL.")

    if order_type not in {"MARKET", "LIMIT"}:
        raise ValueError("Invalid order type. Must be MARKET or LIMIT.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
