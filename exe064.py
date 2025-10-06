lista = []
cont = 0

while True:
    n = int(input("Digite um número (999 para parar): "))
    if n!=999:
        lista.append(n)
        cont = cont + 1 
    else:
        break

print("A soma dos números é:",sum(lista))
print("A quantidade de números digitados é:",cont)