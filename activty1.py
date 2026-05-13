import random

num = random.randint(1, 100)

def intro():
    print("May I have your name?")
    global name
    name = input()
    print("Hello, " + name + "we are going to play a game, I will think of a number between 1 and 100 and you have to guess it")
guess = input("Guess the number: ")
if guess == num:
   print("Congratulations " + name)
   elif

