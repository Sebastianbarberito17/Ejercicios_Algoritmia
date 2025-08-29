#Nombre: programa para determinar si un numero es negativo o positivo
# entrada:
# el numero ingresado por el usuario
# proceso de salida:
# Dependiendo del numero ingresado el if y el else determina el mensaje el usuario
#salida:
# El mensaje final que recibe el usuario, que puede ser tanto "el numero es positivo" como "el numero es negativo"

#Pide el numero al usuario
numero = float(input("ingrese un numero "))
#realiza una codicion
#dependiendo del numero ingresado el usuario recibe el mensaje 
if numero >= 0:
    print ("el numero es positivo")
else:
    print ("El numero es negativo")