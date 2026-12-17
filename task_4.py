"""Задача 4. Seaborn: распределения и категории."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from utils import CHANNELS, OUT_DIR, REGIONS, load_dataset

df = load_dataset()
sns.set_theme(style="whitegrid", font="DejaVu Sans")      # DejaVu Sans умеет кириллицу
palette = sns.color_palette("colorblind")                  # палитра, безопасная при дальтонизме

# ------------------------------------------------------------ 4.1 histplot + KDE по каналам
fig, ax = plt.subplots(figsize=(9, 5))
sns.histplot(data=df, x="conversion", hue="channel", hue_order=CHANNELS, kde=True,
             stat="density", common_norm=False, bins=40, alpha=0.35, palette=palette, ax=ax)
ax.set(title="Распределение конверсии по каналам", xlabel="Конверсия (доля)", ylabel="Плотность")
fig.tight_layout()
fig.savefig(OUT_DIR / "task4_1_hist_kde_channel.png", dpi=130)
plt.close(fig)

# ------------------------------------------------------------ 4.2 boxplot revenue: region x channel
fig, ax = plt.subplots(figsize=(11, 5.5))
sns.boxplot(data=df, x="region", y="revenue", hue="channel", order=REGIONS,
            hue_order=CHANNELS, palette=palette, fliersize=2, linewidth=0.9, ax=ax)
ax.set(title="Выручка по регионам и каналам", xlabel="Регион", ylabel="Выручка, ден. ед.")
ax.legend(title="Канал", ncol=4, loc="upper right")
fig.tight_layout()
fig.savefig(OUT_DIR / "task4_2_boxplot_region_channel.png", dpi=130)
plt.close(fig)

# ------------------------------------------------------------ 4.3 violinplot conversion по region
fig, ax = plt.subplots(figsize=(8, 5))
sns.violinplot(data=df, x="region", y="conversion", order=REGIONS, hue="region",
               hue_order=REGIONS, palette=palette, inner="quartile", legend=False, ax=ax)
ax.set(title="Конверсия по регионам", xlabel="Регион", ylabel="Конверсия (доля)")
fig.tight_layout()
fig.savefig(OUT_DIR / "task4_3_violin_region.png", dpi=130)
plt.close(fig)

print("Медиана конверсии по каналам:")
print(df.groupby("channel")["conversion"].median().round(4).to_string())
print("\nМедиана выручки (регион x канал):")
print(df.pivot_table(index="region", columns="channel", values="revenue", aggfunc="median").round(0).to_string())
print("\nМедиана конверсии по регионам:")
print(df.groupby("region")["conversion"].median().round(4).to_string())
print("\nСохранено:", *[p.name for p in sorted(OUT_DIR.glob("task4_*"))], sep="\n  ")
