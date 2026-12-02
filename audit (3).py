
def audit_market_data(data):

    required_columns = [
        "date", "asset", "currency",
        "price", "daily_return", "fx_to_inr"
    ]

    missing = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

    if data[required_columns].isnull().any().any():
        raise ValueError("Missing values detected")

    if (data["price"] <= 0).any():
        raise ValueError("Invalid price detected")

    if (data["fx_to_inr"] <= 0).any():
        raise ValueError("Invalid FX rate detected")

    return {
        "status": "PASS",
        "total_records": len(data),
        "unique_assets": data["asset"].nunique()
    }
