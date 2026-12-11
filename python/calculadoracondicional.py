print ("==============================================")
print("                MI CALCULADORA       ")
print ("===========================================")
while True :
    print ("")
    print("que operacion deseas hacer  hacer hoy ")
    print ("1. sumar")
    print ("2. restar")
    print ("3.multiplicar ")
    print ("4.division ")
    print ("5.potencia")
    print ("6.radiacion ")
    print ("7.salir")
    print ("-------------------------------------")

    opcion = input ("elige una opción ")

    if opcion == "1":
        num1 = input ("ingresa el primer numero ")
        num1 = int (num1)
        num2 = input ("ingresa el segundo numero")
        num  = int (num2)
        print ("el resultado de la suma es:  ", num1 + num2)
    elif opcion  == "2":
        num1 = input ("ingresa el primer numero " )
        num1 = input (num1)
        num2 = input ("ingresa el segundo numero")
        num2 = input (num2)
        print (" el resultado de la resta es:  ", num1 - num2 )
    elif opcion == "3":
        num1 = input ("ingresa el primer numero")
        num1 = input (num1)
        num2 = input ("ingresa el segundo numero")
        num2 = input (num2)
        print ("el resultado de la multiplicacion es:  ",num1*num2)
    elif opcion == "4":
        num1 = input ("ingresa el primer numero")
        num1 = input (num1)
        num2 = input ("ingresa el segundo numero ")
        num2 = input (num2 )
        print ("el resultado de la division es :  ",num1 /num2)
    elif opcion == "5":
        num1 = input ("ingresa el primer numero ")
        num1 = input (num1)
        num2 = input ("ingresa el segundo numero ")
        num2 = input (num2)
        print ("el resultado de la potencia es : ",num1**num2)
    elif opcion == "6":
        num1 = input ("ingresa el segundo numero ")
        num1 = input (num1)
        num2 = input ("ingresa el segundo numero ")
        num2 = input (num2)
        print ("el resultado de la potencia es :", num**(1/num2))
    else:
          print ("opcion incorrecta . intenta  nuevamente") 

          print("========================================")
          print("                    hasta pronto         ")
          print ("========================================")
         