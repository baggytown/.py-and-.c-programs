import matplotlib.pyplot as plt

# 1. Data for 7 days and temperatures
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temps = [15, 17, 16, 19, 22, 21, 18]

# 2. Plot the line chart
plt.plot(days, temps)
plt.title("Weekly Temperature")
plt.show()
