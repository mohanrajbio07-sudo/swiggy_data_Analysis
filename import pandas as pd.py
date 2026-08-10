import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("swiggy.xlsx")
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())
print(df.shape) 
print(df.columns)
print("=" * 40)

print(df.isnull().sum())
print(df.isnull().sum()/len(df)*100)

print(df.duplicated().sum())
print(df.drop_duplicates())
print(df.reset_index(drop=True))
print(df.shape)

print(df.nunique())
print(df["City"].unique())
print(df["Food type"].unique())

print(df["Price"].describe())
print(df["Avg ratings"].describe())
print(df["Delivery time"].describe())
print(df.dtypes)
print(df[df["Price"] == 0].shape)
print((df["Price"] == 0).sum())
print("=" * 40)

city_counts = df["City"].value_counts()
print(city_counts)

city_counts.head(10).plot(kind="bar", figsize=(10, 5))
plt.title("Top Cities by Number of Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.show()

area_count = df["Area"].value_counts()
print(area_count)

area_count.head(10).plot(kind="bar", figsize=(10,5))
plt.title("Top 10 Areas by Restaurant Count")
plt.xlabel("Area")
plt.ylabel("Restaurants")
plt.show()

avg_price_city = df.groupby("City")["Price"].mean().sort_values(ascending=False)
print(avg_price_city)

avg_price_city.head(10).plot(kind="bar", figsize=(10,5))

plt.title("Average Restaurant Price by City")
plt.ylabel("Average Price")
plt.show()

avg_rating_city = df.groupby("City")["Avg ratings"].mean().sort_values(ascending=False)
print(avg_rating_city)

top_rated = df.sort_values(
    by="Avg ratings",
    ascending=False
)

print(top_rated[
    ["Restaurant", "City", "Avg ratings", "Total ratings"]
].head(20))

top_restaurants = df[(df["Avg ratings"] >= 4.5) & (df["Total ratings"] >= 1000)]
top_restaurants.sort_values(by="Total ratings",ascending=False)

df["Delivery time"].mean()
df["Delivery time"].median()
df["Delivery time"].median()
df["Delivery time"].median()

delivery_city = df.groupby("City")["Delivery time"].mean().sort_values()

print(delivery_city)

delivery_city.head(10).plot(kind="bar",figsize=(10,5))

plt.title("Average Delivery Time by City")
plt.ylabel("Delivery Time (Minutes)")
plt.show()

delivery_city.head(10).plot(kind="bar",figsize=(10,5))
plt.title("Average Delivery Time by City")
plt.ylabel("Delivery Time (Minutes)")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df,x="Price",y="Avg ratings")
plt.title("Price vs Restaurant Rating")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(df["Avg ratings"],bins=20,kde=True)
plt.title("Restaurant Rating Distribution")
plt.xlabel("Average Rating")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(df["Delivery time"],bins=20,kde=True)
plt.title("Delivery Time Distribution")
plt.xlabel("Delivery Time")
plt.show()

food_count = df["Food type"].value_counts() 
print(food_count.head(20))

food_count.head(10).plot(kind="bar",figsize=(10,5))

plt.title("Top 10 Food Categories")
plt.xlabel("Food Type")
plt.ylabel("Restaurant Count")
plt.show()

corr = df[["Price", "Avg ratings", "Total ratings", "Delivery time"]].corr()

plt.figure(figsize=(9,6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="YlOrRd")
plt.title("Swiggy Correlation Heatmap")
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x="Delivery time", y="Avg ratings")
plt.title("Delivery Time vs Average Rating")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(df["Price"], bins=30, kde=True)
plt.title("Restaurant Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Restaurants")
plt.show()
