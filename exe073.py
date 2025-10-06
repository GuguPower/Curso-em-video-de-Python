def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

tupla = ("Atlético", "Flamengo", "Palmeiras", "Fortaleza", "Corinthians", "Bragantino", "Fluminense", "América", "Atlético-GO", "Santos", "Ceará", "Internacional", "São Paulo", "Athletico", "Cuiabá", "Juventude", "Grêmio", "Bahia", "Sport", "Chapecoense")

espaco()
print("Classificação:",tupla)

espaco()
print("Os cinco primeiros:",tupla[:5])

espaco()
print("Os quatro últimos:",tupla[16:])

espaco()
print("Times em ordem alfabética:",sorted(tuple(tupla)))

espaco()
elemento = "Chapecoense"
print("A chapecoense é:",tupla.index(elemento) + 1, "^")

espaco()