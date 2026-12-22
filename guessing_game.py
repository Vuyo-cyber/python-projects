# Number guessing game : guess the secret number between 1 and 100


import random
secret_number = random.randint(1, 100)
print('I am thinking of a number between 1 and 100') 

guesses = 0
while True:
    guess = int(input('Take a guess: '))
    guesses = guesses + 1
    
    if guess < secret_number:
        print('Your guess is too low, try again')
    elif guess > secret_number:
        print('Your guess is too high, try again')
    else:
        print(f"Good job! You guessed my number in {guesses} guesses.")
        break


