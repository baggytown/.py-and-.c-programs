import numpy as np

# A 2D array with 2 rows and 3 columns
matrix = np.array([ [ 10, 20, 30 ], [ 40, 50, 60 ] ])

# Get rows and columns
rows, columns = matrix.shape

print("Rows:", rows)        # Output: 2
print("Columns:", columns)  # Output: 3
