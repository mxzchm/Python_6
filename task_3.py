"""Задача 3. Продвинутый Matplotlib: две оси Y, аннотация, стили, сохранение, кириллица."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

from utils import OUT_DIR, load_dataset

df = load_dataset()
daily = df.groupby("date").agg(revenue=("revenue", "sum"), users=("users", "sum")).reset_index()

# ------------------------------------------------------------ 3.3 стиль (применяем ДО шрифта!)
plt.style.use("seaborn-v0_8-whitegrid")

# ------------------------------------------------------------ 3.4 русские буквы
# Matplotlib по умолчанию берёт шрифт 'DejaVu Sans' - он содержит кириллицу, но
# в некоторых окружениях/стилях подставляется шрифт без неё (на графике "квадратики").
# Решение: явно указать семейство шрифтов с кириллицей. Берём первый доступный.
installed = {f.name for f in font_manager.fontManager.ttflist}
for name in ["DejaVu Sans", "Arial", "Liberation Sans", "Segoe UI", "Noto Sans"]:
    if name in installed:
        plt.rcParams["font.family"] = name
        break
plt.rcParams["axes.unicode_minus"] = False          # нормальный минус при нестандартных шрифтах
print("Шрифт:", plt.rcParams["font.family"])

# ------------------------------------------------------------ 3.1 две оси Y
fig, ax1 = plt.subplots(figsize=(11, 5))
c_rev, c_usr = "#6a0dad", "#2a9d8f"
ax1.plot(daily["date"], daily["revenue"], color=c_rev, linewidth=1.3, label="Выручка")
ax1.set_xlabel("Дата")
ax1.set_ylabel("Выручка, ден. ед.", color=c_rev)
ax1.tick_params(axis="y", labelcolor=c_rev)

ax2 = ax1.twinx()                                   # вторая ось Y с общей осью X
ax2.plot(daily["date"], daily["users"], color=c_usr, linewidth=1.3, alpha=0.8, label="Пользователи")
ax2.set_ylabel("Пользователи, чел.", color=c_usr)
ax2.tick_params(axis="y", labelcolor=c_usr)
ax2.grid(False)                                     # одна сетка вместо двух

# ------------------------------------------------------------ 3.2 аннотация максимума выручки
imax = daily["revenue"].idxmax()
x_max, y_max = daily.loc[imax, "date"], daily.loc[imax, "revenue"]
ax1.annotate(
    f"Максимум выручки\n{x_max:%d.%m.%Y}: {y_max:,.0f}".replace(",", " "),
    xy=(x_max, y_max),
    xytext=(x_max - (daily["date"].max() - daily["date"].min()) * 0.30, y_max * 0.97),
    arrowprops=dict(arrowstyle="->", color="black", lw=1.2),
    fontsize=10,
    bbox=dict(boxstyle="round,pad=0.4", fc="#fff3cd", ec="#999"),
)
ax1.scatter([x_max], [y_max], color="red", zorder=5)

ax1.set_title("Выручка и пользователи по дням (2024)")
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc="lower right", ncol=2, frameon=True)
fig.autofmt_xdate()
fig.tight_layout()

# ------------------------------------------------------------ 3.3 сохранение PNG и SVG, dpi=150
fig.savefig(OUT_DIR / "task3_dual_axis.png", dpi=150)
fig.savefig(OUT_DIR / "task3_dual_axis.svg", dpi=150)   # SVG - вектор, dpi влияет только на растровые элементы
plt.close(fig)

print(f"Максимум выручки: {y_max:,.2f} ({x_max:%Y-%m-%d})")
for p in sorted(OUT_DIR.glob("task3_*")):
    print(f"  {p.name}: {p.stat().st_size / 1024:.0f} КБ")
