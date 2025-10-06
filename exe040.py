lista = []

for i in range(2):
    n = float(input("Digite um número: "))
    lista.append(n)

soma = sum(lista)

if (soma/2)<5.0:
    print("A média foi de",soma/2,"pontos, com isso, o aluno foi REPROVADO!")
elif (soma/2)>5.0 and (soma/2)<6.9:
    print("A média foi de",soma/2,"pontos, com isso, o aluno está de RECUPERAÇÃO!")
elif (soma/2)>6.9:
    print("A média foi de",soma/2,"pontos, com isso, o aluno foi APROVADO!")