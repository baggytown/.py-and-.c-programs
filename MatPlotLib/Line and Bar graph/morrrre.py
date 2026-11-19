import matplotlib.pyplot as plt

import pandas as pd

data = {
    "Department": ["HR", "IT", "Sales", "Finance"],
    "Employees": ["Bob", "David", "Ted", "Liam"],
}
df = pd.DataFrame(data)


df.plot(x="Department", y="Employees", kind="bar")
plt.show()
