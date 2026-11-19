import matplotlib.pyplot as plt
import pandas as pd

# 1. Create DataFrame
data = {
    "Category": ["Electronics", "Clothing", "Home", "Books"],
    "Sales":,
}
df = pd.DataFrame(data)

# 2. Plot pie chart
df.set_index("Category").plot(y="Sales", kind="pie")
plt.show()
