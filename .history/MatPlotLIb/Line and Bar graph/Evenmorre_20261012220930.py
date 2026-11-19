import matplotlib.pyplot as plt

import pandas as pd

data = {
    "Employee": ["Alice", "Bob", "Charlie", "David"],
    "Salary": [
        100000,
        192192,
        188822,
    ],
}
df = pd.DataFrame(data)


df.plot(x="Employee", y="Salary", kind="bar")
plt.show()
