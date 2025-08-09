nombre = "andres"
print(nombre)

nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
print("Hola " , nombre , "! Tienes " , edad , " años.")

a = input("ingrese un numero: ")
b = input("ingrese otro numero: ")
print("La suma de los numeros es: ", int(a) + int(b))  #convierte los inputs a enteros para poder sumarlos
print("La resta de los numeros es: ", int(a) - int(b))  #convierte los inputs a enteros para poder restarlos
print(a >= b)  #compara si a es mayor o igual que b