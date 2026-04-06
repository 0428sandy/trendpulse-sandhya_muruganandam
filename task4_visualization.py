import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 1. SETUP & LOADING
# Load the data generated in Task 3
file_path = "data/trends_analysed.csv"
if not os.path.exists(file_path):
    print(f"Error: {file_path} not found. Please run Task 3 first.")
    exit()

df = pd.read_csv(file_path)

# Create outputs directory for the PNG files
if not os.path.exists('outputs'):
    os.makedirs('outputs')

# 2. DATA PREPARATION FOR CHARTS
# Top 10 stories by score
top_10 = df.nlargest(10, 'score').copy()
# Shorten titles to 40 chars so they fit on the Y-axis of the bar chart
top_10['short_title'] = top_10['title'].apply(lambda x: x[:40] + '...' if len(x) > 40 else x)

# Category counts
cat_counts = df['category'].value_counts()

# Average Score per Category (Extra Insight)
avg_score_cat = df.groupby('category')['score'].mean().sort_values()

# ---------------------------------------------------------
# 3. GENERATING INDIVIDUAL CHARTS
# ---------------------------------------------------------

# Chart 1: Top 10 Stories (Horizontal Bar)
plt.figure(figsize=(10, 6))
plt.barh(top_10['short_title'], top_10['score'], color='skyblue', edgecolor='navy')
plt.xlabel('Score')
plt.title('Top 10 Trending Stories by Score')
plt.gca().invert_yaxis()  # Highest score at the top
plt.tight_layout()
plt.savefig('outputs/chart1_top_stories.png')
plt.close()

# Chart 2: Stories per Category (Bar Chart)
plt.figure(figsize=(8, 6))
colors = plt.cm.viridis(np.linspace(0, 1, len(cat_counts)))
cat_counts.plot(kind='bar', color=colors)
plt.title('Distribution of Stories across Categories')
plt.xlabel('Category')
plt.ylabel('Number of Stories')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/chart2_categories.png')
plt.close()

# Chart 3: Score vs Comments (Scatter Plot)
plt.figure(figsize=(8, 6))
# Separate popular vs non-popular for different colors
popular = df[df['is_popular'] == True]
not_popular = df[df['is_popular'] == False]

plt.scatter(not_popular['score'], not_popular['num_comments'], color='lightgrey', label='Standard', alpha=0.5)
plt.scatter(popular['score'], popular['num_comments'], color='crimson', label='Popular', edgecolors='black')
plt.title('Relationship: Score vs Comments')
plt.xlabel('Score')
plt.ylabel('Number of Comments')
plt.legend()
plt.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
plt.savefig('outputs/chart3_scatter.png')
plt.close()

# Chart 4 (Extra): Avg Score per Category
plt.figure(figsize=(8, 6))
avg_score_cat.plot(kind='barh', color='teal')
plt.title('Average Score per Category')
plt.xlabel('Mean Score')
plt.tight_layout()
plt.savefig('outputs/chart4_avg_scores.png')
plt.close()

# ---------------------------------------------------------
# 4. THE DASHBOARD (Bonus +3 Marks)
# ---------------------------------------------------------
# Creating a 2 row, 3 column dashboard
fig, axs = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('TrendPulse Data Pipeline Dashboard', fontsize=24, fontweight='bold', y=0.98)

# Top Left: Top Stories
axs[0, 0].barh(top_10['short_title'], top_10['score'], color='skyblue')
axs[0, 0].set_title('Top 10 Stories', fontsize=14)
axs[0, 0].invert_yaxis()

# Top Middle: Categories
axs[0, 1].bar(cat_counts.index, cat_counts.values, color=colors)
axs[0, 1].set_title('Story Counts by Category', fontsize=14)
plt.setp(axs[0, 1].get_xticklabels(), rotation=45)

# Top Right: Avg Scores
axs[0, 2].barh(avg_score_cat.index, avg_score_cat.values, color='teal')
axs[0, 2].set_title('Avg Score per Category', fontsize=14)

# Bottom Left: Scatter Plot
axs[1, 0].scatter(not_popular['score'], not_popular['num_comments'], color='lightgrey', alpha=0.4)
axs[1, 0].scatter(popular['score'], popular['num_comments'], color='crimson', s=20)
axs[1, 0].set_title('Score vs Comments', fontsize=14)
axs[1, 0].set_xlabel('Score')
axs[1, 0].set_ylabel('Comments')

# Bottom Middle: Engagement Distribution (New Insight)
axs[1, 1].hist(df['engagement'], bins=15, color='orange', edgecolor='black')
axs[1, 1].set_title('Engagement Ratio Distribution', fontsize=14)
axs[1, 1].set_xlabel('Comments per Upvote')

# Bottom Right: Summary Statistics Text
axs[1, 2].axis('off')
summary_text = (
    f"--- Pipeline Summary ---\n\n"
    f"Total Stories Processed: {len(df)}\n"
    f"Most Active Category: {cat_counts.index[0]}\n"
    f"Highest Score Found: {df['score'].max()}\n"
    f"Avg Engagement: {df['engagement'].mean():.3f}\n\n"
    f"Status: Data Pipeline Complete"
)
axs[1, 2].text(0.1, 0.4, summary_text, fontsize=14, verticalalignment='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('outputs/dashboard.png')

print("Task 4 Complete!")
print("Individual charts saved to 'outputs/'")
print("Full Dashboard saved to 'outputs/dashboard.png'")