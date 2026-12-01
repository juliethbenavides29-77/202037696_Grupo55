"""Consulta de registros del analizador eléctrico Eastron SDM630."""


POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

NOMBRES_REGISTROS = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46",
}

DESCRIPCIONES_REGISTROS = {
    "0x00": "Voltaje L1 (V)",
    "0x06": "Corriente L1 (A)",
    "0x46": "Frecuencia (Hz)",
}

MAX_CONSULTAS = 5
MAX_LONGITUD = 20


def normalizar(entrada):
    entrada = entrada.strip().lower()

    if not entrada or len(entrada) > MAX_LONGITUD:
        return None

    return NOMBRES_REGISTROS.get(entrada, entrada)


def ejecutar():
    print("=" * 60)
    print("INICIO: CONSULTA Eastron SDM630")
    print("=" * 60)
    print("Registros: 0x00, 0x06, 0x46.")
    print("También puedes ingresar: voltaje l1, corriente l1 o frecuencia.")

    consultas = 0
    registros_encontrados = 0

    while consultas < MAX_CONSULTAS:
        entrada = input(
            "\nIngrese una dirección o nombre, o escriba 'salir': "
        )

        if entrada.strip().lower() == "salir":
            break

        consultas += 1
        direccion = normalizar(entrada)
        registro = POWER_SDM.get(direccion)

        if registro is None:
            print(
                f"[ERROR] Registro '{entrada.strip()}' "
                "no encontrado en el mapa de memoria."
            )
        else:
            registros_encontrados += 1
            print("\n--- Especificaciones del registro ---")
            print(f"Dirección: {direccion}")
            print(
                "Descripción: "
                f"{DESCRIPCIONES_REGISTROS.get(direccion, 'N/D')}"
            )
            print(f"Fase: {registro.get('phase', 'N/D')}")
            print(
                "Formato de dato: "
                f"{registro.get('data_format', 'N/D')}"
            )
            print(
                "Umbral de alarma: "
                f"{registro.get('alarm_threshold', 'N/D')}"
            )

        restantes = MAX_CONSULTAS - consultas
        print(f"Consultas restantes: {restantes}")

    resultado = (
        f"Consultas realizadas: {consultas}; "
        f"registros encontrados: {registros_encontrados}."
    )
    print("\nFin de la consulta.")
    print(resultado)
    print("FIN: CONSULTA Eastron SDM630")
    print("=" * 60)
    return resultado


if __name__ == "__main__":
    ejecutar()