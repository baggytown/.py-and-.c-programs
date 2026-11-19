import matplotlib.pyplot as plt
import pandas as pd

# Create DataFrame
df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Attendance":,
    }
)

# Plot bar chart
df.plot(kind="bar", x="Name", y="Attendance", legend=False)
plt.ylabel("Attendance (%)")
plt.show()
