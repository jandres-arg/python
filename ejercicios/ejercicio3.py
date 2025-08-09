nombre = "andres"
print(nombre[0])  # Imprime la primera letra del nombre
print(nombre[-1])  # Imprime la última letra del nombre

palabra1 = input("Ingrese la primera palabra: ")
palabra2 = input("Ingrese la segunda palabra: ")
resultado = palabra1 + " - " + palabra2  # Concatenación de las dos palabras
print("las palabras con guion son: " + resultado)  # Imprime el resultado de la concatenación
print(f"{palabra1} - {palabra2}")  # Imprime las dos palabras concatenadas


nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
ini1 = nombre[0]
ini2 = apellido[0]
#iniciales = nombre[0] + "." + apellido[0] + "."
print(f"Hola {ini1} . {ini2}, bienvenido!")  # Imprime un saludo