def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

lista = []
cont = 0

while True:
    n = int(input("Digite um número: "))
    lista.append(n)
    cont = cont + 1
    
    op = input("Deseja continuar? [s/n]: ").strip().upper()
    
    if op!="N" and op!="S":
        espaco()
        print("Opção inválida!")
        print("Você digitou",cont,"valor(es)")
        print("Valor(es) digitado(s) em ordem decrescente:",sorted(lista, reverse=True))
        
        if 5 in lista:
            print("O número 5 está na lista!")
        else:
            print("O número 5 não está na lista!")
        
        break
    
    elif op=="N":
        espaco()
        print("Você digitou",cont,"valor(es)")
        print("Valor(es) digitado(s) em ordem decrescente:",sorted(lista, reverse=True))
        
        if 5 in lista:
            print("O número 5 está na lista!")
        else:
            print("O número 5 não está na lista!")
        
        break
