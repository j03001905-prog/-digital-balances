# DigitalBalance - Control de hábitos tecnológicos
# Versión básica para primer semestre

# Pide las horas de una actividad y valida que el dato sea correcto.
# Si el dato no es valido, lo vuelve a pedir.
def pedir_horas(mensaje):
    while True:
        dato = input(mensaje)
        try:
            horas = float(dato)
            if horas >= 0 and horas <= 24:
                return horas
            else:
                print("Dato no valido. Ingresa un numero entre 0 y 24.")
        except:
            print("Dato no valido. Ingresa un numero.")


print("========================================")
print("   DIGITALBALANCE - Hábitos Tecnológicos")
print("========================================")

while True:
    print("\nIngresa las horas que dedicaste hoy a cada actividad:")

    redes = pedir_horas("Horas en redes sociales: ")
    estudio = pedir_horas("Horas de estudio o trabajo con tecnología: ")
    entretenimiento = pedir_horas("Horas de entretenimiento digital: ")
    sin_pantalla = pedir_horas("Horas sin pantallas: ")
    sueno = pedir_horas("Horas de sueño: ")

    total = redes + estudio + entretenimiento + sin_pantalla + sueno
    tecnologia = redes + estudio + entretenimiento

    print("\n---------- RESULTADOS ----------")
    print("Total de horas registradas:", total)
    print("Horas con tecnología:", tecnologia)

    if total > 0:
        porcentaje = (tecnologia / total) * 100
    else:
        porcentaje = 0

    print("Porcentaje de uso tecnológico:", round(porcentaje, 1), "%")

    if porcentaje <= 40:
        print("Nivel de uso: EQUILIBRADO")
        print("Recomendación: ¡Muy bien! Sigue manteniendo este equilibrio.")
    elif porcentaje <= 60:
        print("Nivel de uso: MODERADO")
        print("Recomendación: Intenta reducir un poco el tiempo en pantallas.")
    else:
        print("Nivel de uso: EXCESIVO")
        print("Recomendación: Reduce el uso de redes y entretenimiento digital. Cuida tu sueño y tiempo libre.")

    print("--------------------------------")

    repetir = input("\n¿Deseas hacer otro registro? (si/no): ").lower()
    if repetir != "si":
        print("\nGracias por usar DigitalBalance. ¡Hasta luego!")
        break
