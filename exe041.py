from datetime import date

ano = int(input("Digite o ano de nascimento: "))
idade = date.today().year - ano

if idade<=9:
    print("A idade é de",idade,"anos.")
    print("Categoria MIRIM.")

elif idade>9 and idade<=14:
    print("A idade é de",idade,"anos.")
    print("Categoria INFANTIL.")

elif idade>14 and idade<=19:
    print("A idade é de",idade,"anos.")
    print("Categoria JUNIOR.")

elif idade>19 and idade<=25:
    print("A idade é de",idade,"anos.")
    print("Categoria SÊNIOR.")

else:
    print("A idade é de",idade,"anos.")
    print("Categoria MASTER.")
    