cadena = "la cadena \"contiene\" comillas dobles"
#la barra invertida indica que ignora el siguiente caracter
cadena = cadena.replace('"', '\\"')  # Escapa las comillas dobles
print(cadena)

cadena2 = 'la cadena \'contiene\' comillas simples'
#la barra invertida indica que ignora el siguiente caracter
print(cadena2)

cadena3 = "esta cadena tiene un \nsalto de línea"
print(cadena3)

cadena4 = "esta cadena tiene un \ttabulador"
print(cadena4)