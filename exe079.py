lista = []

while True:
    n = int(input("Digite um número: "))
    
    if n not in lista:
        lista.append(n)
        print("Número adicionado com sucesso!")
        op = input("Deseja continuar? [s/n]: ").strip().upper()
        
        if op!="N" and op!="S":
            print("Opção inválida!")
            print("Valores digitados:",lista)
            break
        elif op=="N":
            print("Valores digitados:",lista)
            break
    
    else:
        print("Número repetido, não irei adicionar!")
        op = input("Deseja continuar? [s/n]: ").strip().upper()
        if op!="N" and op!="S":
            print("Opção inválida!")
            print("Valores digitados:",lista)
            break
        elif op=="N":
            print("Valores digitados:",lista)
            break
    
    
    
