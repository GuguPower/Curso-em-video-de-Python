def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

lista_par = []
lista_impar = []
lista = []

while True:
    n = int(input("Digite um número: "))
    lista.append(n)
    
    if n%2==0:
        lista_par.append(n)
    else:
        lista_impar.append(n)

    op = input("Deseja continuar: [s/n]: ").strip().upper()

    if op!="N" and op!="S":
        espaco()
        print("Opção inválida!")
        print("Lista completa:",lista)
        print("Números pares digitados:",lista_par)
        print("Números ímpares digitados:",lista_impar)
        break
    
    elif op=="N":
        espaco()
        print("Lista completa:",lista)
        print("Números pares digitados:",lista_par)
        print("Números ímpares digitados:",lista_impar)
        break

