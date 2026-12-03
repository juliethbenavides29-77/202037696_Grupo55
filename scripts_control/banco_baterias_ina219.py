# ESCENARIO 5: Gestión de Voltaje en Banco de Baterías de Nodo UNAD (Sensor INA219)
# Autor: Sharon Vivian Bolaños Campo
# Grupo 55
# Sensor asignado: INA219
# Banco nominal: 24 V


def ejecutar():
    """Punto de entrada que usa el menú integrador (main.py)."""
    # Variables iniciales de la simulación
    voltios = 31.0
    chequeo_baterias = True

    # El número de iteraciones se limita para evitar un ciclo infinito.
    MAX_CICLOS = 50
    ciclo = 0

    print("============================================")
    print(" MONITOREO DEL BANCO DE BATERÍAS - NODO UNAD")
    print("============================================")
    print(f"Voltaje inicial: {voltios:.2f} V\n")

    while chequeo_baterias and ciclo < MAX_CICLOS:

        ciclo += 1

        print(f"Ciclo {ciclo:02d} | Voltaje medido: {voltios:.2f} V")

        # ESCENARIO 5: Copie exactamente este bloque para auditar
        if voltios > 30:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif voltios >= 21 and voltios <= 27.5:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

        print("--------------------------------------------")

    # Finalización controlada del muestreo
    if ciclo >= MAX_CICLOS and chequeo_baterias:
        print("Muestreo finalizado: se alcanzó el límite de ciclos.")

    print(f"Voltaje final registrado: {voltios:.2f} V")
    print("Fin del monitoreo.")


if __name__ == "__main__":
    ejecutar()
