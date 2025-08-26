import random

def number() :
    for i in range(1) :
        x = random.randint(1 , 10)
        y = random.randint(1,10)
    return x , y

note = number()
print(note)


#--------------------------------------------------------------------------------------
#from pathlib import Path

#path = Path()

#for file in path.glob('*'):
#    print(file)  

