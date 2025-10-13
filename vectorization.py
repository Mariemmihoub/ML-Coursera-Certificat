import numpy as np
import time

# Vector creation
# NumPy routines which allocate memory and fill arrays with value
a=np.zeros(4);
print(f"np.zeros(4): {a}, a.shape: {a.shape}, a.datatype: {a.dtype}")
a=np.zeros((4,));
print(f"np.zeros(4,): {a}, a.shape: {a.shape}, a.datatype: {a.dtype}")
a=np.random.random_sample(4);
print(f"np.random.random_sample(4): {a}, a.shape: {a.shape}, a.datatype: {a.dtype}")

# NumPy routines which allocate memory and fill arrays with value but do not accept shape as input argument
a= np.arange(4);
print(f"np.arange(4): {a}, a.shape: {a.shape}, a.datatype: {a.dtype}")
a= np.random.rand(4);
print(f"np.random.rand(4): {a}, a.shape: {a.shape}, a.datatype: {a.dtype}")

# NumPy routines which allocate memory and fill with user specified values
a = np.array([5,4,3,2]);  print(f"np.array([5,4,3,2]):  a = {a},     a shape = {a.shape}, a data type = {a.dtype}")
a = np.array([5.,4,3,2]); print(f"np.array([5.,4,3,2]): a = {a}, a shape = {a.shape}, a data type = {a.dtype}")

# Vector operations

a = np.arange(10); #vector indexing operations on 1-D vectors
print(a)
print(f"a[2].shape: {a[2].shape}, a[2] = {a[2]}, accessing an elemnet returns a scalar") #access an element

print(f"a[-1]: {a[-1]}, accessing the last element")

#Slicing :  in NumPy (and Python in general) is a way to extract a portion (sub-array) of an array using a special

a = np.arange(10);
print(f"a = {a}")

c= a[2:7:1];
print(f"c = {c} ")

c=a[:3];
print(f"c = {c}")

c=a[3:];
print(f"c = {c}")

c=a[::2];
print(f"c = {c}")

c=a[-3:];
print(f"c = {c}")

#  Single vector operations
a=np.array([1,2,3,4]);
print(f"a = {a}")

b = -a;
print(f"b = -a = {b}")

b=np.sum(a);
print(f"b = np.sum(a) = {b}")

b = np.mean(a);
print(f"b = np.mean(a) = {b}")

b=a**2;
print(f"b = a**2 = {b}")

# Vector Vector element-wise operations : Most of the NumPy arithmetic, logical and comparison operations apply to vectors.

a=np.array([1,2,3,4]);
b=np.array([-1,-2,3,4]);
print(f"Binary operations work elements wise: {a + b}")

# Scalar Vector operations
a = np.array([1, 2, 3, 4])

# multiply a by a scalar
b = 5 * a 
print(f"b = 5 * a : {b}")
