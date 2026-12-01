"""Simulación del sistema de bombeo hidroeléctrico."""


MAX_CICLOS = 38


def simular_bombeo(nivel_inicial=10):
    nivel = nivel_inicial
    monitoreo = True
    ciclo = 0
    ultimo_nivel_medido = nivel

    while monitoreo and ciclo < MAX_CICLOS:
        ultimo_nivel_medido = nivel

        if nivel == 0 or nivel == 100:
            print("ERROR: falla de lectura del sensor.")
            monitoreo = False
        elif nivel < 15:
            print(
                f"Control: bomba encendida; nivel bajo ({nivel}%)."
            )
            nivel += 5
        elif 15 <= nivel <= 85:
            print(
                f"Control: operación hidráulica normal ({nivel}%)."
            )
            nivel += 2
        else:
            print(
                f"Control: bomba apagada; tanque lleno ({nivel}%)."
            )
            nivel -= 4

        ciclo += 1

    if ciclo >= MAX_CICLOS:
        print(
            f"AVISO: se alcanzó el límite de {MAX_CICLOS} ciclos."
        )

    return (
        f"Simulación finalizada en el ciclo {ciclo}; "
        f"último nivel medido: {ultimo_nivel_medido}%."
    )


def ejecutar():
    print("=" * 60)
    print("INICIO: SISTEMA DE BOMBEO HIDROELÉCTRICO")
    print("=" * 60)

    resultado = simular_bombeo()
    print(resultado)

    print("FIN: SISTEMA DE BOMBEO HIDROELÉCTRICO")
    print("=" * 60)
    return resultado


if __name__ == "__main__":
    ejecutar()