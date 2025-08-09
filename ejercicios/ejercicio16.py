numeros = input("Introduce una lista de números separados por espacios: ")

listaNumeros = list(map(int, numeros.split()))


suma = sum(listaNumeros)
promedio = suma / len(listaNumeros)

print("El promedio de los números es:", promedio)