# ----Problema 2:----
# En los Estados Unidos, se acostumbra dejar una propina a su mesero después de cenar en un
# restaurante, generalmente una cantidad igual al 15% o más del costo de su comida.
# Escriba un programa que pregunte al usuario cuánto fue su consumo en el restaurante y que
# porcentaje de propina desea dejar al mesero. Su programa debe devolver la cantidad de dinero a
# dejar como propina.

while True:
    try:
        consumo = float(input("Por favor, introduce el costo de tu comida en el restaurante: $"))
        if consumo < 0:
            print("❌ Error: El consumo no puede ser negativo.")
            continue
            
        propina_porcentaje = float(input("Por favor, introduce el porcentaje de propina (ej: 15 para 15%): "))
        if propina_porcentaje < 0:
            print("❌ Error: El porcentaje no puede ser negativo.")
            continue
            
        break
    except ValueError:
        print("❌ Error: Debes ingresar un número válido.")

propina = consumo * (propina_porcentaje / 100)
print(f"\nLa cantidad de dinero a dejar como propina es: ${propina:,.2f}")