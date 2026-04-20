import random

while True:
    guess = input("Heads or tails? (h/t, or q to quit): ").lower()
    if guess == 'q':
        break
    flip = random.choice(['h', 't'])
    print("Heads!" if flip == 'h' else "Tails!")
    print("You win!\n" if guess == flip else "You lose!\n")
