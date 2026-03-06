print( )
print("Welcome to the number guesser game")
print( )
print("Pick a mode to play:")
print("1. 2 digits")
print("2. 3 digits")
print("3. 4 digits")

user_input = int(input("Which Option? "))
print( )

if user_input == 1:

    confirmation = input("You picked mode 1, is that correct? (y/n): ").lower()

    if confirmation == "y":
        import random
        random_2digi = random.randint(10, 99)

        print("I've picked a random 2 digit number! ")

        guess = int(input("Guess a 2 digit number: "))

        while guess != random_2digi:

            if guess < random_2digi:
                print("-----Too low!")
            elif guess > random_2digi:
                print("-----Too high!")

            guess = int(input("-------> Guess again: "))

        print("You got it! YAY")


if user_input == 2:

    confirmation = input("You picked mode 2, is that correct? (y/n): ").lower()

    if confirmation == "y":
        import random
        random_3digi = random.randint(100, 999)

        print("I've picked a random 3 digit number! ")

        guess = int(input("Guess a 3 digit number: "))

        while guess != random_3digi:

            if guess < random_3digi:
                print("-----Too low!")
            elif guess > random_3digi:
                print("-----Too high!")

            guess = int(input("------->Guess again: "))

        print("You got it! YAY")


if user_input == 3:

    confirmation = input("You picked mode 3, is that correct? (y/n): ").lower()

    if confirmation == "y":
        import random
        random_4digi = random.randint(1000, 9999)

        print("I've picked a random 4 digit number! ")

        guess = int(input("Guess a 4 digit number: "))

        while guess != random_4digi:

            if guess < random_4digi:
                print("-----Too low!")
            elif guess > random_4digi:
                print("-----Too high!")

            guess = int(input("------->Guess again: "))

        print("You got it! YAY")
        