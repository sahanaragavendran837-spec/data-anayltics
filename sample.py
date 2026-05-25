import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("C:\\Users\\STUDENT\\Desktop\\java\\netflix data.csv",encoding='latin1')
print(df.head())
print(df.info())
print("Rows and Columns:", df.shape)
print("\nMissing Values:\n")
print(df.isnull().sum())
duplicates = df.duplicated().sum()
print("\nNumber of Duplicate Rows:", duplicates)

df = df.drop_duplicates()

print("\nDataset Shape After Removing Duplicates:", df.shape)


df['Viewership'] = df['Viewership'].str.replace('M Streams', '')
df['Viewership'] = pd.to_numeric(df['Viewership'], errors='coerce')

# -----------------------------------------
# Chart 1 - Top 10 Most Viewed Netflix Titles
# -----------------------------------------
plt.figure(figsize=(12,6))

sorted_df = df.sort_values(by='Viewership', ascending=False).head(10)

sns.barplot(x='Viewership', y='Title', data=sorted_df, palette='Blues_r')

plt.title('Most viewed titles', fontsize=16)
plt.xlabel('Viewership (Millions)')
plt.ylabel('Netflix Titles')
plt.show()

# -----------------------------------------
# IMDb Rating Distribution
# -----------------------------------------
plt.figure(figsize=(10,5))

sns.histplot(df['IMDb'], bins=10, kde=True, color='orange')

plt.title('Distribution of IMDb Ratings', fontsize=16)
plt.xlabel('IMDb Ratings')
plt.ylabel('Frequency')
plt.show()

# -----------------------------------------
#Top Genres in Netflix Dataset
# -----------------------------------------

plt.figure(figsize=(12,6))

top_imdb = df.sort_values(by='IMDb', ascending=False).head(10)

plt.bar(
    top_imdb['Title'],
    top_imdb['IMDb'],
    color='purple'
)

plt.title('Top 10 Highest IMDb Rated Netflix Titles', fontsize=16)
plt.xlabel('Netflix Titles')
plt.ylabel('IMDb Rating')
plt.xticks(rotation=45)
plt.show()

# -----------------------------------------
# Country Wise Content Distribution
# -----------------------------------------
plt.figure(figsize=(8,8))
country_counts = df['Country'].value_counts().head(5)
plt.pie(
    country_counts.values,
    labels=country_counts.index,
    autopct='%1.1f%%',
    startangle=90,
    colors=['red', 'blue', 'green', 'orange', 'purple']
)

plt.title('Top 5 Countries Producing Netflix Content')
plt.show()
# -----------------------------------------
#  IMDb Ratings vs Viewership
# -----------------------------------------
plt.figure(figsize=(10,6))

sns.scatterplot(x='IMDb', y='Viewership', data=df,
                hue='Year', palette='coolwarm', s=100)

plt.title('IMDb Ratings vs Viewership', fontsize=16)
plt.xlabel('IMDb Rating')
plt.ylabel('Viewership (Millions)')
plt.show()
# Line Chart - Titles Released by Year
plt.figure(figsize=(10,5))
year_counts = df['Year'].value_counts().sort_index()
plt.plot(
    year_counts.index,
    year_counts.values,
    marker='o',
    color='blue',
    linewidth=3
)
plt.title('Netflix Titles Released by Year', fontsize=16)
plt.xlabel('Year')
plt.ylabel('Number of Titles Released')
plt.grid(True)
plt.show()
