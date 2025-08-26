#Exercice 1:
prices = [20 , 20 ,80 , 80]
total = 0
for price in prices :
    total += price
print(total)

#Exercice 2:
stars = [5 ,2 ,5 ,5 ,2 ,2]
for star in stars :
    print(star * 'x')

#Exercice 3:
numbers = [10 ,30 ,50 ,20 ,100 ,999]
max = numbers[0]
for number in numbers :
    if number > max :
        max = number
print(max)