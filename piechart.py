
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load dataset
df = pd.read_csv("data.csv")

# Count Pokemon types
pokemon_types = df["Type1"].value_counts()

print(pokemon_types)

# Create figure
fig, ax = plt.subplots(figsize=(12, 8))

# Background colors
fig.set_facecolor("#F3F6FA")
ax.set_facecolor("#FFFFFF")

# Attractive color palette
colors = plt.cm.Set3(np.linspace(0, 1, len(pokemon_types)))

# Explode the largest slice slightly
explode = [0.06 if i == 0 else 0 for i in range(len(pokemon_types))]

# Create pie chart
wedges, texts, autotexts = ax.pie(
    pokemon_types.values,
    labels=pokemon_types.index,
    colors=colors,
    autopct="%1.1f%%",
    startangle=140,
    explode=explode,
    shadow=True,
    pctdistance=0.75,
    labeldistance=1.12,
    wedgeprops={
        "edgecolor": "white",
        "linewidth": 2
    },
    textprops={
        "fontsize": 10,
        "fontweight": "bold",
        "color": "#263238"
    }
)

# Style percentage labels
for text in autotexts:
    text.set_color("#263238")
    text.set_fontsize(9)
    text.set_fontweight("bold")

# Title and subtitle
ax.set_title(
    "POKÉMON TYPE DISTRIBUTION",
    fontsize=20,
    fontweight="bold",
    color="#263238",
    pad=25
)

fig.text(
    0.5, 0.91,
    "A visual breakdown of Pokémon by primary type",
    ha="center",
    fontsize=11,
    color="#607D8B"
)

# Keep pie circular
ax.axis("equal")

# Add total Pokemon count
total = pokemon_types.sum()

fig.text(
    0.5, 0.04,
    f"Total Pokémon: {total:,}  |  Data Visualization using Python",
    ha="center",
    fontsize=10,
    color="#546E7A"
)

# Layout
plt.tight_layout(rect=[0, 0.08, 1, 0.88])

# Save high-resolution image
plt.savefig(
    "pokemon_type_distribution.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()
