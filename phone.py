phone = input('phone :')
list_number = {
    "1":"One",
    "2":"Two",
    "3":"Three",
    "4":"Foor",
    "5":"Five"
}
outpot = ""
for i in phone :
    outpot += list_number.get(i , "!") + " "
print(outpot)