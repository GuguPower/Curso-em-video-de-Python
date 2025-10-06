lista = []
termo = int(input("Digite o primeiro termo: "))
lista.append(termo)
razao = int(input("Digite a razão: "))

cont = 1  

while cont < 10:  
    termo += razao
    lista.append(termo)
    cont += 1

while True:
    op = int(input("Quantos números mais você quer ver? (Digite 0 para sair): "))

    if op == 0:
        break  

    for _ in range(op):  
        termo += razao
        lista.append(termo)

print("Termos da progressão:", lista)



