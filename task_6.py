"""Задача 6. Plotly: интерактивные графики и экспорт в HTML."""
import plotly.express as px
import plotly.graph_objects as go

from utils import CHANNELS, OUT_DIR, REGIONS, load_dataset

df = load_dataset()
df["week"] = df["date"].dt.to_period("W").dt.start_time          # понедельник недели

# ------------------------------------------------------------ 6.1 line plot по каналам + hover
daily_ch = df.groupby(["date", "channel"], as_index=False).agg(
    revenue=("revenue", "sum"), users=("users", "sum"), conversion=("conversion", "mean"))
fig_line = px.line(
    daily_ch, x="date", y="revenue", color="channel",
    category_orders={"channel": CHANNELS},
    hover_data={"users": ":,", "conversion": ":.2%", "revenue": ":,.0f"},
    labels={"date": "Дата", "revenue": "Выручка, ден. ед.", "channel": "Канал",
            "users": "Пользователи", "conversion": "Конверсия"},
    title="Выручка по каналам (интерактивно)",
)
fig_line.update_traces(line_width=1.4)
fig_line.update_layout(hovermode="x unified", template="plotly_white")
fig_line.update_xaxes(rangeslider_visible=True)
fig_line.write_html(OUT_DIR / "task6_1_line_channels.html", include_plotlyjs="cdn")

# ------------------------------------------------------------ 6.2 scatter: размер = users, цвет = region
weekly = df.groupby(["week", "region", "channel"], as_index=False).agg(
    revenue=("revenue", "sum"), users=("users", "sum"), conversion=("conversion", "mean"))
fig_sc = px.scatter(
    weekly, x="conversion", y="revenue", size="users", color="region",
    category_orders={"region": REGIONS}, size_max=22, opacity=0.65,
    hover_name="channel",
    hover_data={"week": "|%d.%m.%Y", "users": ":,", "revenue": ":,.0f", "conversion": ":.2%"},
    labels={"conversion": "Средняя конверсия", "revenue": "Недельная выручка, ден. ед.",
            "region": "Регион", "users": "Пользователи", "week": "Неделя"},
    title="Конверсия и выручка (размер точки - пользователи, цвет - регион)",
)
fig_sc.update_layout(template="plotly_white")
fig_sc.write_html(OUT_DIR / "task6_2_scatter_region.html", include_plotlyjs="cdn")

# ------------------------------------------------------------ 6.3 анимированный scatter, кадры - недели
anim = (df.groupby(["week", "region", "channel"], as_index=False)
          .agg(revenue=("revenue", "sum"), users=("users", "sum"), conversion=("conversion", "mean")))
anim["week_label"] = anim["week"].dt.strftime("%Y-%m-%d")        # строковая подпись кадра
anim = anim.sort_values("week")
fig_anim = px.scatter(
    anim, x="users", y="revenue", size="users", color="region", symbol="channel",
    animation_frame="week_label", animation_group="channel",
    category_orders={"region": REGIONS, "channel": CHANNELS},
    range_x=[0, anim["users"].max() * 1.1], range_y=[0, anim["revenue"].max() * 1.1],
    size_max=25, hover_data={"conversion": ":.2%"},
    labels={"users": "Пользователи за неделю", "revenue": "Выручка за неделю, ден. ед.",
            "region": "Регион", "channel": "Канал", "week_label": "Неделя с"},
    title="Динамика по неделям (нажмите Play)",
)
fig_anim.update_layout(template="plotly_white")
fig_anim.write_html(OUT_DIR / "task6_3_animated_weeks.html", include_plotlyjs="cdn")

# ------------------------------------------------------------ 6.4 standalone HTML (plotly.js внутри файла)
# Graph Objects: добавим линию скользящего среднего к суммарной выручке
total = df.groupby("date", as_index=False)["revenue"].sum()
total["ma7"] = total["revenue"].rolling(7, min_periods=1).mean()
fig_go = go.Figure()
fig_go.add_trace(go.Scatter(x=total["date"], y=total["revenue"], mode="lines", name="Выручка",
                            line=dict(width=1, color="#b9a3d6")))
fig_go.add_trace(go.Scatter(x=total["date"], y=total["ma7"], mode="lines", name="Среднее за 7 дней",
                            line=dict(width=2.5, color="#6a0dad")))
fig_go.update_layout(title="Суммарная выручка (Graph Objects)", template="plotly_white",
                     xaxis_title="Дата", yaxis_title="Выручка, ден. ед.", hovermode="x unified")
fig_go.write_html(OUT_DIR / "task6_4_standalone.html", include_plotlyjs=True, full_html=True)

print("Кадров анимации (недель):", anim["week_label"].nunique())
for p in sorted(OUT_DIR.glob("task6_*.html")):
    print(f"  {p.name}: {p.stat().st_size / 1024:.0f} КБ")
print("task6_4_standalone.html содержит plotly.js внутри -> открывается без интернета")
