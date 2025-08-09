texto = "hola, mundo en python"

print(texto)  

print(texto[0])  # Imprime el primer carácter
print(texto[4])  # Imprime el segundo carácter
print(texto[-1])  # Imprime el último carácter
print(texto[-2])  # Imprime el penúltimo carácter
print(texto[0:4])  # Imprime los primeros cuatro caracteres
print(texto[5:])  # Imprime desde el sexto carácter hasta el final
print(texto[0:4:2])  # Imprime los caracteres del índice 0 al 4, saltando de 2 en 2
print(texto[0:4:1])  # Imprime los caracteres del índice 0 al 4, sin saltos
print(texto[0:4:3])  # Imprime los caracteres del índice 0 al 4, saltando de 3 en 3
print(texto[0:4:-1])  # No imprime nada, ya que el paso es negativo
print(texto[0:4:-2])  # No imprime nada, ya que el paso es negativo
print(texto[0:4:0])  # No imprime nada, ya que el paso es cero
print(texto[0:4:5])  # Imprime el primer carácter, ya que el paso es mayor que el rango
print(texto[0:4:6])  # Imprime el primer carácter, ya que el paso es mayor que el rangos