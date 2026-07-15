import matplotlib.pyplot as plt

# -----------------------------
# DATA
# -----------------------------
labels = ['Mobile', 'Laptop', 'Tablet', 'Others']
sizes = [15, 30, 45, 10]

colors = [
    '#00E5FF',   # Neon Blue
    '#00FF99',   # Neon Green
    '#FF4F81',   # Neon Pink
    '#FFD700'    # Gold
]

explode = (0.05, 0.05, 0.05, 0.05)

# -----------------------------
# STYLE
# -----------------------------
plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(9, 9))

# Percentage + Value
def func(pct):
    total = sum(sizes)
    value = int(round(pct * total / 100))
    return f"{pct:.1f}%\n({value})"

# -----------------------------
# DONUT CHART
# -----------------------------
wedges, texts, autotexts = ax.pie(
    sizes,
    labels=labels,
    colors=colors,
    explode=explode,
    startangle=90,
    autopct=func,
    pctdistance=0.78,
    shadow=True,
    wedgeprops=dict(
        width=0.35,
        edgecolor="white",
        linewidth=2
    )
)

# -----------------------------
# CENTER CIRCLE
# -----------------------------
centre = plt.Circle((0, 0), 0.45, color="#111111")
ax.add_artist(centre)

# -----------------------------
# CENTER TEXT
# -----------------------------
plt.text(
    0,
    0,
    "TOTAL\n100",
    ha="center",
    va="center",
    fontsize=24,
    color="white",
    weight="bold"
)

# -----------------------------
# TITLE
# -----------------------------
plt.title(
    "Sales Distribution Dashboard",
    fontsize=22,
    color="cyan",
    weight="bold",
    pad=20
)

# -----------------------------
# LEGEND
# -----------------------------
plt.legend(
    wedges,
    labels,
    title="Categories",
    loc="center left",
    bbox_to_anchor=(1, 0.5),
    fontsize=12
)

# -----------------------------
# TEXT STYLE
# -----------------------------
for text in texts:
    text.set_fontsize(12)
    text.set_color("white")
    text.set_weight("bold")

for autotext in autotexts:
    autotext.set_fontsize(11)
    autotext.set_color("white")
    autotext.set_weight("bold")

plt.tight_layout()
plt.show()