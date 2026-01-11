import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

try:
    df = pd.read_csv('layoffs.csv')
    print("✅ Dataset loaded successfully.")
except FileNotFoundError:
    print("❌ Error: 'layoffs.csv' not found.")
    exit()

print("\n--- Cleaning Data ---")

df['date'] = pd.to_datetime(df['date'])

df = df.dropna(subset=['total_laid_off'])

df['industry'] = df['industry'].fillna('Unknown')
df['stage'] = df['stage'].fillna('Unknown')

df['Year'] = df['date'].dt.year
df['Month_Year'] = df['date'].dt.to_period('M')

print(f"Data cleaned. Remaining rows: {len(df)}")

print("\n--- Generating Insights ---")

top_industries = df.groupby('industry')['total_laid_off'].sum().sort_values(ascending=False).head(10)
print("\nTop 5 Industries by Layoffs:")
print(top_industries.head(5))

top_countries = df.groupby('country')['total_laid_off'].sum().sort_values(ascending=False).head(10)

monthly_trend = df.groupby('Month_Year')['total_laid_off'].sum()
monthly_trend.index = monthly_trend.index.astype(str)

sns.set_style("whitegrid")
plt.figure(figsize=(20, 15))

plt.subplot(2, 2, 1)
sns.barplot(x=top_industries.values, y=top_industries.index, palette='viridis')
plt.title('Top 10 Industries by Total Layoffs', fontsize=14)
plt.xlabel('Number of Employees')

plt.subplot(2, 2, 2)
sns.barplot(x=top_countries.values, y=top_countries.index, palette='magma')
plt.title('Top 10 Countries by Total Layoffs', fontsize=14)
plt.xlabel('Number of Employees')

plt.subplot(2, 1, 2)
plt.plot(monthly_trend.index, monthly_trend.values, marker='o', linestyle='-', color='crimson')
plt.title('Global Tech Layoffs Trend (Monthly)', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.ylabel('Employees Laid Off')
plt.grid(True)

plt.tight_layout()
plt.savefig('layoffs_analysis_dashboard.png')
print("\n✅ Dashboard saved as 'layoffs_analysis_dashboard.png'")
plt.show()