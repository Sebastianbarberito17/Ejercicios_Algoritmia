#Nombre: ingrese para obterner iniciales en mayusculas

#entradas:
#variable: funcion ,
#variable: funcion

#salidas
#   inincales: la primera letra de nombre y Apellido

#proceso: pide el nombre y el apellido de la persona, extrae la primera letra de el nimbre y el apellido.  imprimer en mayuscula las inciales 

# pedir nombre y apellido
nombre = input("ingresa tu nombre")
apellido = input("ingresa tu apellido")

#tomar la primera letra de cada uno y ponerla en mayuscula
inicales = nombre[0].upper() + apellido[0].upper()

# mostrar el resultado
print("tus iniciales son:", inicales) 