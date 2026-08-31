def selectionSort(array):
    n = len(array)
    # Primeiro laço: percorre o array
    for i in range(n):
        menor = i  # variável que guarda a posição do menor elemento
        # Segundo laço: procura o menor elemento a partir de i+1
        for j in range(i + 1, n):
            # Se encontrar um elemento menor, atualiza a posição
            if array[menor] > array[j]:
                menor = j
        # Troca o elemento da posição i pelo menor encontrado
        temp = array[i]
        array[i] = array[menor]
        array[menor] = temp

# Array de 15 números inteiros, sem ordenação
numeros = [29, 10, 14, 37, 13, 8, 5, 22, 40, 3, 17, 28, 1, 6, 19]

selectionSort(numeros)

print("Array ordenado com Selection Sort:")
print(numeros)
