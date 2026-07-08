import random

tickets = {}

while True:
   print("\n===== SISTEMA DE TICKETS =====")
   print("1 - crear tickets")
   print("2 - leer tickets")
   print("3 - salir")

   opcion = input("selecione una opcion:")
   if opcion == "1":
      nombre = input("nombre:")
      sector = input("sector:")
      problema = input("problema:")

      numero = random.randint(1000, 9999)

      tickets[numero] = {
         "nombre": nombre,
         "sector": sector,
         "problema": problema
      }

      print("\n===== TICKET CREADO =====")
      print("numero:", numero)
      print("nombre:", nombre)
      print("sector:", sector)
      print("problema:", problema)
      print("¡recorda el numero del ticket!") 