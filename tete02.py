arq = open("grafo.txt.txt","r")
listaLin = arq.readlines()

numVertice, numArestas = listaLin[0].split(" ")

numVertice = int(numVertice)
numArestas = int(numArestas)

mat = [[0 for _ in range(6)] for _ in range(6)]

for i in range(1,10):
    v1,v2,p = map(int, listaLin[i].strip().split()) 
    mat[v1][v2] = p
    mat[v2][v1] = p

for linha in mat:
    print(linha)
    