print ("==============================================")
print("                MI CALCULADORA       ")
print ("===========================================")
while true :
    print ("")
    print("que operacion deseas hacer  hacer hoy ")
    print ("1. sumar")
    print ("2. restar")
    print ("3.multiplicar ")
    print ("4.division ")
    print ("5.potencia")
    print ("salir")
    print ("-------------------------------------")

    opción = input ("elige una opción ")

    if opcion == "1":
        num1 = input ("ingresa el primer numero ")
        num1 = int (num1)
        num2 = input ("ingresa el segundo numero")
        num  = int (num2)
        print ("el resultado de la suma es:", num1 + num2)
    elif opcion == "1":
        num1 = input ("ingresa el primer  numero ")
