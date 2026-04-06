import pandas as pd
import os
from datetime import datetime

# 1. LOAD THE JSON FILE
# Note: Ensure this matches the filename your Task 1 script created!
date_str = datetime.now().strftime("%Y%m%d")
json_file = f"data/trends_{date_str}.json"

if not os.path.exists(json_file):
    print(f"Error: {json_file} not found. Run Task 1 first!")
    exit()

# Load into a DataFrame
df = pd.read_json(json_file)
print(f"Loaded {len(df)} stories from {json_file}")

# 2. CLEAN THE DATA
# Remove duplicates based on post_id
df = df.drop_duplicates(subset=["post_id"])
print(f"After removing duplicates: {len(df)}")

# Drop rows where essential data is missing
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# Ensure score and num_comments are integers (removes decimals if any)
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Filter: Remove low quality stories (score < 5)
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# Clean up the text in titles (strip whitespace)
df["title"] = df["title"].str.strip()

# 3. SAVE AS CSV
output_file = "data/trends_clean.csv"
df.to_csv(output_file, index=False)

print("-" * 30)
print(f"Saved {len(df)} rows to {output_file}")

# Print summary: stories per category
print("\nStories per category:")
print(df["category"].value_counts())
