import pandas as pd
import numpy as np
import os

# 1. LOAD AND EXPLORE
file_path = "data/trends_clean.csv"

if not os.path.exists(file_path):
    print("Error: trends_clean.csv not found. Run Task 2 first!")
    exit()

df = pd.read_json if "json" in file_path else pd.read_csv(file_path)
df = pd.read_csv(file_path)

print(f"Loaded data: {df.shape}")
print("\nFirst 5 rows:")
print(df.head())

# Basic Pandas averages
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()
print(f"\nAverage score: {avg_score:.2f}")
print(f"Average comments: {avg_comments:.2f}")

# 2. NUMPY ANALYSIS
print("\n--- NumPy Stats ---")
# Convert columns to numpy arrays for the requirements
scores = df["score"].to_numpy()

print(f"Mean score: {np.mean(scores):.2f}")
print(f"Median score: {np.median(scores):.2f}")
print(f"Std deviation: {np.std(scores):.2f}")
print(f"Max score: {np.max(scores)}")
print(f"Min score: {np.min(scores)}")

# Find category with most stories
most_common_cat = df["category"].value_counts().idxmax()
cat_count = df["category"].value_counts().max()
print(f"Most stories in: {most_common_cat} ({cat_count} stories)")

# Find most commented story
max_comments_idx = df["num_comments"].idxmax()
most_commented_title = df.loc[max_comments_idx, "title"]
most_commented_count = df.loc[max_comments_idx, "num_comments"]
print(
    f"Most commented story: '{most_commented_title}' — {most_commented_count} comments"
)

# 3. ADD NEW COLUMNS
# Formula: num_comments / (score + 1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# Formula: True if score > average score, else False
df["is_popular"] = df["score"] > avg_score

# 4. SAVE THE RESULT
output_file = "data/trends_analysed.csv"
df.to_csv(output_file, index=False)
print(f"\nSaved to {output_file}")
