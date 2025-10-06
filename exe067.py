def espaco(simbolo="=", largura=50):
    print(simbolo * largura)
    print(simbolo * largura)

n = int(input("Digite um número: "))

if n>0:
    for i in range(1,11):
        print(n,"x",i,"=",n*i)
    espaco()
    
    while n>0:
        n = int(input("Digite um número: "))

        if n<0:
            print("PROGRAMA ENCERRADO!")
            espaco()
            break
        else:
            for i in range(1,11):
                print(n,"x",i,"=",n*i)
            
            espaco()
else:
    print("PROGRAMA ENCERRADO!")

    
