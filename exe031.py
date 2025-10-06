n = float(input("Digite a distância em km: "))

if n<=200:
    print("Preço da passagem: {:.2f}".format(n*0.50),"R$")
else:
    print("Preço da passagem: {:.2f}".format(n*0.45),"R$")