import matplotlib.pyplot as plt


products = ['A', 'B', 'C', 'D', 'E']
sales = [12000, 27000, 15000, 31000, 18000]


plt.bar(products, sales)


plt.title('Product Sales')
plt.xlabel('Products')
plt.ylabel('Sales')


plt.show()
