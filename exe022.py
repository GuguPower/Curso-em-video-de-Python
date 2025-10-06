x = input("Digite seu nome: ")
print("Analisando seu nome...")

print("Seu nome em maiúsculo:",x.upper())
print("Seu nome em minúsculo:",x.lower())
print("Caracteres que seu nome possui:",len(x))

n = x.split()[0]

print("Seu primero nome é",n,"e posuui",len(n),"letras")

