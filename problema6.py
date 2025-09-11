# ----Problema 6:----
# Escribir un programa para una empresa que tiene salas de juegos para todas las edades y quiere
# calcular de forma automática el precio que debe cobrar a sus clientes por entrar. El programa debe
# preguntar al usuario la edad del cliente y mostrar el precio de la entrada. Si el cliente es menor de 4
# años puede entrar gratis, si tiene entre 4 y 18 años debe pagar $5 y si es mayor de 18 años, S10.

while True:
    try:
        edad = int(input("Por favor, ingrese su edad: "))
        if edad >= 0:  # No puede ser negativo
            break
        else:
            print("❌ La edad no puede ser negativa. Intenta nuevamente.")
    except ValueError:
        print("❌ Error: Debes ingresar un número entero válido.")

# Determinar precio según edad
if edad < 4:
    precio = 0
    mensaje = "¡Bienvenido amigüito! La entrada para ti es gratis 🆓"
elif 4 <= edad < 18:
    precio = 5
    mensaje = f"¡Bienvenido! El coste de tu entrada es ${precio}.00 💰"
else:
    precio = 10
    mensaje = f"¡Bienvenido! El coste de tu entrada es ${precio}.00 💵"

print(mensaje)