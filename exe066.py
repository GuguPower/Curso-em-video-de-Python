lista = []
cont = 0

n = int(input("Digite um número (ou 999 para parar): "))

if n!=999:
    cont = cont + 1
    lista.append(n)
    while n!=999:
        n = int(input("Digite um número (ou 999 para parar): "))
        if n==999:
            print("PROGRAMA ENCERRADO!")
            break
        else:
            lista.append(n)
            cont = cont + 1
else:
    print("PROGRAMA ENCERRADO!")

print("Soma dos números:",sum(lista))
print("Você digitou:",cont,"número(s)")