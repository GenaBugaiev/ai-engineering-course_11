import pandas as pd

df = pd.read_csv("app/data/transactions.csv")
df["date"] = pd.to_datetime(df["date"])


def get_total_spending_by_category(category: str):
    filtered = df[
        (df["category"] == category)
        & (df["amount"] < 0)
    ]

    total = abs(filtered["amount"].sum())

    return {
        "category": category,
        "total_spent": float(round(total, 2)),
        "transactions": len(filtered)
    }
def get_monthly_spending_by_category(category: str, year: int, month: int):
    filtered = df[
        (df["category"] == category)
        & (df["amount"] < 0)
        & (df["date"].dt.year == year)
        & (df["date"].dt.month == month)
    ]

    total = abs(filtered["amount"].sum())

    return {
        "category": category,
        "year": year,
        "month": month,
        "total_spent": float(round(total, 2)),
        "transactions": int(len(filtered)),
    }
def get_available_categories():
    return sorted(df["category"].dropna().unique().tolist())
def get_savings_insights():
    expenses = df[df["amount"] < 0].copy()
    expenses["abs_amount"] = expenses["amount"].abs()
    expenses["hour"] = expenses["date"].dt.hour

    last_3_months = expenses[
        (expenses["date"] >= "2025-09-01")
        & (expenses["date"] <= "2025-11-30")
    ]

    delivery = last_3_months[last_3_months["category"] == "delivery"]
    delivery_total = float(round(delivery["abs_amount"].sum(), 2))
    delivery_monthly_avg = float(round(delivery_total / 3, 2))
    late_delivery_count = int(len(delivery[delivery["hour"] >= 21]))
    delivery_count = int(len(delivery))
    late_delivery_pct = float(round((late_delivery_count / delivery_count) * 100, 1)) if delivery_count else 0.0

    subscriptions = last_3_months[last_3_months["category"] == "subscriptions"]
    subscriptions_monthly_avg = float(round(subscriptions["abs_amount"].sum() / 3, 2))

    sportlife = expenses[expenses["merchant"].str.lower() == "sportlife"]
    sportlife_last_date = None
    sportlife_amount = 0.0

    if len(sportlife) > 0:
        sportlife_last_date = str(sportlife["date"].max().date())
        sportlife_amount = float(round(sportlife["abs_amount"].iloc[-1], 2))

    coffee = last_3_months[last_3_months["category"] == "coffee"]
    coffee_monthly_avg = float(round(coffee["abs_amount"].sum() / 3, 2))

    return {
        "period": "2025-09-01 to 2025-11-30",
        "delivery_monthly_avg": delivery_monthly_avg,
        "delivery_count": delivery_count,
        "late_delivery_pct": late_delivery_pct,
        "subscriptions_monthly_avg": subscriptions_monthly_avg,
        "sportlife_last_date": sportlife_last_date,
        "sportlife_amount": sportlife_amount,
        "coffee_monthly_avg": coffee_monthly_avg,
        "estimated_savings": {
            "halve_delivery": float(round(delivery_monthly_avg / 2, 2)),
            "cancel_sportlife": sportlife_amount,
            "reduce_coffee_2_days_week": 40.0,
        },
    }
def get_suspicious_transactions():
    suspicious_merchants = ["Booking.com", "AliExpress"]

    suspicious = df[
        (df["account"] == "credit_card")
        & (df["merchant"].isin(suspicious_merchants))
        & (df["amount"] < 0)
    ].copy()

    suspicious["abs_amount"] = suspicious["amount"].abs()

    result = []

    for _, row in suspicious.iterrows():
        result.append({
            "date": str(row["date"]),
            "merchant": row["merchant"],
            "amount": float(round(row["abs_amount"], 2)),
            "currency": row["currency"],
            "account": row["account"],
            "category": row["category"],
        })

    return result
def get_total_monthly_spending(year: int, month: int):

    filtered = df[
        (df["amount"] < 0)
        & (df["date"].dt.year == year)
        & (df["date"].dt.month == month)
    ]

    total = abs(filtered["amount"].sum())

    return {
        "year": year,
        "month": month,
        "total_spent": float(round(total, 2)),
        "transactions": int(len(filtered)),
    }