from random import randint

tupla = ()

for i in range (5):
    n = randint(1,1000)
    tupla += (n,)

print("Números sorteados:",tupla)
print("Maior número:",max(tupla))
print("Menor número:",min(tupla))