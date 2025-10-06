from termcolor import colored

cont = 0

n = int(input("Digite um número: "))

for i in range(1,n+1):
    if n%i==0:
        cont = cont + 1
        print(colored(i,"yellow","on_black"))
    else:
        print(colored(i,"red","on_black"))

if cont>2:
    print("Esse número NÃO é PRIMO!")
else:
    print("Esse número é PRIMO!")