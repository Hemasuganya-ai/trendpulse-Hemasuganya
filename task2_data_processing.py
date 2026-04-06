import pandas as pd
import json

#Load the JSON file from the data/ folder into a Pandas DataFrame
df=pd.read_json("data/trends_20260404.json")

#Printing the number of records loaded into dataframe
print(f"Loaded {len(df)} stories from data/trends_20260404.json")

#Find the duplicates
duplicates=df.duplicated(subset=["post_id"]).sum()

#Remove duplicates:
df_clean=df.copy()
df_clean=df_clean.drop_duplicates(subset=["post_id"],keep="last")
print(f"After removing duplicates:{len(df_clean)}")

#Remove Missing values
df_clean=df_clean.dropna()
print(f"After removing nulls:{len(df_clean)}")

#datatypes
df_clean["score"] = df_clean["score"].astype(int)
df_clean["num_comments"] = df_clean["num_comments"].astype(int)

#Remove low-quality stories (score < 5)
df_clean = df_clean[df_clean['score'] >= 5]
print(f"After removing low_scores:{len(df_clean)}")

#Whitespace — strip extra spaces from the title column
df_clean['title']=df_clean['title'].str.strip()

# Save DataFrame as CSV
df_clean.to_csv("data/trends_clean.csv", index=False, encoding="utf-8")

print(f"\nCollected {len(df_clean)} stories. Saved to data/trends_clean.csv")

# Count stories per category
print("Stories per category:")
print(df_clean.groupby("category")["post_id"].count())