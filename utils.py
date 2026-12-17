"""Общие функции: единый датасет для всех частей занятия."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "output"
DATA_DIR.mkdir(exist_ok=True)
OUT_DIR.mkdir(exist_ok=True)

CHANNELS = ["organic", "ads", "email", "social"]
REGIONS = ["North", "South", "East", "West"]
DATASET_PATH = DATA_DIR / "dataset.csv"


def make_dataset(seed: int = 42) -> pd.DataFrame:
    """Одна строка = день x канал x регион (2024 год, 366 дней x 16 = 5856 строк)."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
    base_users = {"organic": 1200, "ads": 900, "email": 500, "social": 700}
    base_conv = {"organic": 0.035, "ads": 0.028, "email": 0.060, "social": 0.020}
    region_k = {"North": 1.0, "South": 0.8, "East": 1.2, "West": 0.9}
    rows = []
    t = np.arange(len(dates))
    season = 1 + 0.15 * np.sin(2 * np.pi * t / 365 - 1.0)          # годовая сезонность
    weekly = 1 + 0.10 * np.where(dates.dayofweek >= 5, -1, 1)       # выходные слабее
    trend = 1 + 0.4 * t / len(dates)                                # рост за год
    for ch in CHANNELS:
        for rg in REGIONS:
            users = rng.poisson(base_users[ch] * region_k[rg] * season * weekly * trend)
            conv = np.clip(rng.normal(base_conv[ch], 0.006, len(dates)), 0.003, None)
            avg_check = rng.normal(55, 6, len(dates))
            revenue = users * conv * avg_check
            rows.append(
                pd.DataFrame(
                    {"date": dates, "revenue": revenue.round(2), "users": users,
                     "conversion": conv.round(4), "channel": ch, "region": rg}
                )
            )
    # редкие всплески выручки (акции) - чтобы на графиках были заметные максимумы
    df = pd.concat(rows, ignore_index=True)
    spikes = rng.choice(len(df), 40, replace=False)
    df.loc[spikes, "revenue"] = (df.loc[spikes, "revenue"] * rng.uniform(1.8, 2.6, 40)).round(2)
    return df.sort_values(["date", "channel", "region"]).reset_index(drop=True)


def load_dataset() -> pd.DataFrame:
    """Читает data/dataset.csv (создаёт, если его ещё нет)."""
    if not DATASET_PATH.exists():
        make_dataset().to_csv(DATASET_PATH, index=False)
    return pd.read_csv(DATASET_PATH, parse_dates=["date"])
