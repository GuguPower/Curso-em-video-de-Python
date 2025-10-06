def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)

def area(a,l):
    print(f"A área de um terreno {l}x{a} é:",l*a)

titulo("Controle de Terrenos")

l = float(input("Digite a largura: "))
a = float(input("Digite a altura: "))

area(a,l)
