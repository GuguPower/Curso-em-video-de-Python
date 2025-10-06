lista = []

for i in range(6):
    n = int(input("Digite um número: "))
    if n%2==0:
        lista.append(n)

print("A soma dos números pares da sequência é:",sum(lista))