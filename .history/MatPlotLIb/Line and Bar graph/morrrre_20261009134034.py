import matplotlib.pyplot as plt
import pandas as pd

# 1. Create DataFrame
data = {
    "Department": ["HR", "IT", "Sales", "Finance"],
    "Employees":,
}
df = pd.DataFrame(data)

# 2. Plot bar chart
df.plot(x="Department", y="Employees", kind="bar")
plt.show()
