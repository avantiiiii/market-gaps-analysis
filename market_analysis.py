import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
df = pd.read_csv("zomato_noida_raw.csv")

# 2. Compute the Local Market Matrix
# Group by Locality and Cuisine to see where the density lies
market_matrix = df.groupby(['Locality', 'Cuisine']).agg(
    Total_Restaurants=('Restaurant_ID', 'count'),
    Average_Rating=('Rating', 'mean'),
    Median_Cost=('Cost_For_Two', 'median')
).reset_index()

# Round columns for clean display
market_matrix['Average_Rating'] = market_matrix['Average_Rating'].round(2)

# 3. Isolate "High Potential Market Gaps"
# Criteria: Cuisines with an average rating > 4.2 but fewer than 5 competing outlets in that area
market_gaps = market_matrix[
    (market_matrix['Average_Rating'] >= 4.2) & 
    (market_matrix['Total_Restaurants'] < 5)
]

print("\n" + "="*60)
print("🔥 TOP UNDERSERVED MARKET OPPORTUNITIES FOUND IN NOIDA 🔥")
print("="*60)
print(market_gaps.to_string(index=False))
print("="*60 + "\n")

# 4. Data Visualization: Map Restaurant Density vs. Ratings
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 7))

# Scatter plot showcasing restaurant categories
sns.scatterplot(
    data=market_matrix,
    x="Total_Restaurants",
    y="Average_Rating",
    hue="Locality",
    size="Median_Cost",
    sizes=(40, 400),
    alpha=0.7,
    palette="deep"
)

# Draw a line indicating high-performance threshold
plt.axhline(y=4.2, color='r', linestyle='--', alpha=0.6, label='High Demand Threshold (Rating >= 4.2)')
plt.axvline(x=5, color='b', linestyle='--', alpha=0.6, label='Low Competition Cap (Outlets < 5)')

plt.title("Noida Restaurant Landscape: Finding Market Gaps", fontsize=16, fontweight='bold')
plt.xlabel("Total Competing Restaurants in Segment", fontsize=12)
plt.ylabel("Average Customer Rating", fontsize=12)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()

# Save visualization
plt.savefig("market_gap_analysis.png", dpi=300)
print("Saved analytical chart to 'market_gap_analysis.png'")