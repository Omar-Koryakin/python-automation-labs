"""steps.py: steps 1 to 4 of the monthly report, done for you.

These are the functions you wrote in the earlier lessons of the section: get the month, clean it, the five key figures,
the channel table, the best sellers and the two pictures. Your job in this lab is step 5, the workbook.
There is no shop server in this workspace, so get_month reads the saved export file (the fallback of step 1).
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA = Path("data")
OUT = Path("output")

COUNTRIES = {"usa": "USA", "us": "USA", "united states": "USA", "uk": "UK", "u.k.": "UK", "united kingdom": "UK",
             "canada": "Canada", "germany": "Germany", "ireland": "Ireland"}


def clean_orders(path):
    df = pd.read_csv(path, dtype=str)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df = df.rename(columns={"customer": "customer_id"})
    df = df[df["order_id"] != "TOTAL"]
    df = df.drop_duplicates()
    df["channel"] = df["channel"].str.strip().str.lower()
    df["country"] = df["country"].str.strip().str.lower().map(COUNTRIES)
    df["sku"] = df["sku"].str.upper()
    df["discount_code"] = df["discount_code"].fillna("none")
    for column in ("unit_price", "line_total"):
        df[column] = df[column].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)
    df["qty"] = pd.to_numeric(df["qty"]).fillna(df["line_total"] / df["unit_price"]).round().astype(int)
    text = df["order_date"].str.strip()
    df["order_date"] = pd.to_datetime(text, format="%d/%m/%Y", errors="coerce").fillna(pd.to_datetime(text, format="mixed"))
    df["order_id"] = df["order_id"].astype(int)
    return df.reset_index(drop=True)


def get_month(month):
    return clean_orders(DATA / ("orders_" + month + ".csv"))


def key_figures(df, before, customers, month):
    revenue = (df["qty"] * df["unit_price"]).sum()
    last = (before["qty"] * before["unit_price"]).sum()
    orders = (df["qty"] > 0).sum()
    new = (customers["signup_date"].dt.strftime("%Y-%m") == month).sum()
    names = ["Revenue", "Orders", "Average order", "New customers", "Against last month %"]
    values = [round(revenue, 2), orders, round(revenue / orders, 2), new, round((revenue / last - 1) * 100, 1)]
    return pd.DataFrame({"Figure": names, "Value": pd.Series(values, dtype=object)})


def channel_table(df, month, targets):
    sales = df.assign(revenue=df["qty"] * df["unit_price"], order=df["qty"] > 0)
    table = sales.groupby("channel").agg(revenue=("revenue", "sum"), orders=("order", "sum")).reset_index()
    goal = targets[targets["month"] == month][["channel", "target_revenue"]]
    table = table.merge(goal, on="channel", how="left")
    table["against_target_pct"] = (table["revenue"] / table["target_revenue"] * 100).round(1)
    return table.sort_values("revenue", ascending=False)


def top_products(df, products, n=10):
    sales = df.assign(revenue=df["qty"] * df["unit_price"])
    top = sales.groupby("sku").agg(units=("qty", "sum"), revenue=("revenue", "sum")).reset_index()
    top = top.merge(products[["sku", "name"]], on="sku", how="left").rename(columns={"name": "coffee"})
    return top[["sku", "coffee", "units", "revenue"]].sort_values("revenue", ascending=False).head(n)


def month_folder(month):
    folder = OUT / month
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def daily_chart(df, month):
    daily = (df["qty"] * df["unit_price"]).groupby(df["order_date"]).sum()
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.plot(daily.index, daily.values)
    ax.set_title("Revenue per day, " + month)
    ax.set_ylabel("dollars")
    fig.autofmt_xdate()
    fig.tight_layout()
    path = month_folder(month) / "daily-revenue.png"
    fig.savefig(path)
    plt.close(fig)
    return path


def top_chart(top, month):
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.barh(top["coffee"], top["revenue"])
    ax.invert_yaxis()
    ax.set_title("Best sellers, " + month)
    ax.set_xlabel("dollars")
    fig.tight_layout()
    path = month_folder(month) / "top-products.png"
    fig.savefig(path)
    plt.close(fig)
    return path
