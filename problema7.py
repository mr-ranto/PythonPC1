# ----Problema 7:----
# Realiza un programa que lea dos números por teclado y permite elegir entre 3 opciones en un menú:
# - Mostrar una suma de los dos números
# - Mostrar una resta de los dos números (el primero menos el segundo)
# - Mostrar una multiplicación de los dos números
# - En caso de introducir una opción inválida, el programa informará de que no es correcta.

print("¡Bienvenido a mi programa!, por favor ingresar 2 números\n\t\t↓")

n1 = int(input("Primer número: "))
n2 = int(input("Segundo número: "))

while True:  # Bucle infinito hasta que elija salir

    #Muestra el menú
    print("\n[1]Mostrar una suma de los dos números\n[2]Mostrar una resta de los dos números\n[3]Mostrar una multiplicación de los dos números\n[4]Salir del programa")
    # Validar que la opción sea un número entero
    try:
        opcion = int(input("Por favor, introduzca una opción del menú: "))
    except ValueError:
        print("❌ Error: Debes ingresar un número entero.")
        continue  # Vuelve al inicio del bucle

    #Desarrollo del menú
    if opcion == 1:
        suma = n1 + n2
        print(f"\nLa suma de los números es: {suma}")
    elif opcion == 2:
        resta = n1 - n2
        print(f"\nLa resta de los números es: {resta}")
    elif opcion == 3:
        producto = n1 * n2
        print(f"\nEl producto de los números es: {producto}")
    elif opcion == 4:
        print("\nFinalizando programa")
        exit()
    else:
        print("\n❌ Error: El número ingresado no es válido, por favor ingrese un número entre 1 a 4")