# import time
# import sys

# def print_lyrics():
#     lyrics = [
#         "Haathon ko sambhale mere haathon mein",
#         "Kaise haaton ko sambhale mere haathon mein",
#         "Jab tak neend na aaye, inn lakeeron mein...",
#         "Haaye"
#     ]
    
#     delays = [1.0, 0.8, 1.12, 0.9]

#     print("Arz kya hai?.........")
#     time.sleep(1.4)

#     for i, line in enumerate(lyrics):
#         for char in line:
#             sys.stdout.write(char)
#             sys.stdout.flush()
#             time.sleep(0.05)
#         print()  
#         time.sleep(delays[i])


# print_lyrics()



import time
import random

def typing_test():
    words = ["python", "coding", "keyboard", "speed", "program", "function", "variable"]
    word = random.choice(words)
    
    print("Typing Speed Test! ⚡")
    print(f"Type this word: {word}")
    
    start = time.time()
    user_input = input(">>> ")
    end = time.time()
    
    if user_input == word:
        total_time = round(end - start, 2)
        print(f"Great! You typed correctly in {total_time} seconds 🎉")
    else:
        print("Galat type hua 😅. Try again!")

typing_test()
