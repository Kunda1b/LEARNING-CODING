import random

print("Hi! Welcome to the the number guessing Game. \nYou have 7 chances to gues the number. Let's start")

low = int(input("enter the lower Bound: "))
high = int(input("enter the higher Bound: "))

print(f"\nYou have 7 chances to guess the number between {low} and {high}. Let's start!")

num = random.randint(low, high)
chances = 7
guess_count = 0

while guess_count < chances:
    guess_count += 1
    guess = int(input("Enter your guess: "))
    if guess == num:
        print(f"Correct! The number is {num}. You guess it in {guess_count} attempts")
        break

    elif guess_count >= chances and guess != num:
        print(f"Sorry! The number is {num}. better luck next time.")

    elif guess > num:
        print("Too high! Try lower number")

    elif guess < num:
        print("Too low! Try higher number")    
    
    again = input("Do you want to continue(yes/no: )").lower()
    if again == "yes":
        continue