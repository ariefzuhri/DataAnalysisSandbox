import pandas as pd

AGE_ORDER = ["Youth", "Adults", "Seniors"]
GENDER_ORDER = ["Male", "Female", "Prefer not to say"]


def ordered_category(df, col, order):
    df[col] = pd.Categorical(df[col], categories=order, ordered=True)
    return df.sort_values(col).reset_index(drop=True)


def segment_customers(df, key, order=None):
    out = df.groupby(key).customer_id.nunique().reset_index()
    out = out.rename(columns={"customer_id": "customer_count"})
    if order:
        out = ordered_category(out, key, order)
    return out
