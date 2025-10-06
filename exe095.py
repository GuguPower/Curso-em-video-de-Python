def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

lista_tudo = []

while True:
    dicionario = {}

    dicionario["Nome"] = input("Digite o nome do jogador: ").strip()
    
    n = int(input(f"Quantas partidas o {dicionario['Nome']} jogou? "))
    
    gols = []
    soma = 0

    for i in range(n):
        g = int(input(f"---> Quantos gols ele fez na partida {i+1}? "))
        gols.append(g)
        soma += g

    dicionario["Gols"] = gols
    dicionario["Total"] = soma
    
    lista_tudo.append(dicionario)
    
    while True:
        op = input("Deseja continuar? [S/N]: ").strip().upper()
        if op in ["S", "N"]:
            break
        print("Opção inválida, favor digite novamente!")
    
    espaco()
    
    if op == "N":
        break

espaco()
print("Dados dos jogadores:")
for i, jogador in enumerate(lista_tudo):
    print(f"Número: {i} | Nome: {jogador['Nome']}, Gols por partida: {jogador['Gols']}, Total de gols: {jogador['Total']}")

espaco()
while True:
    cod = int(input("Digite o número do jogador (999 para sair): "))
    if cod == 999:
        break
    if 0 <= cod < len(lista_tudo):
        jogador = lista_tudo[cod]
        print(f"Dados de {jogador['Nome']}:")
        print(f"---> Gols por partida: {jogador['Gols']}")
    else:
        print("Código inválido! Tente novamente.")
    espaco()






        


