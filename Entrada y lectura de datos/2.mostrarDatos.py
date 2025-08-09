nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))

print(nombre)
print(edad)
print("Hola", nombre, "! Tienes", edad, "años.")
print("hola " + nombre + "! Tienes " + str(edad) + " años.")  # Concatenación de cadenas y conversión de edad a cadena
print("hola  {} tienes {}".format(nombre, edad))  # Usando el método format para formatear la cadena
print(f"hola {nombre} tienes {edad}")  # Usando f-strings para formatear la cadena


#EJERCICIO

altura = 1.75  # Altura en metros
peso = 70.0    # Peso en kilogramos
imc = peso / (altura ** 2)  # Cálculo del IMC
print(f"Tu IMC es: {imc:.2f}")  # Imprime el IMC con dos decimales
a = 1 
b = 2 
c = 3
producto = a * b * c
print(f"El producto de {a}, {b} y {c} es: {producto}")
print(f"resultado {a} + {b} / {c} = {a + b / c}") 
print(f"el promedio es: {a + b + c / 3}")
