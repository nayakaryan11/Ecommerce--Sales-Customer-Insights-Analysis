import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "data" / "ecommerce_transactions.csv", parse_dates=["order_date"])

# Basic validation
df = df.drop_duplicates(subset=["order_id"])
df = df[df["revenue"].notna() & (df["revenue"] >= 0)]

monthly = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum().reset_index()
monthly["order_date"] = monthly["order_date"].astype(str)
monthly.to_csv(OUT / "monthly_revenue.csv", index=False)

category = df.groupby("category").agg(
    revenue=("revenue","sum"), transactions=("order_id","nunique"),
    units=("quantity","sum"), avg_order_value=("revenue","mean")
).sort_values("revenue", ascending=False)
category.to_csv(OUT / "category_performance.csv")

city = df.groupby("city")["revenue"].sum().sort_values(ascending=False)
city.to_csv(OUT / "city_performance.csv", header=["revenue"])

# RFM customer segmentation
snapshot = df["order_date"].max() + pd.Timedelta(days=1)
rfm = df.groupby("customer_id").agg(
    recency=("order_date", lambda x: (snapshot-x.max()).days),
    frequency=("order_id","nunique"),
    monetary=("revenue","sum")
)
rfm["R_score"] = pd.qcut(rfm["recency"].rank(method="first"), 4, labels=[4,3,2,1]).astype(int)
rfm["F_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1,2,3,4]).astype(int)
rfm["M_score"] = pd.qcut(rfm["monetary"].rank(method="first"), 4, labels=[1,2,3,4]).astype(int)
rfm["RFM_score"] = rfm[["R_score","F_score","M_score"]].sum(axis=1)
rfm["segment"] = pd.cut(rfm["RFM_score"], bins=[2,5,8,10,12],
                        labels=["At risk / low value","Developing","Loyal","High value"])
rfm.to_csv(OUT / "customer_rfm_segments.csv")

# Simple visual
monthly.plot(x="order_date", y="revenue", kind="line", legend=False, figsize=(10,4),
             title="Monthly Revenue Trend")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig(OUT / "monthly_revenue.png", dpi=160)
plt.close()

print("Rows analysed:", len(df))
print("Total revenue:", round(df["revenue"].sum(), 2))
print("Unique customers:", df["customer_id"].nunique())
print("Outputs saved to:", OUT)
