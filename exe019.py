import random

lista = []

for i in range (4):
    n = input("Digite o nome: ")
    lista.append(n)

num = random.randint(0,3)

print("O aluno escolhido é:",lista[num])