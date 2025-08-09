persona = {"nombre": "juan", "edad": 30, "ciudad": "madrid"}
print(persona)
print(persona["nombre"])

persona["edad"] = 31  # Cambia la edad
print(persona["edad"])

persona["profesion"] = "ingeniero"  # Añade una nueva clave-valor
print(persona)

del persona["ciudad"]  # Elimina la clave "ciudad"
print(persona)