import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

#Load data/trends_analysed.csv into a DataFrame
df1=pd.read_csv("data/trends_analysed.csv")
print(f"Loaded data {len(df1)}stories from data/trends_analysed.csv")

#Create a folder called outputs/ if it doesn't exist
if not os.path.exists("outputs"):
    os.mkdir("outputs")

# Sort by score and take top 10
top10 = df1.sort_values(by='score', ascending=False).head(10)

# Shorten titles longer than 50 characters
titles = [t if len(t) <= 50 else t[:47] + '...' for t in top10['title']]

# Plot horizontal bar chart for top 10 Stories by Score 
plt.figure(figsize=(10,6))
plt.barh(titles, top10['score'], color='skyblue')
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.tight_layout()

# Save chart
plt.savefig("outputs/chart1_top_stories.png")
plt.show()

#Plot bar chart for Stories per Category

Categories=df1.groupby("category")["post_id"].count()
# Generate a color palette (one color per category)
colors = plt.cm.tab10(np.arange(len(Categories))) 

plt.figure(figsize=(10,6))
plt.bar(Categories.index, Categories.values, color=colors)
plt.xlabel("Category")
plt.ylabel("Count")
plt.title("Stories per Category")
plt.tight_layout()

# Save chart
plt.savefig("outputs/chart2_categories.png")
plt.show()

#Scatterplot for Score VS Num-comments

plt.figure(figsize=(8,6))

# Plot non-popular stories
plt.scatter(
    df1.loc[df1['is_popular'] == False, 'score'],
    df1.loc[df1['is_popular'] == False, 'num_comments'],
    color='skyblue', alpha=0.6, label='Non-Popular'
)

# Plot popular stories
plt.scatter(
    df1.loc[df1['is_popular'] == True, 'score'],
    df1.loc[df1['is_popular'] == True, 'num_comments'],
    color='orange', alpha=0.6, label='Popular'
)

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Scatter Plot of Score vs. Comments")
plt.legend()
plt.tight_layout()

# Save chart
plt.savefig("outputs/chart3_scatter.png")
plt.show()

#Bonus

# --- Chart 1: Top 10 Stories by Score ---
top10 = df1.sort_values(by='score', ascending=False).head(10)
titles = [t if len(t) <= 50 else t[:47] + '...' for t in top10['title']]

# --- Chart 2: Stories per Category ---
Categories = df1.groupby("category")["post_id"].count()
colors = plt.cm.tab10(np.arange(len(Categories)))

# --- Chart 3: Scatter Plot (Popular vs Non-Popular) ---
popular = df1[df1['is_popular'] == True]
non_popular = df1[df1['is_popular'] == False]

# Create subplots layout
fig, axes = plt.subplots(1, 3, figsize=(18,6))

# Chart 1
axes[0].barh(titles, top10['score'], color='skyblue')
axes[0].set_xlabel("Score")
axes[0].set_ylabel("Story Title")
axes[0].set_title("Top 10 Stories by Score")
axes[0].invert_yaxis()

# Chart 2
axes[1].bar(Categories.index, Categories.values, color=colors)
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")
axes[1].set_title("Stories per Category")
axes[1].tick_params(axis='x', rotation=45)

# Chart 3
axes[2].scatter(non_popular['score'], non_popular['num_comments'], 
                color='skyblue', alpha=0.6, label='Non-Popular')
axes[2].scatter(popular['score'], popular['num_comments'], 
                color='orange', alpha=0.6, label='Popular')
axes[2].set_xlabel("Score")
axes[2].set_ylabel("Number of Comments")
axes[2].set_title("Score vs. Comments")
axes[2].legend()

# Add overall title
fig.suptitle("TrendPulse Dashboard", fontsize=16)

plt.tight_layout(rect=[0, 0, 1, 0.95])  # leave space for suptitle
plt.savefig("outputs/dashboard.png")
plt.show()
