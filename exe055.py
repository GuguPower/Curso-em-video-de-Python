lista = []

for i in range(5):
    n = float(input(f"Digite o peso da pessoa {i+1}: "))  
    lista.append(n)

print("Maior peso da lista:", max(lista))
print("Menor peso da lista:", min(lista))
