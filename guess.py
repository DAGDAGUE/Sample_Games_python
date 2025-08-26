correct_guess = 9
initial_guess = 0
limit_guess = 3

while initial_guess < limit_guess :
    guess = int(input('Guess: '))
    initial_guess += 1
    if guess == correct_guess :
        print('you win !!')
        break
else :
    print('you lose !')
