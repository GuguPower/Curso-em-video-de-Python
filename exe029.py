n = float(input("Digite a velocidade do carro: "))

if n>80:
    print("Velocidade acima do ideal, sujeito a multa de:",(n-80)*7.0,"R$")
else:
    print("Velocidade adequada, prossiga com cuidado.")