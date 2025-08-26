command = ""
started = False

while True :
    command = input('> ')
    if command == 'start':
        if started :
            print('the car is alredy started!!')
        else:
            started = True
            print('car started ...')
    elif command == 'stop':
        if not started :
            print ('th car is alredy stoped')
        else:
            started = False 
            print('car is stoped')
    elif command == 'help':
        print("""
start : to start the car!
stop : to stop the car!
quit : to exit the car !!
        """)
    elif command == 'quit':
        break
    else :
        print('Sorry i dont interstend you !!!')
    



