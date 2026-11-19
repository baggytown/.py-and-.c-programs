import matplotlib.pyplot as plt

# 1. Data
products = ['A', 'B', 'C', 'D', 'E']
sales = [12000, 27000, 15000, 31000, 18000]

# 2. Plot
plt.bar(products, sales)

# 3. Labels
plt.title('Product Sales')
plt.xlabel('Products')
plt.ylabel('Sales')

# 4. Show
plt.show()
