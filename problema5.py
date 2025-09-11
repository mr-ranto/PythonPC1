# ----Problema 5:----
# Escribir un programa que solicite al usuario que ingrese cuántos shows musicales ha visto en el
# último año y almacene ese número en una variable. A continuación, mostrar en pantalla un valor de
# verdad (True o False - tipo de datos booleanos) que indique si el usuario ha visto más de 3 shows.

while True:
    try:
        nro_show = int(input("Por favor, ingrese el número de shows musicales que ha visto este año: "))
        if nro_show >= 0:  # No puede ser negativo
            break
        else:
            print("❌ El número de shows no puede ser negativo. Intenta nuevamente.")
    except ValueError:
        print("❌ Error: Debes ingresar un número entero válido.")

# Valor de verdad (True si ha visto más de 3 shows)
mas_de_tres = nro_show > 3
print(f"\n¿Has visto más de 3 shows? {mas_de_tres}")

# Mensaje adicional
if nro_show <= 3:
    print(f"Solo has visto {nro_show} show(s) este año 🥱")
else:
    print(f"¡Impresionante! Has visto {nro_show} shows este año 🤩")