import requests
from datetime import datetime
import time
import json
import os

URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
headers = {"User-Agent": "TrendPulse/1.0"}

# Fetching the story ids
response = requests.get(URL, headers=headers)
story_ids = response.json()
print("Total number of story ids:", len(story_ids))

# Defining categories
categories = {
    "technology": ["AI","software","tech","code","computer","data","cloud","API","GPU","LLM"],
    "worldnews": ["war","government","country","president","election","climate","attack","global"],
    "sports": ["NFL","NBA","FIFA","sport","game","team","player","league","championship"],
    "science": ["research","study","space","physics","biology","discovery","NASA","genome"],
    "entertainment": ["movie","film","music","Netflix","game","book","show","award","streaming"]
}
# Fetch top 500 stories once
stories = []
for story_id in story_ids[:500]:
    try:
        story_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
        story = requests.get(story_url, headers=headers).json()
        if story:
            stories.append(story)
    except Exception as e:
        print(f"Failed to fetch {story_id}: {e}")

#Classify Stories
all_stories = []
collected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Loop through each category
for cat, keywords in categories.items():
    print("\nCollecting stories for category:", cat.upper())
    count = 0
    #Loop through each story id
    for story in stories:
        if count >= 30:
            break
        title = story.get("title", "").lower()
        if any(keyword.lower() in title for keyword in keywords):
                record = {
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": cat,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by"),
                    "collected_at": collected_at
                }
                # Append only if record is created
                all_stories.append(record)
                count += 1
    # Wait time for each category
    time.sleep(2)

# Ensure data folder exists
if not os.path.exists("data"):
  os.mkdir("data")

# Save all stories to a file
filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
with open(filename, "w", encoding="utf-8") as f:
    json.dump(all_stories, f, indent=2)

print(f"\nCollected {len(all_stories)} stories. Saved to {filename}")