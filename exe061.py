cont = 0
lista = []

termo = int(input("Digite o primeiro termo: "))
lista.append(termo)
razao = int(input("Digite a razão: "))

while cont<=8:
    termo = termo + razao
    lista.append(termo)
    cont = cont + 1

print("Termos da PG:",lista)