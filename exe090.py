def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

dicionario = {}

dicionario["Nome"] = input("Digite o nome do aluno: ")
dicionario["Nota"] = float(input("Digite a média do aluno: "))
espaco()

for k, v in dicionario.items():
    print(f"{k} = {v}")
    
if dicionario["Nota"]<3:
    print("O aluno foi reprovado!")
    
elif dicionario["Nota"]>=3 and dicionario["Nota"]<=5.9:
    print("O aluno está de recuperação!")
    
else:
    print("O aluno está Aprovado!")