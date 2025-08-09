personas = [("juan", 25, "M"),("pedro", 32, "M"),("maria", 28, "F"),("ana", 22, "F"),("lucia", 30, "F")]

print("Lista de amigos:", personas)
print("Primer amigo:", personas[0])
print("Último amigo:", personas[-1])
print(personas[1][0])  # Imprime el nombre del segundo amigo

personas[0] = ("alberto", 26, "M") # Cambia el primer amigo
print(personas)