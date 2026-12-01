from dataclasses import dataclass


def clean_code(text: str) -> str:
    return text.strip().upper()


@dataclass
class Customer:
    customer_id: str
    value_band: str = "STANDARD"


@dataclass
class SnapshotFeature:
    customer_id: str
    days_since_last_order: int
    orders_last_365d: int


@dataclass
class Score:
    customer_id: str
    churn_score: float
    model_version: str = "v1"


@dataclass
class JourneyAssignment:
    customer_id: str
    journey_name: str
    cohort: str = "TREATMENT"


if __name__ == "__main__":
    c = Customer(customer_id=clean_code("  c001 "), value_band=clean_code(" gold "))
    f = SnapshotFeature(customer_id=c.customer_id, days_since_last_order=120, orders_last_365d=2)
    s = Score(customer_id=c.customer_id, churn_score=0.78)
    j = JourneyAssignment(customer_id=c.customer_id, journey_name="WINBACK_OFFER")
    print(c)
    print(f)
    print(s)
    print(j)