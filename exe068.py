from random import randint
cont = 0

n = int(input("Digite um número: "))
comp = randint(1,10)
soma = n + comp
op = input("Digite sua opção [P/I]: ")

if op!="P" and op!="I":
    print("OPÇÃO INVÁLIDA!") 
else:
    if(soma%2==0):
        if op=="P":
            print("Você ganhou! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
        else:
            print("Você perdeu! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
            cont = cont + 1
    else:
        if(op=="I"):
            print("Você ganhou! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
        else:
            print("Você perdeu! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
            cont = cont + 1
    
    while cont==0:
        n = int(input("Digite um número: "))
        comp = randint(1,10)
        soma = n + comp
        op = input("Digite sua opção [P/I]: ")

        if op!="P" and op!="I":
            print("OPÇÃO INVÁLIDA!")
            break
        else:
            if(soma%2==0):
                if op=="P":
                    print("Você ganhou! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
                else:
                    print("Você perdeu! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
                    cont = cont + 1
                    break
            else:
                if(op=="I"):
                    print("Você ganhou! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
                else:
                    print("Você perdeu! O computador jogou",comp,",com isso a soma de",n,"+",comp,"é igual a:",soma)
                    cont = cont + 1
                    break



