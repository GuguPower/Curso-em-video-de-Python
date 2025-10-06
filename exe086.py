matriz = []

for i in range(3):
    linha = []
    for j in range(3):
        n = int(input(f"Digite o valor ({i}, {j}) da matriz: "))
        linha.append(n)
    
    matriz.append(linha)

print("Matriz formatada: ")
for linha in matriz:
    print(linha)