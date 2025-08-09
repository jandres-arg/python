ciudades = [("Barcelona", 1620343), ("Madrid", 3223334), ("Valencia", 794288)]
print(f"ciudad: {ciudades[0][0]} y poblacion: {ciudades[0][1]}")

usuario = input("Ingrese su nombre y edad: ")
nombre, edad = usuario.split()
edad = int(edad)
print(f"Hola {nombre}, tienes {edad} años.")