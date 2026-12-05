
import pandas as pd

n = int(input())

data = []

for i in range(n):
    category, value = input().split()

    if value == "NA":
        value = None
    else:
        value = float(value)

    data.append([category, value])

df = pd.DataFrame(data, columns=['Category', 'Value'])

missing_count = df['Value'].isna().sum()

df['Value'] = df.groupby('Category')['Value'].transform(
    lambda x: x.fillna(x.mean())
)

print("Missing Values Filled:", missing_count)

print("Category Averages:")

averages = df.groupby('Category')['Value'].mean().sort_index()

for category, average in averages.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)
