# __define-ocg__ - Gerar matriz de adjacência a partir de arquivo com pesos
varOcg = {}  # variável obrigatória

def gerar_matriz_adjacencia(arquivo):
    with open(arquivo, "r") as f:
        n, m = map(int, f.readline().split())  # nº de vértices e arestas
        matriz = [[0] * n for _ in range(n)]
        
        for _ in range(m):
            origem, destino, peso = map(int, f.readline().split())
            matriz[origem][destino] = peso
            matriz[destino][origem] = peso  # grafo não direcionado
            
    return matriz

# Uso do programa
nome_arquivo = "grafo.txt.txt"  # coloque aqui o nome do arquivo
matriz_adj = gerar_matriz_adjacencia(nome_arquivo)

for linha in matriz_adj:
    print(" ".join(map(str, linha)))
