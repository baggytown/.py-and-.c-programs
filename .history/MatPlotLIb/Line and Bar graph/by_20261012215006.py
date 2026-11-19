import matplotlib.pyplot as plt
import pandas as pd


df = pd.DataFrame({}
    
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Attendance":[100,70,89,98]
)


df.plot(kind="bar", x="Name", y="Attendance", legend=False)
plt.ylabel("Attendance (%)")
plt.show()
