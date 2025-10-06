x = input("Digite seu nome: ")
cont = len(x.split())

print("Seu primeiro nome é:",x.split()[0])
print("Seu último nome é:",x.split()[cont-1])