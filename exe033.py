lista = []

for i in range(3):
    n = int(input(f"Digite o número {i+1} da lista: "))
    lista.append(n)

print("O maior número é:",max(lista))
print("O menor numero é:",min(lista))
