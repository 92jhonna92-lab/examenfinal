##Filtro seguridad
while True:
    contraseña=input("Ingresa una contraseña: ")
    contraseña=contraseña.split()
    if "12345" in contraseña:
        print("Contraseña insegura")
    else:
        print("Acceso concecido....")
        break