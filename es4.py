# Guest the number game

import random

secret = random.randrange(0, 100000)

while True:
    answer = input('Give me a number: ')
    try:
        answer = int(answer)
    except:
        print('Invalid number')
        continue

    if answer == secret:
        print('You win')
        break
    elif answer < secret:
        print('Too low')
    else:
        print('Too high')
    