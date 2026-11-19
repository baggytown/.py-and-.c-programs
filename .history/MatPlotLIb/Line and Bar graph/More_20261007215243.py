import matplotlib.pyplot as plt
import pandas as pd

# Define X and Y data on separate lines
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12000, 15000, 14000, 19000, 22000, 26000]

data = {"Month": months, "Sales": sales}
df = pd.DataFrame(data)
print(df)

# Line Chart
plt.plot(df["Month"], df["Sales"], marker="o")
plt.xlabel("Month")
plt.ylabel("Sales")
# plt.show()