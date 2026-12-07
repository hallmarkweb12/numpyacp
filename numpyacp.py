import numpy as np
arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print(arr,"Shape",arr.shape)
print(arr[1,1])
print(arr*3)
print(arr.sum())
print(arr.mean())
print(arr.max())
print(arr.min())
print(arr.sum(axis=0))