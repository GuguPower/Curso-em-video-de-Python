def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)

soma = 0
cont = 0
lista_nome = []
lista_idade = []

for i in range(4):
    titulo(f"Pessoa número {i+1}:")
    
    nome = input("Digite o nome da pessoa: ")
    idade = int(input("Digite a idade da pessoa: "))
    sexo = input("Digite o sexo da pessoa [f/m]: ")

    if sexo=="m":
        lista_nome.append(nome)
        lista_idade.append(idade)

    soma = idade + soma

    if sexo=="f" or sexo=="m":
        if sexo=="f" and idade<20:
            cont = cont + 1
    else:
        print("OPÇÃO INVÁLIDA!")
        break

if lista_idade:
    maior_idade = max(lista_idade)
    maior_nome = lista_nome[lista_idade.index(maior_idade)]
    print(f"O homem mais velho é {maior_nome} com {maior_idade} anos")
else:
    print("Nenhum homem foi cadastrado.")

print("Média das idades:",soma/4)
print("Ao todo são",cont,"mulheres com menos de 20 anos")



