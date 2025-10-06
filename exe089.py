def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

lista_nome = []
lista_nota = []
lista_soma = []
lista_mostrar =[]
g = 0

while True:
    n = input("Digite o nome do aluno: ")
    lista_nome.append(n)
    g = g + 1
    
    notas = []
    for i in range(2):
        nota = float(input(f"Digite a nota {i+1} do aluno: "))
        lista_nota.append(nota)
        notas.append(nota)
    
    lista_soma.append(sum(lista_nota))
    lista_mostrar.append(notas)
    lista_nota = []

    op = input("Deseja continuar? [s/n]: ").strip().upper()

    if op!="N" and op!="S":
        espaco()
        print("OPÇÃO INVÁLIDA!")
        for w in range(g):
            print("O aluno",w,"que é",lista_nome[w],"possui a média de:",lista_soma[w]/2)
        break
    
    if op =="N":
        espaco()
        for w in range(g):
            print("O aluno",w,"que é",lista_nome[w],"possui a média de:",lista_soma[w]/2)
        break

espaco()

while True:
    mostrar = int(input("Digite o número do aluno para ver as notas: "))
    if mostrar<g:
        print("As notas do aluno",mostrar,"que é",lista_nome[mostrar],"são: ",lista_mostrar[mostrar])
    else:
        print("Não possui aluno com essa numeração!")
        break
    espaco()