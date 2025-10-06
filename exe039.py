from datetime import date

x = int(input("Digite seu ano de nascimento: "))
idade = date.today().year - x

if idade==18:
    print("Quem nasceu em",x,"tem",idade,"anos em",date.today().year)
    print("Ano perfeito para o alistamento!")
elif idade<18:
    print("Quem nasceu em",x,"tem",idade,"anos em",date.today().year)
    print("Faltam",18-idade,"ano(s) para o alistamento.")
    print("Seu alistamento vai ser em:",date.today().year + (18-idade))
elif idade>18:
    print("Quem nasceu em",x,"tem",idade,"anos em",date.today().year)
    print("Você já se alistou faz",idade-18,"anos")
    print("Seu alistamento foi em",date.today().year - (idade - 18))
    
