# ----Problema 10:----
# Escriba un programa que pida los coeficientes de una ecuación de segundo grado (a x² + b x + c = 0) y escriba la solución.
# Se recuerda que una ecuación de segundo grado puede no tener solución, tener una solución
# única, tener dos soluciones o que todos los números sean solución.
# Su programa debe indicar:
# ● En caso la ecuación cuadrática tenga solución real, su programa debe brindar la solución
# ● En caso su ecuación no tenga solución real, su programa debe brindar un mensaje que
# diga "Ecuación no presenta solución real"

#Este sí estuvo medio dijuicil

# Pedir coeficientes
print("Si entendemos por ecuación cuadrática a x² + b x + c = 0")
a = float(input("Ingrese el coeficiente a (de x²): "))
b = float(input("Ingrese el coeficiente b (de x): "))
c = float(input("Ingrese el coeficiente c (independiente): "))

# Caso 1: Ecuación cuadrática (a ≠ 0)
if a != 0:
    discriminante = b**2 - 4*a*c
    
    if discriminante < 0:
        print("Esta ecuación no presenta solución real :(")
    elif discriminante == 0:
        x = -b / (2*a)
        print(f"Tiene una solución única: x = {x}")
    else:
        x1 = (-b + discriminante**0.5) / (2*a)
        x2 = (-b - discriminante**0.5) / (2*a)
        print(f"Tiene dos soluciones: x1 = {x1}, x2 = {x2}")

# Caso 2: Ecuación lineal (a = 0, b ≠ 0)
elif b != 0:
    x = -c / b
    print(f"Tiene una solución única: x = {x}")

# Caso 3: Ecuación degenerada (a = 0, b = 0)
else:
    if c == 0:
        print("Todos los números son solución")
    else:
        print("Ecuación no presenta solución real")