import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("countries_data.csv")
# Histogram of Population
plt.figure(figsize=(8,5))
plt.hist(df["Population"], bins=20, edgecolor="black")
plt.title("Population Distribution")
plt.xlabel("Population")
plt.ylabel("Number of Countries")
plt.show()
top10 = df.sort_values(by="Population", ascending=False).head(10)
plt.figure(figsize=(10,5))
plt.bar(top10["Country"], top10["Population"])
plt.title("Top 10 Most Populated Countries")
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=45)
plt.show()
plt.figure(figsize=(6,5))
plt.boxplot(df["Population"])
plt.title("Box Plot of Population")
plt.ylabel("Population")
plt.show()
top5 = df.sort_values(by="Population", ascending=False).head(5)
plt.figure(figsize=(7,7))
plt.pie(top5["Population"],
        labels=top5["Country"],
        autopct="%1.1f%%",
        startangle=90)
plt.title("Top 5 Most Populated Countries")
plt.show()
plt.figure(figsize=(8,5))
plt.scatter(df.index, df["Population"])
plt.title("Population Scatter Plot")
plt.xlabel("Country Index")
plt.ylabel("Population")
plt.show()