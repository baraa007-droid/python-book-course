number = 42
guesses = [50, 30, 42]
attempts = 0
for guess in guesses:
    attempts = attempts + 1
    if guess == number:
        print("Correct in", attempts, "tries")
        break
    print("too high" if guess > number else "too low")
