tupla = ()
cont_9 = 0
cont_par = 0
elemento = 3

for i in range (4):
    n = int(input("Digite um número: "))
    tupla += (n,)
    
    if n%2==0:
        cont_par = cont_par + 1
    
    if n==9:
        cont_9 = cont_9 + 1

print("Valores digitados:",tupla)
print("O valor 9 foi digitado",cont_9,"vez(es)")
print("Foram digitados",cont_par,"valor(es) par(es)")
print("O valor 3 está na posição",tupla.index(elemento)+1)