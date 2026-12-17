"""Задача 1. Подготовка данных: единый датасет для всех частей занятия."""
from utils import DATASET_PATH, make_dataset

df = make_dataset()
df.to_csv(DATASET_PATH, index=False)

print(f"Датасет сохранён: {DATASET_PATH.name}, {df.shape[0]} строк x {df.shape[1]} столбцов\n")
print(df.head(8).to_string(index=False), "\n")
print(df.dtypes.to_string(), "\n")
print(df.describe().round(3).to_string(), "\n")
print("channel:", sorted(df["channel"].unique()))
print("region :", sorted(df["region"].unique()))
print("Период :", df["date"].min().date(), "-", df["date"].max().date())
print("Пропусков:", int(df.isna().sum().sum()))
