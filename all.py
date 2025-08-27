import numpy as np

# 1. Creating Arrays

arr = np.array([1, 2, 3])                     # 1D array
arr2d = np.array([[1, 2], [3, 4]])            # 2D array
zeros = np.zeros((3, 3))                      # array of zeros
ones = np.ones((2, 4))                        # array of ones
full = np.full((2, 3), 7)                     # filled with a specific value
eye = np.eye(3)                               # identity matrix
arange_arr = np.arange(0, 10, 2)              # range array
linspace_arr = np.linspace(0, 1, 5)           # equally spaced values


# 2. Random Numbers

rand = np.random.rand(2, 3)                   # uniform [0,1)
randn = np.random.randn(2, 3)                 # normal distribution
randint = np.random.randint(1, 10, (2, 3))    # random integers
choice = np.random.choice([1, 2, 3, 4, 5])    # random choice
seed = np.random.seed(42)                     # reproducibility


# 3. Array Properties

print("Shape:", arr2d.shape)                  # shape
print("Size:", arr2d.size)                    # total elements
print("Dimensions:", arr2d.ndim)              # number of dimensions
print("Datatype:", arr2d.dtype)               # data type


# 4. Indexing & Slicing

print("Element [0,1]:", arr2d[0, 1])          # indexing
print("First row:", arr2d[0])                 # first row
print("First column:", arr2d[:, 0])           # first column
print("Slice:", arr2d[:2, 1:])                # slicing
print("Boolean Indexing:", arr2d[arr2d > 2])  # condition


# 5. Reshaping

reshaped = np.arange(12).reshape(3, 4)        # reshape
flattened = reshaped.ravel()                  # flatten to 1D
transposed = reshaped.T                       # transpose


# 6. Concatenation & Splitting

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
concat = np.concatenate([a, b])               # concatenate
vstack = np.vstack([a, b])                    # stack vertically
hstack = np.hstack([a, b])                    # stack horizontally
split = np.array_split(np.arange(10), 3)      # split into parts


# 7. Element-wise Operations

arr = np.array([1, 2, 3, 4])
print("Addition:", arr + 5)
print("Subtraction:", arr - 2)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)
print("Power:", arr ** 2)


# 8. Mathematical Functions

print("Square root:", np.sqrt(arr))
print("Exponential:", np.exp(arr))
print("Logarithm:", np.log(arr))
print("Sine:", np.sin(arr))
print("Cosine:", np.cos(arr))


# 9. Statistical Functions

print("Mean:", arr.mean())
print("Median:", np.median(arr))
print("Standard Deviation:", arr.std())
print("Variance:", arr.var())
print("Min:", arr.min(), "Max:", arr.max())
print("Sum:", arr.sum())
print("Argmin:", arr.argmin(), "Argmax:", arr.argmax())


# 10. Linear Algebra

mat = np.array([[1, 2], [3, 4]])
vec = np.array([5, 6])
print("Matrix Multiplication:", np.dot(mat, vec))
print("Transpose:\n", mat.T)
print("Determinant:", np.linalg.det(mat))
print("Inverse:\n", np.linalg.inv(mat))
print("Eigenvalues:", np.linalg.eig(mat)[0])
print("Eigenvectors:\n", np.linalg.eig(mat)[1])


# 11. Broadcasting

mat = np.ones((3, 3))
vec = np.array([1, 2, 3])
print("Broadcasting:\n", mat + vec)


# 12. Sorting & Searching

arr = np.array([3, 1, 2, 5, 4])
print("Sorted:", np.sort(arr))
print("Indices of sorted:", np.argsort(arr))
print("Where > 3:", np.where(arr > 3))


# 13. Copy vs View

original = np.array([1, 2, 3])
view = original.view()                         # shallow copy
copy = original.copy()                         # deep copy
original[0] = 99
print("View:", view, "Copy:", copy)

# 14. Unique & Set Operations

arr = np.array([1, 2, 2, 3, 4, 4, 5])
print("Unique:", np.unique(arr))
print("Union:", np.union1d([1, 2, 3], [3, 4, 5]))
print("Intersection:", np.intersect1d([1, 2, 3], [2, 3, 4]))
print("Set Difference:", np.setdiff1d([1, 2, 3], [2, 3, 4]))

# 15. Save & Load Arrays

np.save("array.npy", arr)                      # save
loaded = np.load("array.npy")                  # load
print("Loaded Array:", loaded)
