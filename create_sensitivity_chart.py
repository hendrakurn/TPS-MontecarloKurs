"""
Script untuk membuat chart sensitivitas barang (horizontal bar chart)
dengan kategori TINGGI/SEDANG/RENDAH untuk IG Post Slide 4
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Data sensitivitas dari basket_params (sesuai simulationMakro.ipynb)
SENSITIVITY_DATA = {
    # TINGGI (0.70-0.85)
    "Cabai merah": 0.85,
    "Charger / kabel data": 0.85,
    "Lampu LED 9W": 0.80,
    "Susu formula": 0.75,
    "Obat umum": 0.70,

    # SEDANG (0.30-0.64)
    "Sparepart motor": 0.65,
    "Deterjen bermerek": 0.35,

    # RENDAH (0.02-0.10)
    "Minyak goreng": 0.064,
    "Ayam": 0.112,
    "Gula": 0.059,
    "Telur": 0.020,
    "Beras": 0.070,
}

# Kategorisasi
def categorize_sensitivity(value):
    if 0.70 <= value <= 0.85:
        return "TINGGI", "#E63946"  # Red
    elif 0.30 <= value < 0.70:
        return "SEDANG", "#F4A261"  # Orange/Yellow
    else:  # 0.02-0.10
        return "RENDAH", "#2A9D8F"  # Green

# Organize by category
categories = {"TINGGI": [], "SEDANG": [], "RENDAH": []}
for item, sensitivity in sorted(SENSITIVITY_DATA.items(), key=lambda x: x[1], reverse=True):
    cat, color = categorize_sensitivity(sensitivity)
    categories[cat].append((item, sensitivity, color))

# Create figure
fig, ax = plt.subplots(figsize=(10, 8))

# Plot each category
y_pos = 0
all_items = []
all_values = []
all_colors = []

for category in ["TINGGI", "SEDANG", "RENDAH"]:
    if categories[category]:
        # Add section header/spacing
        if y_pos > 0:
            y_pos += 0.5

        for item, sensitivity, color in categories[category]:
            all_items.append(item)
            all_values.append(sensitivity)
            all_colors.append(color)
            y_pos += 1

# Reverse for bottom-to-top display
all_items.reverse()
all_values.reverse()
all_colors.reverse()

# Create horizontal bar chart
y_positions = np.arange(len(all_items))
bars = ax.barh(y_positions, all_values, color=all_colors, edgecolor="white", linewidth=1.5)

# Customize
ax.set_yticks(y_positions)
ax.set_yticklabels(all_items, fontsize=10)
ax.set_xlabel("Sensitivitas terhadap Rupiah", fontsize=11, fontweight="bold")
ax.set_title("Sensitivitas Barang terhadap Pelemahan Rupiah\n(Makin tinggi = dampak lebih besar)",
             fontsize=12, fontweight="bold", pad=20)

# Add value labels on bars
for i, (bar, value) in enumerate(zip(bars, all_values)):
    ax.text(value + 0.02, bar.get_y() + bar.get_height()/2,
            f"{value:.2f}", va="center", fontsize=9, fontweight="bold")

# Add category legend with colored dots
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor="#E63946", edgecolor="white", label="🔴 TINGGI (0.70-0.85)"),
    Patch(facecolor="#F4A261", edgecolor="white", label="🟡 SEDANG (0.30-0.64)"),
    Patch(facecolor="#2A9D8F", edgecolor="white", label="🟢 RENDAH (0.02-0.10)"),
]
ax.legend(handles=legend_elements, loc="lower right", fontsize=10, framealpha=0.95)

# Grid
ax.grid(axis="x", alpha=0.3, linestyle="--")
ax.set_xlim(0, 1.0)

# Remove top and right spines
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("/home/hendra/Documents/TPS/finalProjek/source/sensitivity_chart.png", dpi=300, bbox_inches="tight")
print("✓ Chart saved to source/sensitivity_chart.png")
plt.close()

# Also create a version for PowerPoint (without legend, cleaner)
fig2, ax2 = plt.subplots(figsize=(9, 7))
y_positions = np.arange(len(all_items))
bars = ax2.barh(y_positions, all_values, color=all_colors, edgecolor="white", linewidth=1.5)

ax2.set_yticks(y_positions)
ax2.set_yticklabels(all_items, fontsize=10)
ax2.set_xlabel("Sensitivitas", fontsize=11, fontweight="bold")
ax2.set_title("Sensitivitas Barang terhadap Pelemahan Rupiah",
             fontsize=12, fontweight="bold", pad=15)

for i, (bar, value) in enumerate(zip(bars, all_values)):
    ax2.text(value + 0.02, bar.get_y() + bar.get_height()/2,
            f"{value:.2f}", va="center", fontsize=9, fontweight="bold")

ax2.grid(axis="x", alpha=0.3, linestyle="--")
ax2.set_xlim(0, 1.0)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("/home/hendra/Documents/TPS/finalProjek/source/sensitivity_chart_pptx.png", dpi=300, bbox_inches="tight")
print("✓ Chart (PPT version) saved to source/sensitivity_chart_pptx.png")
plt.close()

print("\n" + "="*60)
print("SENSITIVITY CHART DATA")
print("="*60)
for category, items in categories.items():
    print(f"\n{category}:")
    for item, sens, _ in items:
        print(f"  • {item:.<40} {sens:.2f}")
