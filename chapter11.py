# class TwoDVector:
#     def __init__(self, i, j):
#         self.i = i
#         self.j = j
# def show(self):
#     print(f"The Vector is{self.i}i + {self.j}j ")
# class ThreeDvector(TwoDVector):
#     def __init__(self, i, j, k):
#         super().__init__(i, j)
#         self.k = k  
#     def show(self):
#         print(f"The vector is {self.i}i + {self.j}j + {self.k}k")
# a = TwoDVector(1, 2)
# a.show()
# b = ThreeDvector(1, 2, 3)
# b.show()                      



# class Animals:
#     pass
# class Pets(Animals):
#     pass
# class Dog(Pets):
#     @staticmethod
#     def bark():
#         print("Bow Bow!")


# class Employee:
#     salary  =234
#     increment  = 20
#     @property
#     def salaryAfterIncrement(self):
#         return(self.salary + self.salary * {self.increment/100})
#     @salaryAfterIncrement.setter
#     def salaryAfterIncrement(self, salary):
#         self.increment  = ({salary/self.salary} -1)*100

# e = Employee()
# e.salaryAfterIncrement = 280.8
# print(e.increment)


# class Complex:
#     def __init__(self, r ,i):
#         self.r = r
#         self.i = i
#     def _add__(self, c2):
#         return Complex(self.r + c2.r, self.i + c2.i)  
#     def __mul_(self, c2):
#         real_part = self.r * c2.r - self.i * c2.i
#         imag_part = self.r * c2.i + self.i * c2.r  
#         return Complex(real_part, imag_part)
    
#     def __str__(self):
#         return f"{self.r} + {self.i}"
# c1 = Complex(1, 2)
# c2 = Complex(3, 4)
# print(c1 + c2)
# print(c1*c2)   



# class Vector:
#     def __init__(self, components):
#         """
#         components: list or tuple of numbers
#         """
#         self.components = list(components)
#         self.n = len(components)

#     def __str__(self):
#         return f"Vector({self.components})"

#     def __add__(self, other):
#         """Vector addition"""
#         if self.n != other.n:
#             raise ValueError("Vectors must have the same dimension")
#         result = [a + b for a, b in zip(self.components, other.components)]
#         return Vector(result)

#     def __mul__(self, other):
#         """Dot product"""
#         if self.n != other.n:
#             raise ValueError("Vectors must have the same dimension")
#         return sum(a * b for a, b in zip(self.components, other.components))


# # Example usage
# v1 = Vector([1, 2, 3])
# v2 = Vector([4, 5, 6])

# print("v1 + v2 =", v1 + v2)     # Vector addition
# print("v1 * v2 =", v1 * v2)     # Dot product



# class Vector:
#     def __init__(self, x, y, z):
#         self.x, self.y, self.z = x, y, z

#     def __str__(self):
#         return f"{self.x}i + {self.y}j + {self.z}k"



# class Vector:
#     def __init__(self, l):
#         self.l = l
#     def _len_(self):
#         return len(self.i)
# v1 = Vector({1, 2, 3})
# print(len{v1})    
