# Nombre: Programa para pedir la edad y nacionalidad de una persona
# Entrada: Edad y nacionalidad ingresadas por el usuario
# Proceso: Verifica si la persona puede votar según su edad y nacionalidad
# Salida: Mensaje indicando si puede o no votar

# Pide la edad del usuario
edad = float(input("Ingrese su edad: "))

# Pide la nacionalidad del usuario
nacionalidad = input("Ingrese su nacionalidad: ").strip().capitalize()

# Verifica si el usuario puede votar
# Puede votar si tiene 18 años o más y es colombiano
if edad >= 18 and nacionalidad == "Colombia":
    print("Usted puede votar")
else:
    print("Usted no puede votar")
