# Programa 2: Alertas según espacio libre

espacio_libre_gb = float(input("Ingresa el espacio libre en disco (GB): "))

if espacio_libre_gb < 10:
    print("¡Alerta! El espacio libre en disco es crítico. Requiere limpieza urgente.")
elif 10 <= espacio_libre_gb <= 50:
    print("Advertencia: El espacio libre en disco es bajo. Considere realizar una revisión.")
else:
    print("El espacio libre en disco es adecuado.")