import matplotlib.pyplot as plt

import pandas as pd

data = {
    "City": ["Tokyo", "Delhi", "Shanghai", "São Paulo", "Mexico City"],
    "Population": [
        1000000,
        36789876,
        24567892,
        24567822,
    ],
}
df = pd.DataFrame(data)


plt.bar(df["City"], df["Population"])


plt.title("City Population Comparison")
plt.xlabel("Cities")
plt.ylabel("Population (Tens of Millions)")


plt.show()
