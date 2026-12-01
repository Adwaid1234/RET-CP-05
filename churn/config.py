
from dataclasses import dataclass
import os
from pathlib import Path


def _load_dotenv(dotenv_path: Path) -> None:
    if not dotenv_path.exists():
        return
    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


_load_dotenv(Path(__file__).resolve().parent.parent / ".env")


@dataclass(frozen=True)
class RetentionConfig:
    churn_days: int = int(os.getenv("CHURN_DAYS", "90"))
    active_days: int = int(os.getenv("ACTIVE_DAYS", "365"))
    score_threshold: float = float(os.getenv("SCORE_THRESHOLD", "0.60"))
    control_pct: float = float(os.getenv("CONTROL_PCT", "0.20"))
    guardrail_pct: float = float(os.getenv("GUARDRAIL_PCT", "0.08"))
    promotion_lift: float = float(os.getenv("PROMOTION_LIFT", "0.10"))
    random_seed: int = int(os.getenv("RANDOM_SEED", "42"))
    secret_api_key: str = os.getenv("RETENTION_API_KEY", "")


CHURN_DAYS: int = 90
ACTIVE_DAYS: int = 365
SCORE_THRESHOLD: float = 0.60
CONTROL_PCT: float = 0.20
GUARDRAIL_PCT: float = 0.08
PROMOTION_LIFT: float = 0.10
RANDOM_SEED: int = 42

CONFIG = RetentionConfig(
    churn_days=CHURN_DAYS,
    active_days=ACTIVE_DAYS,
    score_threshold=SCORE_THRESHOLD,
    control_pct=CONTROL_PCT,
    guardrail_pct=GUARDRAIL_PCT,
    promotion_lift=PROMOTION_LIFT,
    random_seed=RANDOM_SEED,
)

if __name__ == "__main__":
    print(CONFIG)