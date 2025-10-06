from random import randint
from time import sleep

def espaco():
    simbolo = "="
    largura = 50
    print(simbolo*largura)

def pre(lista = []):
    for i in range(5):
        n = randint(1,100)
        lista.append(n)
    
    print("Lista:",end = " ",flush = True)
    sleep(1)
    for i in range(5):
        print(lista[i],end = " ",flush = True)
        sleep(1)

def par(lista = []):
    soma = 0
    for i in range(5):
        if lista[i]%2==0:
            soma = soma + lista[i]
    
    print("Soma dos elementos pares:",soma)


lista = []
pre(lista)
print()
espaco()
par(lista)
