from datetime import date

def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

dicionario = {}

dicionario["Nome"] = input("Digite o nome do funcionário: ")
dicionario["Ano de Nascimento"] = int(input(("Digite o ano de nascimento do funcionário: ")))
dicionario["Idade"] = date.today().year - dicionario["Ano de Nascimento"]

del dicionario["Ano de Nascimento"]

dicionario["Carteira de Trabalho"] = int(input(("Carteira de trabalho:(0 não tem): ")))

if dicionario["Carteira de Trabalho"]!=0:
   
   dicionario["Ano de Contratação"] = int(input(("Digite o ano de contratação: ")))
   dicionario["Salário"] = float(input(("Digite o salário do funcionário: ")))
   dicionario["Aposentadoria"] = 62 - dicionario["Idade"]

   espaco()

   for k, v in dicionario.items():
       print(f"- {k} = {v}")

else:
    espaco()
    for k, v in dicionario.items():
       print(f"- {k} = {v}")
