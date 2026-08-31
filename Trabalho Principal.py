import time

# Lê o arquivo e separa as palavras
palavras = list()
with open("loremipsum.txt", "r") as arquivo:
    for linha in arquivo:
        palavras.extend(linha.split())  # adiciona todas as palavras da linha

# Ordena com o método nativo (mais rápido)
inicio = time.time()
palavras.sort()
fim = time.time()
print(f"Tempo de ordenação (sort nativo): {fim - inicio:.6f} segundos")
print(f"Total de palavras ordenadas: {len(palavras)}")

# Grava as palavras ordenadas em um novo arquivo
with open("palavras_ordenadas.txt", "w") as saida:
    for palavra in palavras:
        saida.write(palavra + "\n")

print("Arquivo 'palavras_ordenadas.txt' criado com sucesso!")
