from random import randint
from time import sleep

def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

dicionario = {}
lista = []

for i in range(4):
    dicionario[f"Jogador {i + 1}"] = randint(1, 6)


for k, v in dicionario.items():
    print(f"{k} tirou {v} no dado")
    sleep(1)

espaco()






