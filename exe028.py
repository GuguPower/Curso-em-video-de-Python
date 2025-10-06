from random import randint

n = int(input("Digite um número de 1 a 10 para adivinhação: " ))
x = randint(1,10)

if n==x:
    print("Parabéns, o número pensado pelo computador também foi",n)
else:
    print("Erouuuuu, o computador pensou em",x,"você digitou",n)
