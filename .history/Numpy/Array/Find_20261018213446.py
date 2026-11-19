import numpy as np

arr = np.array([ 12, 55, 34, 88, 50, 91 ])

# Filter for numbers strictly greater than 50
filtered_values = arr[ arr > 50 ]

print(filtered_values)  # Output: [55 88 91]
