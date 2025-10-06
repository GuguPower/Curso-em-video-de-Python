x = input("Digite um número: ")
n = len(x)

if n==1:
    print("Unidade = ",x)
    print("Dezena = 0")
    print("Centena = 0")
    print("Milhar = 0")

if n==2:
    print("Unidade =",x[1])
    print("Dezena =",x[0])
    print("Centena = 0")
    print("Milhar = 0")

if n==3:
    print("Unidade =",x[2])
    print("Dezena =",x[1])
    print("Centena =",x[0])
    print("Milhar = 0") 

if n==4:
    print("Unidade =",x[3])
    print("Dezena =",x[2])
    print("Centena =",x[1])
    print("Milhar =",x[0]) 

if n>=5:
    print("Número não suportado")
