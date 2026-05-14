import random

num = random.randint(1, 100)

def intro():
    print("May I have your name?")
    global name
    name = input()
    print("Hello, " + name + ", we are going to play a game. I will think of a number between 1 and 100 and you have to guess it.")

intro()

guess = None

while guess != num:
    guess = int(input("Guess the number: "))

    if guess < num:
        print("Too low, try again " + name)
    elif guess > num:
        print("Too high, try again " + name)
    else:
        print("Congratulations " + name + "! You got it!")