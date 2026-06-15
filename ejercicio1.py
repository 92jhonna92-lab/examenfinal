##bucle autentificacion
while True:
    palabra=input("Ingrese usuario: ")
    palabra=palabra.upper()
    print("En mayusculas", palabra)
    palabra=palabra.split()
    print("Validado", palabra)
    
    if "FIN" not in palabra:
        print("No contiene la palabra fin")
    else:
        print("Tiene la pabra fin")
        break
