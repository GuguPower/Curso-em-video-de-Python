def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)

titulo("LOJA GUGUZÃO, meu pau na sua mão!")

x = float(input("Digite o valor da compra: "))

print("FORMAS DE PAGAMENTO")
print("[ 1 ] à vista dinheiro/cheque")
print("[ 2 ] à vista cartão")
print("[ 3 ] 2x no cartão")
print("[ 4 ] 3x ou mais no cartão")
op = int(input("Digite sua opção: "))

if op==1:
    print("O preço agora é de {:.2f}".format(x-(x*0.10)),"R$")

elif op==2:
    print("O preço agora é de {:.2f}".format(x-(x*0.5)),"R$")

elif op==3:
    print("O preço de {:.2f}".format(x),"R$, permanece normal.")
    print("As parcelas vão ser de {:.2f}".format(x/2),"R$")

elif op==4:
    g = int(input("Quantas parcelas vão ser: "))
    print("O preço agora é de {:.2f}".format(x+(x*0.20)),"R$")
    print("As parcelas vão ser de {:.2f}".format((x+(x*0.20))/g),"R$")

else:
    print("Opção não existente!")