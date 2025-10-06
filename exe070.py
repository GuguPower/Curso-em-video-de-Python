def titulo(texto, simbolo="=", largura=50):
    print(simbolo * largura)
    print(texto.center(largura))
    print(simbolo * largura)
    
def espaco(simbolo="=", largura=50):
    print(simbolo * largura)

titulo("LOJA SUPER BARATÃO!")

lista_nome = []
lista = []
cont = 0

n = input("Digite o nome do produto: ")
lista_nome.append(n)
p = float(input("Digite o preço do produto: "))
lista.append(p)

if p>1000:
    cont = cont + 1

op = input("Deseja continuar [S/N]: ").strip().upper()

if op!="S" and op!="N":
    print("OPÇÃO INVÁLIDA!")
else:
    while op=="S" and op!="N":
        n = input("Digite o nome do produto: ")
        lista_nome.append(n)
        p = float(input("Digite o preço do produto: "))
        lista.append(p)
        
        if p>1000:
            cont = cont + 1

        op = input("Deseja continuar [S/N]: ").strip().upper()
        if op!="S" and op!="N":
            print("OPÇÃO INVÁLIDA!")
            break
        
espaco()

menor = min(lista)
indice = lista.index(menor)

print("O total da compra foi: {:.2f}".format(sum(lista)),"R$")
print("Temos",cont,"produto(s) custando mais de 1000 R$")
print("O produto mais barato é a",lista_nome[indice],"que custa",min(lista),"R$")