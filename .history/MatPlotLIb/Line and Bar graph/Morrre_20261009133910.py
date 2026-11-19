import matplotlib.pyplot as plt


days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temps = [15, 17, 16, 19, 22, 21, 18]


plt.plot(days, temps)
plt.title("Weekly Temperature")
plt.show()
