from random import randint
from time import sleep

def espaco():
    simbolo = "="
    qtnd = 50
    print(simbolo*qtnd)


def nao_sei():
    lista = []
    cont = 6
    while cont > 0:
        
        for i in range(cont):
            n = randint (1,100)
            lista.append(n)
    
        for i in range(cont):
            print(lista[i],end = " ",flush = True)
            sleep (1)
    
        print()
        print("O maior é:",max(lista))
        espaco()
        lista = []
        cont = cont - 2

nao_sei()
    