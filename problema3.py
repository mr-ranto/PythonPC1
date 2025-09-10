# ----Problema 3:----
# Una juguetería tiene mucho éxito en dos de sus productos: payasos y muñecas. Suele hacer venta
# por correo y la empresa de logística les cobra por peso de cada paquete así que deben calcular el
# peso de los payasos y muñecas que saldrán en cada paquete a demanda. Cada payaso pesa 112 g y
# cada muñeca 75 g. Escribir un programa que lea el número de payasos y muñecas vendidos en el
# último pedido y calcule el peso total del paquete que será enviado.

# Constantes
PESO_PAYASO = 112
PESO_MUÑECA = 75

while True:
    try:
        payasos = int(input("Número de payasos vendidos: "))
        muñecas = int(input("Número de muñecas vendidas: "))
        
        if payasos < 0 or muñecas < 0:
            print("❌ Error: No puedes tener cantidades negativas.")
            continue
            
        break
    except ValueError:
        print("❌ Error: Debes ingresar números enteros.")

peso_total = (payasos * PESO_PAYASO) + (muñecas * PESO_MUÑECA)
print(f"\nEl peso total del paquete es: {peso_total} gramos")