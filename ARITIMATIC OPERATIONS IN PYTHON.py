import numpy as np

a = np.arange(9,dtype = np.float64).reshape(3,3)
print("first array")
print(a)
print("\n")

b = np.array([10,10,10])
print("second array")
print(b)
print("\n")

print("ADD TWO ARRAYS")
print(np.add(a,b))
print("\n")

print("SUBTRACT TWO ARRAYS")
print(np.subtract(a,b))
print("\n")

print("MULTIPLY TWO ARRAYS")
print(np.multiply(a,b))
print("\n")

print("DIVIDE TWO ARRAYS")
print(np.divide(a,b))
print("\n")