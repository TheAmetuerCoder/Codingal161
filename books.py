import pandas as pd
import matplotlib.pyplot as plt

data = {
    'student': ['Alice', 'Ben', 'Chloe', 'Daniel', 'Emma', 'Felix', 'Grace', 'Hannah', 'Ivy', 'Jack'],
    'books_2020': [12, 5, 8, 10, 15, 7, 6, 9, 13, 11],
    'books_2024': [20, 9, 14, 12, 25, 10, 11, 15, 18, 17]
}

df = pd.DataFrame(data)
df['growth'] = df['books_2024'] - df['books_2020']
df = df.sort_values('growth', ascending=False).head(5).reset_index(drop=True)

plt.figure(figsize=(10,6))
plt.bar(df['student'], df['growth'], color='skyblue', width=0.6, edgecolor='black')
plt.xlabel('Student')
plt.ylabel('Increase in Books Read')
plt.title('Top 5 Students with Biggest Growth in Books Read (2020–2024)', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
for x, y in zip(df['student'], df['growth']):
    plt.annotate(str(y),
                 (x, y),
                 textcoords="offset points",
                 xytext=(0, 8),
                 ha='center')
plt.show()