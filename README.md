# Exploratory Data Analysis: Video Game Sales

This project conducts a comprehensive Exploratory Data Analysis (EDA) on the Kaggle Video Game Sales dataset, which contains historical sales data for games that sold more than 10,000 copies globally.

## Project Overview

The goal is to analyze the structural characteristics of the dataset, clean anomalies, and visualize the data to understand the underlying dynamics of the video game market. By calculating summary statistics and generating various plots, the project aims to uncover insights regarding data distributions, outliers, and the relationships between regional and global sales.

## Methodology

The project explores the dataset through two distinct analytical strategies:
* **Statistical Analysis:** Examining feature types (categorical vs. numeric), identifying missing values, dropping incomplete rows for data integrity, and calculating summary statistics to reveal the scale and extreme skewness of the market.
* **Data Visualization:** Utilizing Histograms and Box Plots to observe the density of the sales, alongside Correlation Matrices and Scatter Plots to establish and measure the linear relationships between different regional markets.

## Key Findings

The visual and statistical analyses demonstrated that the gaming industry is heavily hit-driven, with a massive concentration of outliers representing "mega-hit" games. 
* **North American Dominance:** NA Sales and Global Sales have an almost perfect correlation (**0.94**), indicating that North American success heavily dictates global success.
* **Japanese Market Isolation:** JP Sales demonstrated surprisingly weak correlations with both Western markets (NA: **0.45**, EU: **0.44**), suggesting a highly distinct consumer preference in the region.

## Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
