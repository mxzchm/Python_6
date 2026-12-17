"""Задача 2. Основы Matplotlib: Figure -> Axes -> Artists."""
import matplotlib
matplotlib.use("Agg")                      # рисуем в файл, без окна
import matplotlib.pyplot as plt

from utils import OUT_DIR, load_dataset

df = load_dataset()
daily = df.groupby("date").agg(revenue=("revenue", "sum"), users=("users", "sum")).reset_index()

# ------------------------------------------------------------ 2.1 линейный график
fig, ax = plt.subplots(figsize=(9, 4))                 # Figure + один Axes
ax.plot(daily["date"], daily["revenue"], color="#6a0dad", linewidth=1.2)
ax.set_title("Выручка по дням")
ax.set_xlabel("Дата")
ax.set_ylabel("Выручка, ден. ед.")
fig.autofmt_xdate()
fig.tight_layout()
fig.savefig(OUT_DIR / "task2_1_revenue_line.png", dpi=120)
plt.close(fig)

# ------------------------------------------------------------ 2.2 гистограмма conversion
fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(df["conversion"], bins=40, color="#2a9d8f", edgecolor="white")
ax.set_title("Распределение конверсии")
ax.set_xlabel("Конверсия (доля)")
ax.set_ylabel("Число наблюдений")
fig.tight_layout()
fig.savefig(OUT_DIR / "task2_2_conversion_hist.png", dpi=120)
plt.close(fig)

# ------------------------------------------------------------ 2.3 scatter users vs revenue
fig, ax = plt.subplots(figsize=(6, 4))
ax.scatter(df["users"], df["revenue"], s=8, alpha=0.35, color="#e76f51")
ax.set_title("Пользователи и выручка")
ax.set_xlabel("Пользователи, чел.")
ax.set_ylabel("Выручка, ден. ед.")
fig.tight_layout()
fig.savefig(OUT_DIR / "task2_3_users_vs_revenue.png", dpi=120)
plt.close(fig)

# ------------------------------------------------------------ 2.4 все три на одной фигуре
fig, axes = plt.subplots(1, 3, figsize=(16, 4.2))      # Figure с сеткой 1x3 Axes
axes[0].plot(daily["date"], daily["revenue"], color="#6a0dad", linewidth=1)
axes[0].set(title="Выручка по дням", xlabel="Дата", ylabel="Выручка, ден. ед.")
axes[0].tick_params(axis="x", rotation=45)

axes[1].hist(df["conversion"], bins=40, color="#2a9d8f", edgecolor="white")
axes[1].set(title="Распределение конверсии", xlabel="Конверсия (доля)", ylabel="Число наблюдений")

axes[2].scatter(df["users"], df["revenue"], s=6, alpha=0.3, color="#e76f51")
axes[2].set(title="Пользователи vs выручка", xlabel="Пользователи, чел.", ylabel="Выручка, ден. ед.")

fig.suptitle("Основы Matplotlib: три графика на одной фигуре", fontsize=13)
fig.tight_layout()
fig.savefig(OUT_DIR / "task2_4_subplots.png", dpi=120)
plt.close(fig)

print("Объектная модель: Figure ->", type(fig).__name__, "| Axes ->", type(axes[0]).__name__)
print("Артисты первого Axes (линии):", len(axes[0].lines), "| подписей оси X:", axes[0].get_xlabel())
print("Сохранено в output/:")
for p in sorted(OUT_DIR.glob("task2_*.png")):
    print("  ", p.name)
