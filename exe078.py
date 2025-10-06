lista = []

for i in range(5):
    n = int(input((f"Digite o ítem da posição {i}: ")))
    lista.append(n)

print("Números digitados:", lista)

print(f"Maior elemento da lista é {max(lista)} na(s) posição(ões):", end=" ")
for i, v in enumerate(lista):
    if v == max(lista):
        print(i, end=" ")

print(f"\nMenor elemento da lista é {min(lista)} na(s) posição(ões):", end=" ")
for i, v in enumerate(lista):
    if v == min(lista):
        print(i, end=" ")
