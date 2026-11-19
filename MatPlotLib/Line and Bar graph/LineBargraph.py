import matplotlib.pyplot as plt

import pandas as pd

data = {"student": ["A", "B", "C", "D", "E"], "marks": [100, 97, 68, 24, 67]}
df = pd.DataFrame(data)
print(df)
plt.plot(df["student"], df["marks"], marker="o")
plt.xlabel("student")
plt.ylabel("marks")
plt.show()

plt.bar(df["student"], df["marks"])
plt.xlabel("student")
plt.ylabel("marks")
plt.show()
