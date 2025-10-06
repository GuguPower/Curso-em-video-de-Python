lista = []

for i in range(5):
    n = int(input("Digite um número: "))
    lista.append(n)
    
    lista.sort()
    
    if n==max(lista):
        print("Adicionado ao final da lista!")
    else:
        print("Elemento adicionado a posição",lista.index(n))
    
print("Lista ordenada:",lista)