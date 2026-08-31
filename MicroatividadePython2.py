def bubbleSort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]         
                array[j] = array[j + 1] 
                array[j + 1] = temp    

numeros = [64, 34, 25, 12, 22, 11, 90, 5, 33, 78, 1, 55, 42, 8, 19]

bubbleSort(numeros)

print("Array ordenado com Bubble Sort:")
print(numeros)
