##1.	Ejercicio 2: Sistema de validación de comentarios
##Crea un programa que pida al usuario ingresar un comentario sobre un producto.
##•	Condición: Si el comentario contiene la palabra "malo", el programa debe imprimir: "Tu comentario no cumple con las normas, intenta de nuevo.".
3#•	Requisito: La validación debe ignorar si el usuario escribió "MALO", "malo" o "MaLo". Si el comentario es aceptable, el programa debe imprimir: "Comentario publicado con éxito.".
while True:
    frase=input("Ingrese comentario producto")
    frase= frase.lower()

    if "malo" in frase:
        print("Comentario inaceptable")
    else:
        print("Comentario guardado con exito")
        break