#asigna valores a tres variables diferentes (una cadena, un entero y un flotante) e imprimelas

cadena = "Hola, Python"
entero = 42
flotante = 3.14

print("cadena: ", cadena)
print("numero entero: ", entero)
print("numero flotante: ", flotante)


numeros = input("ingrese numeros separados por coma: ")

listaNumeros = tuple(int(num)for num in numeros.split(","))

suma = sum(listaNumeros)
producto = 1
for num in listaNumeros:
    producto *= num

print(f"suma de numeros: {suma}")
print(f"producto de numeros: {producto}") 