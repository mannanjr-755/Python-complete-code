# class Employee:
#     company = 'ITC'
#     def show(self):
#         print(f"The name of the Employee is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company = 'ITC Infortech'
#     def show(self):
#         print(f"The name of the Employee is {self.name} and the salary is {self.salary}")
        
#     def showlanguage(self):
#         print(f"The name is {self.name} and he is good with {self.showlanguage} Languages")


# class Programer(Employee):
#     company = "ITC Infotech"
#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good with {self.Language} language")
# a = Employee()
# b = Programer()
# print(a.company, b.company)        




# class Employee:
#     company = 'ITC'
#     name = "Default name"
#     def show(self):
#         print(f"The name of the Employee is {self.name} and the company is {self.company}") 
# class Coder:
#     language = "Python"
#     def printLanguage(self):
#         print(f"Out of all the language here is your language: {self.language}"
#               )
# class Programer(Employee, Coder):
#     company = "ITC Infotech"
#     def showLanguage(self):
#         print(f"The name is {self.name} and he is good with {self.language} language")
# a = Employee()
# b = Programer()
# b.show()
# b.printLanguage()
# b.showLanguage()



# class Employee:
#         a = 1
# class Programmer(Employee):
#         b = 2
# class Manager(Programmer):
#         c = 3
# o = Employee()
# print(o.a)
# o = Programmer()
# print(o.a, o.b)
# o = Manager()
# print(o.a, o.b, o.c)


# class Employee:
#          def __init__(self):
#           print("Constructor of Employee")
#          a = 1
# class Programmer(Employee):
#         def __init__(self):
#             print("Constructor of Programer")
#         b = 2
# class Manager(Programmer):
#          def __init__(self):
#             super().__init__()
#             print("Constructor of Manager")
#          c = 3
# o = Employee()
# print(o.a)
# o = Programmer()
# print(o.a, o.b)
# o = Manager()
# print(o.a, o.b, o.c)



# class Employee:
#     a = 1
#     @classmethod
#     def show(cls):
#         print(f"The class attribute of is:  {cls.a}")
# e = Employee()
# e.a = 45 
# e.show()



# class Employee:
#     a = 1
#     @classmethod
#     def show(cls):
#         print(f"The class attribute of is:  {cls.a}")
#     @property
#     def name(self):
#         return f"{self.fname} {self.lname}"
#     @name.setter
#     def name(self,value):
#         self.fname  = value.split("")[0]
#         self.lname = value.split("")[1]    
# e = Employee()
# e.a = 45 
# e.name  = "Abdul_Mannan"
# print(e.fname, e.lname)
# e.show()


# class Number:
#     def __init__(self, n):
#         self.n = n
#     def __add__(self, num):
#         return self.n + num.n 
# n = Number(1)
# m = Number(2) 
# print(n + m)      
