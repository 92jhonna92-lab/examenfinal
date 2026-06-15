while True:
    frase=input("Ingrese una frase: ")
    if "triste" in frase:
        frase=frase.replace("triste","feliz")
        print("Cambio: ",frase)
    else:
        frase=frase.upper()
        print("En mayusculas", frase)
