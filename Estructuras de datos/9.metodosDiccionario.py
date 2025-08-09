persona = {"nombre": "Juan", "edad": 30, "ciudad": "Madrid"}
print(persona.keys())    # Muestra todas las claves del diccionario
print(persona.values())  # Muestra todos los valores del diccionario
print(persona.items())   # Muestra todas las claves y valores como tuplas
print(persona.get("Nombre", "no encontrado"))  # Obtiene el valor asociado a la clave "nombre"
print(len(persona))