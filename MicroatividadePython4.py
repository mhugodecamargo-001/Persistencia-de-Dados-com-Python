# Abre o arquivo e guarda o conteúdo na variável
arquivo = open("loremipsum.txt", "r")

# Imprime TODO o conteúdo do arquivo
conteudo = arquivo.read()
print("=== Conteúdo completo ===")
print(conteudo)

# Volta o ponteiro para o início do arquivo
arquivo.seek(0)

# Imprime apenas a PRIMEIRA linha
print("\n=== Primeira linha ===")
print(arquivo.readline(), end="")

# Volta o ponteiro para o início do arquivo
arquivo.seek(0)

# Imprime apenas os 3 PRIMEIROS caracteres
print("\n\n=== 3 primeiros caracteres ===")
print(arquivo.read(3))

arquivo.close()

# Agora usando a instrução "with"
with open("loremipsum.txt", "r") as arquivo2:
    conteudo2 = arquivo2.read()
    print("\n\n=== Conteúdo lido com 'with' ===")
    print(conteudo2)
