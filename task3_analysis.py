import pandas as pd
import numpy as np

#Load data/trends_clean.csv into a Pandas DataFrame
df= pd.read_csv("data/trends_clean.csv")
print(f"\nLoaded data from CSV:",len(df))

#Print the first 5 rows
print("\nFirst 5 rows:")
print(df.head(5))

#Print the shape of the DataFrame
print("\nShape of the dataframe:", df.shape)

#Print the average score and average num_comments across all stories
print("\nAverage Score:",df['score'].mean().round(2))
print("Average Comments:",df['num_comments'].mean().round(2))

#mean, median, and standard deviation 
print("\nMean Score:", np.round(np.mean(df['score']), 3))
print("Median Score:", np.round(np.median(df['score']), 3))
print("Std Deviation:", np.round(np.std(df['score']), 3))
print("Max Score:", np.round(np.max(df['score']), 3))
print("Min Score:", np.round(np.min(df['score']), 3))

#category has the most stories
categories, counts = np.unique(df['category'], return_counts=True)
print(f"\nMost stories in: {categories[counts.argmax()]} ({counts.max()} stories)")

# Most commented story
max_comments_idx = np.argmax(df['num_comments'])
print(
    f"\nMost commented story: {df.iloc[max_comments_idx]['title']} "
    f"({df.iloc[max_comments_idx]['num_comments']} comments)")
    
#Add New Columns Engagement and is_popular
df['engagement']=df['num_comments']/(df['score']+1)
df['is_popular'] = df['score'] > df['score'].mean()

#Save the updated DataFrame (with the 2 new columns) to data/trends_analysed.csv
df.to_csv("data/trends_analysed.csv",index='False',encoding="utf-8")
print("\nSaved to data/trends_analysed.csv")