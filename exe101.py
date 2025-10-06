from datetime import date

def cal(ano):
    if date.today().year - ano < 17:
        print("Com",date.today().year - ano,"ano(s), não vota!")
    elif date.today().year - ano == 17 or date.today().year - ano >= 70:
        print("Com",date.today().year - ano,"ano(s), o voto não é obrigatório!")
    else:
        print("Com",date.today().year - ano,"ano(s), é obrigatório votar!")

ano = int(input("Digite seu ano de nascimento: "))
cal(ano)
