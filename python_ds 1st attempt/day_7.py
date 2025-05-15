import numpy as np
import time
import sys

# a=np.array([1,2,3])
# print(a)
# print(type(a))
# print(a[0])
# print(a[1])
# print(a[2])

# l=range(1000)
# print(sys.getsizeof(1)*len(l))
# array=np.arange(1000)
# print(array.size*array.itemsize)
# size=100000000
# l1=range(size)
# l2=range(size)
# start=time.time()
# result=[(x+y) for x,y in zip(l1,l2)]
# print("python list took:",(time.time()-start)*1000)

# a1=np.arange(size)
# a2=np.arange(size)
# start=time.time()
# result=a1+a2
# print("numpy took:",(time.time()-start)*1000)

# a=np.array([1,2,3,5,6])
# print(a[:3],"\n")
# print(a.ndim)

# b=np.array([[1,2,3],[4,5,6],[7,8,9]])

# print(b.ndim)
# print(b.itemsize)

# c=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]],dtype=np.int16)
# print(c.itemsize)
# d=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]],dtype=np.float64)
# print(d.itemsize)
# print(d)
# print(d.size)
# print(d.shape)

# e=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]],dtype=np.complex128)
# print(e.itemsize)
# print(e)

# print(np.zeros((4,4)))
# print(np.ones((4,4)))

# l=range(5)
# print(l)

# print(np.arange(5))
# print(np.arange(1,5,2))

# print(np.linspace(1,5,100))

# print(
#     c.reshape(3,4))
# print(c.ravel() )

# print(c.reshape(3,4).ravel())
# print(c)
# print(c.min())
# print(c.max())
# print(c.sum())

# print(c.sum(axis=0))
# print(c.sum(axis=1))

# print(np.sqrt(c))
# print(c)

# print(np.std(c))

a=np.array([[1,2,3],
    [5,6,7]])
b=np.array([[4,56,6],
    [12,34,56]])

print(a)
print(b)
print(a+b)
print(a*b)
print(a/b)
# print(a.dot(b))
b=b.T
print(a @ b)
print(a.dot(b))

