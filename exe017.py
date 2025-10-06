import math

n = float(input("Digite o cateto oposto: "))
n2 = float(input("Digite o cateto adjascente: "))

formula = math.pow(n,2) + math.pow(n2,2)
resultado = math.sqrt(formula)

print("Hipotenusa:",resultado)