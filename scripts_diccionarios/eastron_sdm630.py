"""Consulta de registros del analizador eléctrico Eastron SDM630.

Diccionario de la Tarea 3: mapa de memoria Modbus del medidor.
Autora: Julieth Alexandra Benavides Ortiz.
"""

# BLOQUE 1: MAPA DE MEMORIA
# Cada clave es la dirección hexadecimal del registro Modbus y su
# valor es un sub-diccionario con las especificaciones del registro.
POWER_SDM = {
    "0x00": {  # Voltaje L1 (V)
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {  # Corriente L1 (A)
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {  # Frecuencia (Hz)
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

# BLOQUE 2: TABLAS AUXILIARES
# Permite que el usuario escriba el NOMBRE del registro en vez de
# su dirección hexadecimal.
NOMBRES_REGISTROS = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46",
}

# Texto legible de cada registro para mostrarlo en pantalla
DESCRIPCIONES_REGISTROS = {
    "0x00": "Voltaje L1 (V)",
    "0x06": "Corriente L1 (A)",
    "0x46": "Frecuencia (Hz)",
}

# BLOQUE 3: CONSTANTES DE CONTROL (límites de seguridad)
MAX_CONSULTAS = 5  # Máximo de consultas, para evitar un ciclo infinito
MAX_LONGITUD = 20  # Máximo de caracteres aceptados por entrada


def normalizar(entrada):
    """Convierte lo que escribe el usuario en una clave válida.

    Devuelve None (sin valor) si la entrada está vacía o es
    demasiado larga.
    """
    # Quita espacios y pasa a minúsculas: "0X06" y "0x06" son iguales
    entrada = entrada.strip().lower()

    # Si está vacía o es demasiado larga, no es válida
    if not entrada or len(entrada) > MAX_LONGITUD:
        return None

    # Si es un nombre conocido devuelve su dirección; si no, devuelve
    # lo escrito tal cual y .get() decidirá si existe
    return NOMBRES_REGISTROS.get(entrada, entrada)


def ejecutar():
    """Programa principal: consulta registros hasta MAX_CONSULTAS."""
    print("=" * 60)
    print("INICIO: CONSULTA Eastron SDM630")
    print("=" * 60)
    print("Registros: 0x00, 0x06, 0x46.")
    print("También puedes ingresar: voltaje l1, corriente l1 o frecuencia.")

    consultas = 0  # Consultas realizadas, sean correctas o no
    registros_encontrados = 0  # Consultas que sí encontraron registro

    # CICLO CONTROLADO: termina al llegar al límite o al escribir "salir"
    while consultas < MAX_CONSULTAS:
        entrada = input(
            "\nIngrese una dirección o nombre, o escriba 'salir': "
        )

        # "salir" rompe el ciclo con break
        if entrada.strip().lower() == "salir":
            break

        consultas += 1
        direccion = normalizar(entrada)

        # MÉTODO SEGURO .get(): si la clave no existe devuelve None en
        # lugar de generar un KeyError, así el ciclo continúa
        registro = POWER_SDM.get(direccion)

        if registro is None:
            # Consulta errónea controlada
            print(
                f"[ERROR] Registro '{entrada.strip()}' "
                "no encontrado en el mapa de memoria."
            )
        else:
            # Consulta exitosa: .get(clave, "N/D") muestra "N/D"
            # (no disponible) si falta un dato, sin detener el programa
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

        # Muestra cuántas consultas le quedan al usuario
        restantes = MAX_CONSULTAS - consultas
        print(f"Consultas restantes: {restantes}")

    # Se ejecuta cuando el ciclo termina (por límite o por "salir")
    resultado = (
        f"Consultas realizadas: {consultas}; "
        f"registros encontrados: {registros_encontrados}."
    )
    print("\nFin de la consulta.")
    print(resultado)
    print("FIN: CONSULTA Eastron SDM630")
    print("=" * 60)
    return resultado


# Permite ejecutar el script solo o desde el menú integrador
if __name__ == "__main__":
    ejecutar()