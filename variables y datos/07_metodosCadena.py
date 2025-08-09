texto = "   -Hola, Mundo!-  "

print(texto.lower()) #convierte el texto en minuscula
print(texto.upper()) #convierte el texto en mayuscula
print(texto.title()) #convierte la primera letra de cada palabra en mayuscula
print(texto.strip()) #elimina los espacios al principio y al final
print(texto.strip("-")) #elimina los guiones al principio y al final
print(texto.lstrip()) #elimina los espacios al principio
print(texto.rstrip()) #elimina los espacios al final
print(texto.split(",")) #divide el texto en una lista, usando la coma como separador
print(texto.split()) #divide el texto en una lista, usando los espacios como separador
print(texto.startswith("   Hola")) #verifica si el texto empieza con "   Hola
print(texto.endswith("Mundo!   ")) #verifica si el texto termina con "Mundo!   "
print(texto.find("Mundo")) #busca la palabra "Mundo" y devuelve su posición
print(len(texto))  # Imprime la longitud de la cadena
print(texto.replace("Hola", "Adiós"))  # Reemplaza "Hola"