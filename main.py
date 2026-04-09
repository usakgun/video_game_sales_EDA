import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, 'vgsales.csv')

df = pd.read_csv(file_path)
print(df.head())

df.info()

missing_percentages = (df.isnull().sum() / len(df)) * 100
print(missing_percentages)

df.dropna(inplace=True)

duplicate_count = df.duplicated().sum()
print(duplicate_count)

print(df.describe())

columns_to_plot = ['Year', 'NA_Sales', 'EU_Sales', 'JP_Sales', 'Global_Sales']
df[columns_to_plot].hist(bins=30, figsize=(10, 8), color='skyblue', edgecolor='black')
plt.show()

plt.figure(figsize=(10, 6))
sns.boxplot(data=df[['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales']])
plt.show()

numeric_df = df.select_dtypes(include=[np.number]).drop(columns=['Rank'])
corr_matrix = numeric_df.corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.show()

plt.figure(figsize=(6, 4))
plt.scatter(df['NA_Sales'], df['Global_Sales'], alpha=0.5, color='green')
plt.show()