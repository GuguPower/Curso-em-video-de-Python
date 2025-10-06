import random

lista = []

for i in range(4):
    n = input("Digite o nome: ")
    lista.append(n)

random.shuffle(lista)

print("A ordem é:",lista)