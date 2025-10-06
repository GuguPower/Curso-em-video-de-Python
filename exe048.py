lista = []
cont = 0

for i in range(501):
    if i%2!=0 and i%3==0:
        cont = cont + 1 
        lista.append(i)

print("A soma de todos os",cont,"números é de:",sum(lista))
