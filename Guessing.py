import random 

print("""Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You have 5 chances to guess the correct number.

Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances) 
      """)

difficulty = int(input("Enter your choice: "))

if difficulty == 1: 
    chances = 10
    chosen = "Easy"
elif difficulty == 2: 
    chances = 5
    chosen = "Medium"
else:
    chances = 3
    chosen = "Hard"

print(f"""
Great! You have selected the {chosen} difficulty level.
Let's start the game! 
      """)

number = random.randint(1, 100)
print(number)

for i in range(chances): 
    guess = int(input("Enter your guess: "))

    if number != guess: 
        count += 1

        if number < guess: 
            print(f"Incorrect! The number is less than {guess}\n")
        
        elif number > guess: 
            print(f"Incorrect! The number is more than {guess}\n")

    else:
        print(f"Congratulations! You guessed the correct number in {i} attempts")

