from time import sleep

def espaco():
    simbolo = "="
    qtnd = 50
    print(simbolo*qtnd)

def contagem_1():
    for i in range(1,11):
        print(i,end = " ",flush = True)
        sleep(1)

def contagem_2():
    for i in range(10,1,-2):
        print(i,end = " ",flush = True)
        sleep(1)

def contagem_usuario(ini, fim, pas):
    if pas == 0:
        pas = 1 if ini < fim else -1  

    if (ini < fim and pas < 0) or (ini > fim and pas > 0):
        pas = -pas

    if ini < fim:
        fim += 1
    else:
        fim -= 1

    for i in range(ini, fim, pas):
        print(i, end=" ", flush=True)
        sleep(1)
    print()

contagem_1()
print()
espaco()
contagem_2()
print()
espaco()

print("Agora é sua vez de personalizar a contagem!")
ini = int(input("Inicio: "))
fim = int(input("Fim: "))
pas = int(input("Passo: "))
espaco()
contagem_usuario(ini,fim,pas)