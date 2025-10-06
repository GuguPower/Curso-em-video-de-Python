n = float(input("Digite o preço do produto: R$"))

desconto = (n*5)/100
des = n-desconto

print("O preço com desconto é: {:.2f}".format(des),"R$")