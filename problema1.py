# ----Problema 1:----
# Escribir un programa que solicite su nombre de usuario por consola y después de que el usuario lo
# introduzca muestre por pantalla la cadena “¡Hola <nombre>!”, donde <nombre> es el nombre que el
# usuario haya introducido.

while True:
    nombre = input("Por favor, introduce tu nombre de usuario: ").strip() #elimina espacios en blanco al inicio/final.
    if nombre:  # Verifica que el campo no esté vacío
        break
    print("❌ Error: El nombre no puede estar vacío. Intenta nuevamente.")

print(f"¡Hola {nombre}!")
