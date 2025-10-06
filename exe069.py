def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)

cont_18 = 0
cont_h = 0
cont_m20 = 0

titulo("CADASTRE UMA PESSOA! ")

i = int(input("Digite a idade: "))
sexo = input("Digite o sexo [M/F]: ").strip().upper()
if sexo!="M" and sexo!="F":
    print("OPÇÃO INVÁLIDA!")
else:
    if i>=18:
        cont_18 = cont_18 + 1
    if sexo=="M":
        cont_h = cont_h + 1
    if sexo=="F" and i<20:
        cont_m20 = cont_m20 + 1
    espaco()

    op = input("Quer continuar [S/N]: ").strip().upper()

    if op=="S" or op=="N":
        while op=="S" and op!="N":
            espaco()
            i = int(input("Digite a idade: "))
            sexo = input("Digite o sexo [M/F]: ").strip().upper()

            if sexo!="M" and sexo!="F":
                print("OPÇÃO INVÁLIDA!")
            else:
                if i>=18:
                    cont_18 = cont_18 + 1
                if sexo=="M":
                    cont_h = cont_h + 1
                if sexo=="F" and i<20:
                    cont_m20 = cont_m20 + 1
                espaco()
        
            op = input("Quer continuar [S/N]: ").strip().upper()
        
            if op!="S" and op!="N":
                print("OPÇÃO INVÁLIDA!")
                break
    else:
        print("OPÇÃO INVÁLIDA!")

espaco()
print("Total de pessoas com mais de 18 anos:",cont_18)
print("Total de homens cadastrados:",cont_h)
print("Total de mulheres com menos de 20 anos:",cont_m20)