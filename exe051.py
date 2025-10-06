lista = []

def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)

titulo("10 termos de uma PA!")

cont = 0

n = int(input("Primeiro termo: "))
lista.append(n)

r = int(input("Digite a razão: "))

for i in range (9):
    n = n+r
    lista.append(n)

print(lista)
