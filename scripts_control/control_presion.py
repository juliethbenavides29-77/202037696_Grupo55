"""Control de presión"""


import sys


def controlar_presion(presion):
    print("=" * 60)
    print("INICIO: CONTROL DE PRESIÓN")
    print("Autor: Daniel Valenzuela")
    print("=" * 60)

    for lectura in range(10):
        print(f"Lectura {lectura + 1}: {presion:.1f} bar")

        if presion >= 6.0:
            print("CRÍTICO: ruptura inminente. Abortar.")
            break
        elif presion < 2.0:
            print("Acción: inyectando presión a la red.")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción: flujo nominal estabilizado.")
            presion += 0.1
        else:
            print("Acción: purga de emergencia abierta.")
            presion -= 0.8

    resultado = f"Presión final: {presion:.1f} bar."
    print(resultado)
    print("FIN: CONTROL DE PRESIÓN")
    print("=" * 60)
    return resultado


def ejecutar():
    try:
        presion = float(input("Ingrese la presión inicial en bar: "))
    except ValueError:
        print("Error: ingrese un valor numérico.")
        return "No se ejecutó: la presión ingresada no era válida."

    return controlar_presion(presion)


def main():
    if len(sys.argv) == 2:
        try:
            presion = float(sys.argv[1])
        except ValueError:
            print("Error: la presión debe ser un número.")
            return 1

        controlar_presion(presion)
        return 0

    if len(sys.argv) > 2:
        print("Uso: python control_presion.py <presion_inicial>")
        return 1

    ejecutar()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
