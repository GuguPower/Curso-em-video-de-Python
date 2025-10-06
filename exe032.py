from datetime import date

n = int(input("Digite o ano, ou 0 para o ano atual: "))
ano = str(n)
ler = len(ano)

if n == 0:
    n = date.today().year

if ano[ler-1] and ano[ler-2]=="0":
    if n%400==0:
        print("O ano é bissexto!")
    else:
        print("O ano não é bissexto!")

else:
    if n%4==0:
        print("O ano é bissexto!")
    else:
        print("O ano não é bissexto")



