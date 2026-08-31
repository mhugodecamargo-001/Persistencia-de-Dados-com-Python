
numeros = [34, 7, 23, 32, 5, 62, 12, 1, 45, 18, 9, 27, 50, 3, 41]

numeros.sort()
print("Array ordenado de forma crescente:")
print(numeros)

numeros.sort(key=None, reverse=True)
print("\nArray ordenado de forma decrescente:")
print(numeros)

nomes = ["Carlos", "Ana", "Pedro", "Beatriz", "Joao", "Maria",
         "Lucas", "Fernanda", "Rafael", "Juliana", "Marcos",
         "Camila", "Eduardo", "Bruna", "Gabriel"]

nomes.sort()
print("\nArray de strings ordenado (crescente):")
print(nomes)

nomes.sort(key=None, reverse=True)
print("\nArray de strings ordenado (decrescente):")
print(nomes)
