import matplotlib.pyplot as plt

import pandas as pd

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],





}
df = pd.DataFrame(data)


df.plot(x="Month", y=["Product A", "Product B"], kind="line")
plt.show()
