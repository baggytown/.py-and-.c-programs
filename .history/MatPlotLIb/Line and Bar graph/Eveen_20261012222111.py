import matplotlib.pyplot as plt

import pandas as pd

data = {
    "Category": ["Electronics", "Clothing", "Home", "Books"],
    "Sales": [
        40000,
        2000,
    ],
}
df = pd.DataFrame(data)


df.set_index("Category").plot(y="Sales", kind="pie")
plt.show()
