n = input("Digite algo: ")

print("Tipo da variável:",type(n))
print("É numérico:",n.isnumeric())
print("É alfabético:",n.isalpha())
print("É alfanumérico:",n.isalnum())
print("Só possui letras maiúsculas:",n.isupper())
print("Só possui letras minúsculas:",n.islower())