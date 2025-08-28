import random 

symb = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"   


request = int(input("Введите нужную длинну пароля (не меньше 7): "))    
while request < 7:
    request = int(input("Данная длинна не допустима! Введите нужную длинну пароля (не меньше 7): ")) 

passwrd =  ""   
for i in range(request):    
    passwrd += random.choice(symb) 

print("Ваш пароль: " + passwrd)
