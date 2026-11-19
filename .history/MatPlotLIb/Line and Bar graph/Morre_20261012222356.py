import matplotlib.pyplot as plt

import pandas as pd

data = {
    "City": ["Tokyo", "Delhi", "Shanghai", "São Paulo", "Mexico City"],
    "Population": [],
}
df = pd.DataFrame(data)


plt.bar(df["City"], df["Population"])


plt.title("City Population Comparison")
plt.xlabel("Cities")
plt.ylabel("Population (Tens of Millions)")


plt.show()
