# f = open("code.txt")
# content = f.read()
# if("These is First" in content):
#     print("The word These is First is persnet in the context")
# else:
#     print("The word These is First is not persent in the context")    
# f.close()

# import random
# def game():
#     print("You are playing the game...")
#     score = random.randint(1, 62)
#     with open("code.txt") as f:
#         hiscore= f.read()
#         if(hiscore!=""):
#          hiscore = int(hiscore)
#         else:
#             code = 0
#     print(f"Your score: {hiscore}")
#     if(score>hiscore):
#         with open("code.txt", "w") as f:
#             f.write(str(score))
#     return score
# game()                   

# def generateTable(n):
#     table = ""
#     for i in range(1, 11):
#         table += f"{n} X {i} = {n*i}\n"
#         with open(f"tables/table_{n}.text", "w") as f:
#             f.write(table)
# for i in range(1, 21):
#     generateTable(i)



# word = "Donkey"
# with open("code.txt", "r") as f:
#     Content  = f.read()
# ContentNew = Content.replace(word, "coders")
# with open("code.txt", "w") as f:
#     f.write(ContentNew)    



# words = ["First", "Secondary", "Third"]
# with open("code.txt", "r") as f:
#     Content  = f.read()
# for word in words:    
#     Content = Content.replace(words, "coders" * len(word))
# with open("code.txt", "w") as f:
#     f.write(Content) 



# with open("code.txt") as f:
#     content = f.read()
# if("python" in content):
#     print("Yes python is present")
# else:
#     print("No Python is no present")        


# with open ("code.txt") as f:
#     lines = f.readline()
# lineno = 1
# for line in  lines:
#     if("python" in line):
#         print(f"Yes python is present line no: {lineno}")
#         break
#     lineno += 1
# else:
#     print("No python is no present in the line")    



# with open ("code.txt") as f:
#     content = f.read()
# with open("this_copy.txt", "w") as f:
#     f.write(content)



# with open ("code.txt") as f:
#     content1 = f.read()
# with open ("this_copy.txt") as f:
#     content2 = f.read()   
# if(content1 == content2):
#     print("Yes these files are identical")
# else:
#     print("No these files are identical")      



# with open("this_copy.txt", "w") as f:
#     f.write("")


# with open("code.txt") as f:
#     content = f.read()
# with open("renamed_python.txt", "w") as f:
#     f.write(content)    