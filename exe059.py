def espaco(simbolo="=", largura=50):
    print(simbolo * largura)
    print(simbolo * largura)

n = int(input("Digite um número: "))
x = int(input("Digite um número: "))

print("[ 1 ] soma")
print("[ 2 ] subtração")
print("[ 3 ] multiplicação")
print("[ 4 ] divisão")
print("[ 5 ] sair do programa")
op = int(input(">>>>> Qual a sua opção: "))

while op!=5 and op>0 and op<5:
    if op==1:
        print("A soma entre eles é:",n+x)
    elif op==2:
        print("A subtração entre eles é:",n-x)
    elif op==3:
        print("A multiplicação entre eles é:",n*x)
    elif op==4:
        print("A divisão entre eles é:",n/x)
    
    espaco()
    op = int(input(">>>>> Qual a sua opção: "))

print("Fechando o programa...")
