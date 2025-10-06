n = int(input("Quantos dias o carro foi alugado: "))
n2 = float(input("Quantos km o carro rodou: "))

dia = n*60
km = n2*0.15
total = dia+km

print("Total a se pagar: R$ {:.2f}".format(total))