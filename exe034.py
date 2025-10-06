n = float(input("Digite o salário em R$: "))

if n<1250.0:
    print("O reajuste é de: {:.2f}".format((n*0.15)+n),"R$")
else:
    print("O reajuste é de: {:.2f}".format((n*0.10)+n),"R$")