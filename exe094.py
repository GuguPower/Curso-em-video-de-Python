def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

lista = []
cont = 0
soma = 0

while True:
    dicionario = {}
    dicionario["Nome"] = input("Nome: ").strip()
    
    while True:
        dicionario["Sexo"] = input("Sexo [F/M]: ").strip().upper()
        if dicionario["Sexo"]=="F" or dicionario["Sexo"]=="M":
            break
        else:
            print("Opção inválida, digite novamente!")
    
    dicionario["Idade"] = int(input("Digite sua idade: "))
    soma = dicionario["Idade"] + soma

    lista.append(dicionario)
    cont = cont + 1
    
    while True:
        op = input("Deseja continuar? [s/n]: ").strip().upper()
        if op!="S" and op!="N":
            print("Opção inválida, digite novamente!")
        else:
            break
    
    espaco()
    
    if op=="N":
        print("Quantidade de pessoas cadastradas:",cont)
        print("Média das idades:",soma/cont)
        print("Mulheres cadastradas:",end = " ")
        for p in lista:
            if p["Sexo"] == "F":
                print (p["Nome"],end = ", ")
        
        print()
        print("Pessoas acima da média de idade:")
        for g in lista:
            if g["Idade"] > (soma/cont):
                print("--->","Nome:",g["Nome"],",","Idade:",g["Idade"],",","Sexo:",g["Sexo"])
        break

        

    
    
        
    
    
    
