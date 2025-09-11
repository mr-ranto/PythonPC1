# ----Problema 8:----
# Supongamos que estás en un país donde se acostumbra desayunar entre las 7:00 y las 8:00, almorzar
# entre las 12:00 y las 13:00 y cenar entre las 18:00 y las 19:00.
# Implemente un programa que solicite al usuario una hora y le indique si es la hora del desayuno, la
# hora del almuerzo o la hora de la cena. Si no es hora de comer, no envíes nada.
# Suponga que la entrada del usuario se formatea en formato de 24 horas como #:## o ##:##. Y
# suponga que el rango de tiempo de cada comida es inclusivo. Por ejemplo, ya sean las 7:00, las 7:01,
# las 7:59 o las 8:00, o en cualquier momento intermedio, es hora de desayunar.

hora_input = input("Ingrese la hora (formato 24h: h:mm o hh:mm): ")

try:
    # Separar horas y minutos
    partes = hora_input.split(":")
    hora = int(partes[0])
    minutos = int(partes[1])
    
    # Validar rango de horas y minutos
    if not (0 <= hora <= 23 and 0 <= minutos <= 59):
        raise ValueError("Hora o minutos fuera de rango")
    
    # Convertir a minutos totales
    total_minutos = hora * 60 + minutos

    # Verificar comidas
    if 420 <= total_minutos <= 480: #Desayuno: 7:00 (420 min) a 8:00 (480 min)
        print("¡Es hora de desayunar! 🍳")
    elif 720 <= total_minutos <= 780: #Almuerzo: 12:00 (720 min) a 13:00 (780 min)
        print("¡Es hora de almorzar! 🍲")
    elif 1080 <= total_minutos <= 1140: #Cena: 18:00 (1080 min) a 19:00 (1140 min)
        print("¡Es hora de cenar! 🍽️")
    else: #no hacer nada
        exit()
except (ValueError, IndexError):
    print("❌ Formato inválido. Use h:mm o hh:mm (ej: 7:30 o 14:45)")
