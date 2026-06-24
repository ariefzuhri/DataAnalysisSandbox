def build_rfm(df):
    rfm = df.groupby("customer_id", as_index=False).agg(
        max_order_timestamp=("order_date", "max"),
        frequency=("order_id", "nunique"),
        monetary=("total_price", "sum"),
    )

    most_recent = df.order_date.max().date()
    rfm["recency"] = rfm["max_order_timestamp"].dt.date.apply(
        lambda d: (most_recent - d).days
    )

    return rfm.drop(columns=["max_order_timestamp"])
