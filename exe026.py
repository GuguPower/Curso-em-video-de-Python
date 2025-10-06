x = input("Digite uma frase: ")
cont = 0
ler = len(x)

esp = x.strip()
conv = esp.upper()
cont = conv.count("A")

print("Quantidade de A:",cont)
print("Posição que aparece o primeiro A:",conv.find("A"))
print("Posição que aparece o último A:",conv.rfind("A"))



