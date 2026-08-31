# Abre (cria) o arquivo texto.txt em modo de escrita
arquivo = open("texto.txt", "w")

# Cria uma lista vazia
texto = list()

# Adiciona frases à lista usando append
texto.append("Primeira frase do arquivo de texto.")
texto.append("Segunda frase: aprendendo Python na prática.")
texto.append("Terceira frase: escrevendo dados em arquivos.")

# Escreve o conteúdo da lista no arquivo
for frase in texto:
    arquivo.write(frase + "\n")

arquivo.close()

print("Arquivo 'texto.txt' criado com sucesso!")
