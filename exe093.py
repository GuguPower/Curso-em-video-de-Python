def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

dicionairio = {}
gols = []
soma = 0

dicionairio["Nome do jogador"] = input("Digite o nome do jogador: ")
nome = dicionairio["Nome do jogador"]

n = int(input(f"Quantas partidas {nome} jogou: "))

for i in range(n):
    gol = int(input(f"Quantos gols ele fez na partida {i+1}: "))
    soma = gol + soma
    gols.append(gol)

dicionairio["Gols"] = gols
dicionairio["Total"] = soma

espaco()

print(dicionairio)

espaco()

for k, v in dicionairio.items():
    print(f"{k} = {v}")

espaco()

print("O jagador",nome,"jogou",n,"partidas.")
for i in range(n):
    print("->"," Na partida",i+1,"ele fez",gols[i],"gol(s)")