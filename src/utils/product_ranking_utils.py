def ranked_products(df, col="quantity_x", n=5):
    agg = df.groupby("product_name")[col].sum().reset_index()
    agg = agg.sort_values(col, ascending=False)
    return agg.head(n), agg.tail(n).sort_values("quantity_x")
