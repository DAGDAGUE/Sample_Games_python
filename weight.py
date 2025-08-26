weight = int(input('Weight: '))
unite = input('(l)bs or (k)g: ')

l = weight * 0.45
k = weight / 0.45

if unite == "l" :
    print(f'your weight is {l} lbs')
else :
    print(f'your weight is {k} kg')