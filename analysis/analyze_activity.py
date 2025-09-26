import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("../logs/activity_log.csv")

# Show the first few rows
print("🔍 First few rows of your log:")
print(df.head())

# Count how many times each app/window was active
window_counts = df["Active Window"].value_counts()

print("\n📊 Top 10 Most Used Windows:")
print(window_counts.head(10))

# Plot the top 10 as a bar chart
window_counts.head(10).plot(kind='barh', figsize=(10, 6), color='skyblue')
plt.title("Top 10 Most Used Applications / Windows")
plt.xlabel("Times Active")
plt.ylabel("Window Title")
plt.gca().invert_yaxis()  # Put most-used at the top
plt.tight_layout()
plt.show()
