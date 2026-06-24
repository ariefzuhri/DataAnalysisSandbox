import os
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.join(script_dir, os.pardir)
sys.path.append(project_root)

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from babel.numbers import format_currency

from src.utils.customer_segmentation_utils import segment_customers
from src.utils.product_ranking_utils import ranked_products
from src.utils.rfm_utils import build_rfm
from src.viz.plotting_utils import (
    DEFAULT_COLOR,
    GRAY,
    LABEL_LARGE_SIZE,
    TITLE_LARGE_SIZE,
    barplot,
    lineplot,
)

sns.set_theme(style="whitegrid")


def create_daily_orders_df(df):
    return (
        df.resample(rule="D", on="order_date")
        .agg({"order_id": "nunique", "total_price": "sum"})
        .reset_index()
        .rename(columns={"order_id": "order_count", "total_price": "revenue"})
    )


def create_sum_order_items_df(df):
    return (
        df.groupby("product_name")
        .quantity_x.sum()
        .sort_values(ascending=False)
        .reset_index()
    )


all_df = pd.read_parquet("data/all_data_processed.parquet")

min_date = all_df["order_date"].min()
max_date = all_df["order_date"].max()

with st.sidebar:
    st.image("https://github.com/dicodingacademy/assets/raw/main/logo.png")

    start_date, end_date = st.date_input(
        label="Time Range",
        min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date],
    )

main_df = all_df[
    (all_df["order_date"] >= str(start_date)) & (all_df["order_date"] <= str(end_date))
]


daily_orders_df = create_daily_orders_df(main_df)
top5, bottom5 = ranked_products(main_df)
sum_order_items_df = create_sum_order_items_df(main_df)
gender_df = segment_customers(
    main_df, key="gender", order=["Male", "Female", "Prefer not to say"]
)
age_df = segment_customers(
    main_df, key="age_group", order=["Youth", "Adults", "Seniors"]
)
state_df = (
    segment_customers(main_df, key="state")
    .sort_values("customer_count", ascending=False)
    .reset_index(drop=True)
)
rfm_df = build_rfm(main_df)

st.header("Dicoding Collection Dashboard :sparkles:")

st.subheader("Daily Orders")

col1, col2 = st.columns(2)

with col1:
    total_orders = daily_orders_df.order_count.sum()
    st.metric("Total Orders", value=total_orders)

with col2:
    total_revenue = format_currency(
        daily_orders_df.revenue.sum(), "AUD", locale="es_CO"
    )
    st.metric("Total Revenue", value=total_revenue)


fig, ax = plt.subplots(figsize=(24, 12))

lineplot(
    daily_orders_df,
    x="order_date",
    y="order_count",
    ax=ax,
    label_size=LABEL_LARGE_SIZE,
    do_rotate=True,
)

st.pyplot(fig)

st.subheader("Top and Bottom Products")

fig, axes = plt.subplots(1, 2, figsize=(40, 16))

top5_highlight = [DEFAULT_COLOR] + [GRAY] * 4

barplot(
    df=top5,
    x="quantity_x",
    y="product_name",
    hue="product_name",
    colors=top5_highlight,
    ax=axes[0],
    title="Top-Performing Products",
    x_label="Number of Sales",
    title_size=TITLE_LARGE_SIZE,
    label_size=LABEL_LARGE_SIZE,
    inner_label=True,
)

barplot(
    df=bottom5,
    x="quantity_x",
    y="product_name",
    hue="product_name",
    colors=top5_highlight,
    ax=axes[1],
    title="Lower-Performing Products",
    x_label="Number of Sales",
    title_size=TITLE_LARGE_SIZE,
    label_size=LABEL_LARGE_SIZE,
    inner_label=True,
    invert=True,
)

st.pyplot(fig)

st.subheader("Customer Demographics")

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(20, 12))
    barplot(
        df=gender_df,
        x="gender",
        y="customer_count",
        hue="gender",
        colors=[GRAY, GRAY, DEFAULT_COLOR],
        ax=ax,
        title="Customer Count by Gender",
        title_size=TITLE_LARGE_SIZE,
        label_size=LABEL_LARGE_SIZE,
    )
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(20, 12))
    barplot(
        df=age_df,
        x="age_group",
        y="customer_count",
        hue="age_group",
        colors=[GRAY, GRAY, DEFAULT_COLOR],
        ax=ax,
        title="Customer Count by Age",
        title_size=TITLE_LARGE_SIZE,
        label_size=LABEL_LARGE_SIZE,
    )
    st.pyplot(fig)

fig, ax = plt.subplots(figsize=(20, 12))

barplot(
    df=state_df,
    x="customer_count",
    y="state",
    hue="state",
    colors=[DEFAULT_COLOR] + [GRAY] * 7,
    ax=ax,
    title="Customer Count by State",
    title_size=TITLE_LARGE_SIZE,
    label_size=LABEL_LARGE_SIZE,
)

st.pyplot(fig)

st.subheader("Top Customers by RFM Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    avg_recency = round(rfm_df.recency.mean(), 1)
    st.metric("Average Recency (days)", value=avg_recency)

with col2:
    avg_frequency = round(rfm_df.frequency.mean(), 2)
    st.metric("Average Frequency", value=avg_frequency)

with col3:
    avg_frequency = format_currency(rfm_df.monetary.mean(), "AUD", locale="es_CO")
    st.metric("Average Monetary", value=avg_frequency)


def rfm_plot(df, metric, ax, n=5):
    ascending = metric == "recency"
    subset = df.sort_values(metric, ascending=ascending).head(n)
    title = f"By {metric.capitalize()}"

    barplot(
        df=subset,
        x="customer_id",
        y=metric,
        hue="customer_id",
        order=subset["customer_id"].tolist(),
        colors=[DEFAULT_COLOR] * n,
        ax=ax,
        title=title,
        title_size=TITLE_LARGE_SIZE,
        label_size=LABEL_LARGE_SIZE,
    )


fig, axes = plt.subplots(1, 3, figsize=(40, 16))

rfm_plot(rfm_df, "recency", axes[0])
rfm_plot(rfm_df, "frequency", axes[1])
rfm_plot(rfm_df, "monetary", axes[2])

st.pyplot(fig)

st.caption("© 2023 Dicoding")
