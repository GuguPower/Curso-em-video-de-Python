a = float(input("Digite o primeiro segmento: "))
b = float(input("Digite o segundo segmento: "))
c = float(input("Digite o terceiro segmento: "))

if (a+b)>c:
    if a==b==c:
        print("O triângulo é EQUILÁTERO!")
    elif a==b or a==c or b==c:
        print("O triângulo é ISÓSCELES!")
    elif a!=b and a!=c and b!=c: 
        print("O triângulo é ESCALENO!")
else:
    print("Os tres segmentos não podem formar um triângulo!")