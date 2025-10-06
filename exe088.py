from random import randint

def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)

def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

titulo("JOGA NA MEGA SENA")

matriz = []
g = 0

n = int(input("Quantos jogos você deseja sortear? "))
espaco()

for w in range(n):
    linha = []  
    while len(linha) < 6:
        dd = randint(1, 60) 
        if dd not in linha:  
            linha.append(dd)
    
    matriz.append(sorted(linha)) 

for linha in matriz:
    g += 1
    print(f"Jogo {g}: {linha}")





