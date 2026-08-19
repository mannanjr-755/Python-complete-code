# words = {
#     "madad": "Help",
#     "Krusi": "Chair",
#     "Billi": "Cat"
# }
# word = input("Enter the word you want meaning of: ")
# print(words[word])

# s = set()
# n = input("Enter Number 1:")
# s.add(int(n))
# n = input("Enter Number 1:")
# s.add(int(n))
# n = input("Enter Number 1:")
# s.add(int(n))
# n = input("Enter Number 1:")
# s.add(int(n))
# n = input("Enter Number 1:")
# s.add(int(n))
# n = input("Enter Number 1:")
# s.add(int(n))
# n = input("Enter Number 1:")
# s.add(int(n))
# print(s)

# s = set()
# s.add(18)
# s.add("18")
# print(s)

s = set()
s.add(20)
s.add(20.0)
s.add('20')
print(s)
print(len(s))

s = {}
print(type(s))

d = {}
name = input("Enter friends name:")
lang = input("Enter language name:")
d.update({name: lang})

name = input("Enter friends name:")
lang = input("Enter language name:")
d.update({name: lang})

name = input("Enter friends name:")
lang = input("Enter language name:")
d.update({name: lang})

name = input("Enter friends name:")
lang = input("Enter language name:")
d.update({name: lang})
print(d)

s = {8, 7, 12, "coder",[1,2]}
s[4][0] = 9
