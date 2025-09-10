# ----Problema 4:----
# Escribir un programa que lea un entero positivo, N, introducido por el usuario y después muestre en
# pantalla la suma de todos los enteros desde 1 hasta N. La suma de los N primeros enteros positivos
# puede ser calculada de la siguiente forma: n(n+1)//2

#Función suma
def calcular_suma(n):
    return n * (n + 1) // 2

# Pedir el número hasta que sea válido
while True:
    try:
        N = int(input("Por favor, introduce un entero positivo N: "))
        if N > 0:
            break  # Sale del bucle si es válido
        else:
            print("❌ Debe ser un entero positivo. Intenta nuevamente.")
    except ValueError:
        print("❌ Debes ingresar un número entero. Intenta nuevamente.")

# Calcular y mostrar resultado
resultado = calcular_suma(N)
print(f"La suma de todos los enteros desde 1 hasta {N} es: {resultado}")