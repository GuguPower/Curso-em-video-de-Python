def espaco():
    simbolo = "="
    largura = 50
    print(simbolo*largura)

def fat(n,op):
    mul = 1
    lista = []
    
    for i in range(1,n+1):
        mul = mul*i
        lista.append(i)
    
    if op == "T":
        sorted(lista)
        for i in range(n):
            if lista[i]==n:
                print(lista[i], end = " = ")
            else:
                print(lista[i],end = " x ")
        
        print(mul)
    elif op == "F":
        print(mul)
    else:
        print("Opção inválida!")


n = int(input("Digite um número para calcular o fatorial: "))
print("[ T ] = True")
print("[ F ] = False")
op = input("Quer mostrar os cálculos ou somente o resultado? [t/f]: ").upper().strip()
espaco()
fat(n,op)