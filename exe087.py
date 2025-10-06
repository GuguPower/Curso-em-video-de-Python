def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

matriz = []
lista_maior = []
soma = 0
soma_3 = 0

for i in range (3):
    linha = []
    for j in range (3):
        n = int(input(f"Digite o número da posição ({i}, {j}): "))
        linha.append(n)
        
        if n%2==0:
            soma += n
        
        if i==1:
            lista_maior.append(n)
        
        if i==2:
            soma_3 += n

    matriz.append(linha)

espaco()
print("O maior valor da segunda linha é:",max(lista_maior))
print("Soma dos valores pares da matriz:",soma)
print("Soma dos valores da terceira linha:",soma_3)
