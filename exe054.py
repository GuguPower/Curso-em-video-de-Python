from datetime import date

cont1 = 0
cont2 = 0

for i in range(7):
    n = int(input("Digite o ano que a pessoa nasceu: "))
    idade = date.today().year - n
    if idade>=18:
        cont1 = cont1 + 1
    else:
        cont2 = cont2 + 1

print("Pessoas maiores de idade:",cont1)
print("Pessoas menores de idade:",cont2)


