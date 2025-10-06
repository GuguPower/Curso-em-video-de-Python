lista = []
cont = 0

while True:
    n = int(input("Digite um número: "))
    lista.append(n)
    cont = cont + 1
    
    op = input("Deseja continuar? [s/n]: ")
    
    if op == "n":
        break
    elif op != "s":
        print("OPÇÃO INVÁLIDA!")
        break
    
print("Média das idades:",sum(lista)/cont)
print("Maior idade:",max(lista))
print("Menor idade:",min(lista))
