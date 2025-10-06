casa = float(input("Digite o valor da casa: R$"))
salario = float(input("Digite o salário do comprador: R$"))
anos = float(input("Digite em quantos anos o comprador pretende pagar: "))

qtd = anos*12
presta = casa/qtd

if presta>(0.30*salario):
    print("O valor da prestação é de {:.2f}".format(presta),"R$, porém o empréstimo foi negado pois ultrapassa os trinta porcento!")
else:
    print("O valor da prestação é de {:.2f}".format(presta),"R$, com isso, o empréstimo foi concedido pois respeita a norma dos trinta porcento!")