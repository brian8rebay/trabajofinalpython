import random
import string

while True:

    print("\n==============================")
    print("GENERADOR DE CONTRASEÑAS")
    print("==============================")
    print("1 - solo letras")
    print("2 - solo numeros")   
    print("3 - letras y numeros")
    print("4 - letras, numeros y simbolos")
    print("5 - salir")

    opcion = input("seleccione una opcion:")

    if opcion in ["1", "2", "3", "4"]:

       cantidad = int(input("¿cuantos caracteres tendra la contraseña?:"))

       if opcion == "1":
          caracteres = string.ascii_letters

       elif opcion == "2":
            caracteres = string.digits

       elif opcion == "3":
            caracteres = string.ascii_letters + string.digits

       elif opcion == "4":
            caracteres = string.ascii_letters + string.digits + string.punctuation

       contraseña = ""

       for i in range(cantidad):            
          contraseña += random.choice(caracteres)

       print("\n==============================")
       print("CONTRASEÑA GENERADA")   
       print("==============================")
       print(contraseña)

       otra = input("\n¿desea generar otra contraseña?(S/N):")

       if otra.upper() != "S":
          print("gracias por utilizar el programa.")
          break

    elif opcion == "5":
         print("gracias por utilizar el programa.")
         break

    else:
         print("opcion incorrecta. intente nuevamente.")      