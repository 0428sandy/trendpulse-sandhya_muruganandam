import requests
import json
import os
import time
from datetime import datetime

# Define the base API URL and your headers
BASE_URL = "https://hacker-news.firebaseio.com/v0"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": [
        "AI",
        "software",
        "tech",
        "code",
        "computer",
        "data",
        "cloud",
        "API",
        "GPU",
        "LLM",
    ],
    "worldnews": [
        "war",
        "government",
        "country",
        "president",
        "election",
        "climate",
        "attack",
        "globals",
    ],
    "sports": [
        "NFL",
        "NBA",
        "FIFA",
        "sport",
        "game",
        "team",
        "player",
        "league",
        "championship",
    ],
    "science": [
        "research",
        "study",
        "space",
        "physics",
        "biology",
        "discovery",
        "NASA",
        "genome",
    ],
    "entertainment": [
        "movie",
        "film",
        "music",
        "Netflix",
        "game",
        "book",
        "show",
        "award",
        "streaming",
    ],
}

# Fetch top story IDs
id_response = requests.get(f"{BASE_URL}/topstories.json", headers=HEADERS)
# Convert response to list and slice it to get the top 500
all_ids = id_response.json()[:500]


final_stories = []

for category, keywords in CATEGORIES.items():
    found_for_this_cat = 0
    print(f"Processing category: {category}")

    for story_id in all_ids:
        if found_for_this_cat >= 25:
            break  # Move to the next category once we hit 25
            
        # Fetch individual story info
        story_data = requests.get(f"{BASE_URL}/item/{story_id}.json", headers=HEADERS).json()
        
        # Check if story exists and has a title
        if story_data and "title" in story_data:
            title = story_data["title"].lower()
            
            # Check if any keyword matches the title
            if any(word.lower() in title for word in keywords):
                # Build the dictionary with the 7 required fields
                entry = {
                    "post_id": story_data.get("id"),
                    "title": story_data.get("title"),
                    "category": category,
                    "score": story_data.get("score"),
                    "num_comments": story_data.get("descendants", 0),
                    "author": story_data.get("by"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                final_stories.append(entry)
                found_for_this_cat += 1

    # Wait 2 seconds before moving to the next category
    time.sleep(2)

# Create folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save with timestamped filename
date_str = datetime.now().strftime("%Y%m%d")
file_path = f"data/trends_{date_str}.json"

with open(file_path, "w") as f:
    json.dump(final_stories, f, indent=4)

print(f"Collected {len(final_stories)} stories. Saved to {file_path}")