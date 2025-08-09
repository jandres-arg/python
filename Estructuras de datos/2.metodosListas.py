frutas = ["banana", "manzana", "pera", "naranja"]
frutas.append("kiwi")
print(f"Lista de frutas: {frutas}")

frutas.insert(2, "sandía")
print(f"Lista de frutas después de insertar sandía: {frutas}")

frutas.remove("pera")
print(f"Lista de frutas después de eliminar pera: {frutas}")

print(len(frutas))  # Imprime la cantidad de frutas en la lista

del frutas[1]  # Elimina la fruta en la posición 1
print(f"Lista de frutas después de eliminar la fruta en la posición 1: {frutas}")

numeros = [1, 2, 3, 4, 5]
print(numeros)
print(sorted(numeros))  # Imprime los números ordenados
print(sorted(numeros, reverse=True))  # Imprime los números ordenados en orden inverso
numeros.sort(reverse=True)  # Ordena la lista de números en orden inverso
print(numeros)