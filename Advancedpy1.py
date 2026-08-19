# from first import myFunc  In his code from first.py


# if (n := len ([1, 2, 3, 4, 5])) >3:
#     print(f"List is long ({n} elements, expected <= 3)")

# from typing import List, Union, Tuple
# n : int = 5
# name: str = "Abdul"
# def sum(a: int, b: int) -> int:
#     return a+b

# def https_status(status):
#     match status:
#         case 200:
#             return "OK"
#         case 400:
#             return "Not Found"
#         case 500:
#             return "Internal serve error"
#         case _:
#             return "Unknwon status"
# print(https_status(5007))        
     

# try:
#     a = int(input("Hey, Enter a number:"))
#     print(a)
# except ValueError as v:
#     print(v)    
#     print("Heyyye")    
# except Exception as e:
#     print(e)
# print("Thank you")    


# try:
#     a = int(input("Hey, Enter a number:"))
#     print(a)    
# except Exception as e:
#     print(e)
# else:    
#     print("I am inside else")



# a = int(input("Enter a number:"))
# b = int(input("Enter second number:"))
# if(b==0):
#     raise ZeroDivisionError("Hey our program is not meant to divide number by zero:")
# else:
#     print(f"The dividion a/b is {a/b}")


# def main():
#     try:
#         a = int(input("Hey, Enter a number:"))
#         print(a)
#         return   
#     except Exception as e:
#         print(e)
#         return
#     finally:    
#         print("I am inside else")
# main()




# a = 89
# def fun():
#     #  global a
#     a = 3
#     print(a)
# fun()
# print(a)    



# l = [3, 513, 53, 535]
# index  = 0
# for  item in l:
#     print(f"The item number is at index")
#     index += 1
# This can be simplified using  ennumerate function   
# for index, item in enumerate(1):
#     print(f"The item number at index {index} is {item}")


# myList = [1, 2, 3, 5, 9, 10]
# squaredList = []
# for item in myList:
#     squaredList.append(item*item)
# squaredList = [i*i for i in myList]
# print(squaredList)


