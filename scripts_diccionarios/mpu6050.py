"""Consulta de registros del sensor MPU6050.

Transcripción del script incluido en el informe individual de la Tarea 3.
Autor: Juan David Ríos Garavito.
"""

registro_mpu = {
    "0x3b": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3d": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6b": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

NOMBRES = {
    "accel_xout_h": "0x3b",
    "acelerometro x": "0x3b",
    "accel_yout_h": "0x3d",
    "acelerometro y": "0x3d",
    "pwr_mgmt_1": "0x6b",
    "gestion de energia": "0x6b",
}

DESCRIPCIONES = {
    "0x3b": "Acelerometro X, byte alto",
    "0x3d": "Acelerometro Y, byte alto",
    "0x6b": "Gestion de energia 1",
}

MAX_CONSULTAS, MAX_LONGITUD = 5, 30


def normalizar(entrada):
    entrada = entrada.strip().lower()
    if not entrada or len(entrada) > MAX_LONGITUD:
        return None
    return NOMBRES.get(entrada, entrada)


def consultar():
    consultas = 0
    while consultas < MAX_CONSULTAS:
        entrada = input("Direccion hexadecimal o nombre (o 'salir'): ")
        if entrada.strip().lower() == "salir":
            break

        consultas += 1
        direccion = normalizar(entrada)
        registro = registro_mpu.get(direccion) if direccion else None

        if registro is None:
            print(f"[ERROR] Registro '{entrada.strip()}' no encontrado.")
        else:
            print("\n--- Especificaciones del registro ---")
            print(f"Direccion       : {direccion[:2] + direccion[2:].upper()}")
            print(f"Descripcion     : {DESCRIPCIONES.get(direccion, 'N/D')}")
            print(f"Nombre          : {registro.get('register_name', 'N/D')}")
            print(f"Mascara de bits : 0x{registro.get('bit_mask', 0):02X}")
            print(f"Tasa asociada   : {registro.get('sampling_rate', 'N/D')} Hz")

        print(f"Consultas restantes: {MAX_CONSULTAS - consultas}")

    print("\nFin del programa.")


def ejecutar():
    """Punto de entrada que usa el menú integrador (main.py)."""
    consultar()


if __name__ == "__main__":
    ejecutar()
