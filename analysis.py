import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# veriyi oku 
df = pd.read_csv("netflix_data.csv")

# eksik verileri doldur
df["rating"] = df["rating"].fillna(df["rating"].mean)

# türlere göre ortalama 
genre_avg = df.groupby("genre")["rating"].mean()
print("Türlere göre ortalama: \n", genre_avg)

# yıllara göre ortalama 
year_avg = df.groupby("year")["rating"].mean()
print("\nYıllara göre ortalama: \n", year_avg)

#grafikler 
sns.barplot(x="genre", y="rating", data = df)
plt.title("Türlere Göre Ortalama Puan")
plt.show()


 