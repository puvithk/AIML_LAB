import random

start , end = list(map(int , input().split()))

secrect = random.randint(start , end)
 
while True:
    number = int(input("Enter the guessed number"))
    if number == secrect:
        print(f'You guessed it right !!!!!! The number was {secrect} : ')
        break
    if number < secrect:
        print(f'Number {number} is Small')
    else :
        print(f'Number {number} is Big')