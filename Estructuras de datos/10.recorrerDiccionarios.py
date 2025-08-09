miDiccionario = {"nombre": "Juan", "edad": 30, "ciudad": "Madrid"}

for clave in miDiccionario.keys():
    print(clave)

for valor in miDiccionario.values():
    print(valor)

for clave, valor in miDiccionario.items():
    print(f"{clave}: {valor}")
    print(clave, valor)