import matplotlib.pyplot as plt
import pandas as pd


df = pd.DataFrame({}
    
        "Name": ["Alice", "Bob", "Charlie", "D


df.plot(kind="bar", x="Name", y="Attendance", legend=False)
plt.ylabel("Attendance (%)")
plt.show()
