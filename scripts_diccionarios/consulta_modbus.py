"""Consulta de registros Modbus"""


REGISTROS_MODBUS = {
    "0x01": {
        "variable": "Flow Rate",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "variable": "Velocity",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "variable": "Total Flow",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}


def ejecutar():
    print("=" * 60)
    print("INICIO: CONSULTA DE REGISTROS MODBUS")
    print("Autor: Daniel Valenzuela")
    print("=" * 60)
    print("Registros disponibles:")

    for codigo, datos in REGISTROS_MODBUS.items():
        print(f"{codigo} = {datos['variable']}")

    intentos = 3

    while intentos > 0:
        registro = input(
            "\nIngrese un código hexadecimal (ejemplo: 0x01): "
        ).strip().lower()

        datos = REGISTROS_MODBUS.get(registro)

        if datos is not None:
            resultado = (
                f"Registro {registro}: {datos['variable']}, "
                f"{datos['unit']}, multiplicador "
                f"{datos['multiplier']}, tipo {datos['modbus_type']}."
            )
            print("\nInformación del registro")
            print(f"Variable: {datos['variable']}")
            print(f"Unidad: {datos['unit']}")
            print(f"Multiplicador: {datos['multiplier']}")
            print(f"Tipo Modbus: {datos['modbus_type']}")
            break

        intentos -= 1
        print("Registro no encontrado.")
        print(f"Intentos restantes: {intentos}")
    else:
        resultado = "No se encontró un registro válido."
        print("Se alcanzó el límite de intentos.")

    print("FIN: CONSULTA DE REGISTROS MODBUS")
    print("=" * 60)
    return resultado


if __name__ == "__main__":
    ejecutar()
