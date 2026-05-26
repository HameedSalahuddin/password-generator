import random
g=1
n = int(input('enter the length of your password : '))
a = 'abcdefghijklmnopqrstuvwxyz'
caps = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
num = '1234567890'
sym = '!@#$%&*'
char = a
print('choose preferences')
upper = input('do you want to include uppercase[y/n] : ')
numbers = input('do you want numbers[y/n] : ')
symbols = input('do you want symbols[y/n] : ')
if upper == 'y':
    char = char + caps
if numbers == 'y':
    char = char + num
if symbols == 'y':
    char = char + sym
def password_generator():
    password = []
    for i in range(n):
        y = (random.choice(char))
        password.append(y)
        random.shuffle(password)
    main = ''
    for j in password :

        main = main+j
    return main
for i in range(3):
    x = password_generator()
    print(g,'.',x)
    g= g+1













