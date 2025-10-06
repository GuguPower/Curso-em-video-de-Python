x = input("Digite a cidade em que você nasceu: ")

g = x.strip()
n = g.split()[0]
d = n.upper()

print('SANTO' in d)