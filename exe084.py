def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

lista_nome = []
lista_peso = []
cont = 0

while True:
    n = input("Digite o nome da pessoa: ")
    lista_nome.append(n)
    p = float(input("Digite o peso da pessoa: "))
    lista_peso.append(p)
    cont = cont + 1

    op = input("Deseja continuar? [s/n]: ").strip().upper()

    if op!="N" and op!="S":
        espaco()
        print("Opção inválida!")
        print("Você cadastrou",cont,"pessoas!")
        
        print("O maior peso é",max(lista_peso)," kg que pertencem a: ",end=", ")
        for i, v in enumerate(lista_peso):
            if v==max(lista_peso):
                print(lista_nome[i],end=", ")
        print()
        
        print("O menor peso é",min(lista_peso)," kg que pertencem a: ",end="")
        for i, v in enumerate(lista_peso):
            if v==min(lista_peso):
                print(lista_nome[i],end=", ")
        break
    
    elif op=="N":
        espaco()
        print("Você cadastrou",cont,"pessoas!")
        
        print("O maior peso é",max(lista_peso)," kg que pertencem a: ",end="")
        for i, v in enumerate(lista_peso):
            if v==max(lista_peso):
                print(lista_nome[i],end=", ")
        print()
        
        print("O menor peso é",min(lista_peso)," kg que pertencem a: ",end="")
        for i, v in enumerate(lista_peso):
            if v==min(lista_peso):
                print(lista_nome[i],end=", ")
        break
