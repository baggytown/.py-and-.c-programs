import matplotlib.pyplot as plt
import pandas as pd

# 1. Create DataFrame
data = {
    "Employee": ["Alice", "Bob", "Charlie", "David"],
    "Salary":,
}
df = pd.DataFrame(data)

# 2. Plot bar chart
df.plot(x="Employee", y="Salary", kind="bar")
plt.show()
