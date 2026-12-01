from dataclasses import dataclass


def clean_text(value: str) -> str:
    return value.strip()


@dataclass
class SnapshotFeature:
    customer_id: str
    snapshot_date: str
    recency_days: int
    frequency_365d: int
    monetary_365d: float
    avg_basket_365d: float
    share_discount_orders_90d: float
    email_open_rate_90d: float
    app_sessions_30d: int
    loyalty_points_balance: int
    label_churn: int


@dataclass
class Score:
    customer_id: str
    score_date: str
    churn_probability: float
    reason_1: str
    reason_2: str
    reason_3: str
    model_version: str


if __name__ == "__main__":
    feat = SnapshotFeature(
        customer_id=clean_text(" CUST001 "),
        snapshot_date="2026-11-01",
        recency_days=45,
        frequency_365d=6,
        monetary_365d=12500.0,
        avg_basket_365d=2083.33,
        share_discount_orders_90d=0.25,
        email_open_rate_90d=0.40,
        app_sessions_30d=12,
        loyalty_points_balance=350,
        label_churn=0,
    )
    sc = Score(
        customer_id=feat.customer_id,
        score_date="2026-11-08",
        churn_probability=0.72,
        reason_1="High recency_days",
        reason_2="Low app_sessions_30d",
        reason_3="Discount heavy orders",
        model_version="v1.0",
    )
    print(feat)
    print(sc)