import random
def guess():
    secret = random.randint(1,20)
    attempt = 0

    while True:
        gu = int(input('Guess the number: '))
        attempt += 1

        if gu > 20 or gu < 1:
            print("Out of range! Guess between 1 and 20.")
        elif gu > secret:
            print('Too high')
        elif gu < secret:
            print('Too low')
        else:
            print(f'Correct! You made {attempt} attempts.')
            break

choice = input('Do you want to play a game of guess? ')
if choice == "yes":
    guess()

