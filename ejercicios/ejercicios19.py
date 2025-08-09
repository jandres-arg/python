# Solicitar datos al usuario
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))

# Crear diccionario con los datos
persona = {
    "nombre": nombre,
    "apellido": apellido,
    "edad": edad
}

# Mostrar mensaje usando f-string
print(f"\nHola, {persona['nombre']} {persona['apellido']}. Tienes {persona['edad']} años.")