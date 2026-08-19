# from functools import reduce

# def square(n):
#     return n*n
# square = lambda x: x*x
# print(square(5))

# a = ["Abdul", "Mannan", "Coder"]
# final = "::".join(a)
# print(final)


# a = "{1} is a good {0}".format("Abdul-Mannna", "Boy")
# print(a)

#map example 
# l = [1, 2, 3, 4, 5]
# square = lambda x: x*x
# sqList = map(square, 1)
# print(list(sqList))

# filter example

# def even(n):
#     if (n%2 == 0):
#         return True
#     return False
# onlyEven = filter(even, l)
# print(list(onlyEven))


# reduce example

# def sum (a, b):
#     return a + b
# mul  = lambda x,y:x*y
# print(reduce(sum, l))
# print(reduce(mul, l))