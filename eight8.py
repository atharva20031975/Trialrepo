import numpy as np


arr = np.array([10, 20, 30, 40, 50])


mask = arr > 25

print("Mask:", mask)              
print("Values above 25 in array:", arr[mask])     
