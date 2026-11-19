import matplotlib.pyplot as plt
import pandas as pd

# 1. Create the DataFrame
data = {
    "City": ["Tokyo", "Delhi", "Shanghai", "São Paulo", "Mexico City"],
    "Population":,
}
df = pd.DataFrame(data)

# 2. Create the bar chart
plt.bar(df["City"], df["Population"])

# 3. Add labels
plt.title("City Population Comparison")
plt.xlabel("Cities")
plt.ylabel("Population (Tens of Millions)")

# 4. Display the chart
plt.show()
