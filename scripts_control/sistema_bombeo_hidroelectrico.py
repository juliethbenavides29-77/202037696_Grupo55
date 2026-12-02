"""Simulación del sistema de bombeo hidroeléctrico.

Escenario 3 de la Tarea 2: control del nivel de un tanque medido con
un sensor ultrasónico. Autora: Julieth Alexandra Benavides Ortiz.
"""

# Límite de seguridad para evitar un bucle infinito
MAX_CICLOS = 38


def simular_bombeo(nivel_inicial=10):
    """Simula el lazo de control del nivel del tanque (0-100 %)."""
    nivel = nivel_inicial  # Nivel inicial del tanque, en porcentaje
    monitoreo = True  # Bandera que mantiene activo el ciclo de control
    ciclo = 0  # Contador de iteraciones ya ejecutadas
    ultimo_nivel_medido = nivel

    # --- Lazo principal de control ---
    while monitoreo and ciclo < MAX_CICLOS:
        # Guarda el valor recién leído, antes de modificarlo
        ultimo_nivel_medido = nivel

        if nivel == 0 or nivel == 100:
            # Falla de sensor: lectura en los extremos absolutos
            print("ERROR: falla de lectura del sensor.")
            monitoreo = False
        elif nivel < 15:
            # Nivel bajo: se activa la bomba de llenado
            print(
                f"Control: bomba encendida; nivel bajo ({nivel}%)."
            )
            nivel += 5
        elif 15 <= nivel <= 85:
            # Rango normal de operación: no se actúa sobre la bomba
            print(
                f"Control: operación hidráulica normal ({nivel}%)."
            )
            nivel += 2
        else:
            # Nivel alto (> 85 %): se apaga la bomba para evitar rebose
            print(
                f"Control: bomba apagada; tanque lleno ({nivel}%)."
            )
            nivel -= 4

        ciclo += 1

    # --- Reporte final ---
    if ciclo >= MAX_CICLOS:
        print(
            f"AVISO: se alcanzó el límite de {MAX_CICLOS} ciclos."
        )

    return (
        f"Simulación finalizada en el ciclo {ciclo}; "
        f"último nivel medido: {ultimo_nivel_medido}%."
    )


def ejecutar():
    """Punto de entrada que usa el menú integrador (main.py)."""
    print("=" * 60)
    print("INICIO: SISTEMA DE BOMBEO HIDROELÉCTRICO")
    print("=" * 60)

    resultado = simular_bombeo()
    print(resultado)

    print("FIN: SISTEMA DE BOMBEO HIDROELÉCTRICO")
    print("=" * 60)
    return resultado


# Permite ejecutar el script solo o desde el menú integrador
if __name__ == "__main__":
    ejecutar()