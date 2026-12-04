"""Búsqueda de corriente crítica"""


HISTORIAL_CORRIENTE = [
    1.5,
    2.0,
    12.8,
    4.5,
    30.2,
    1.1,
] * 5000

VALORES_CORRIENTE = set(HISTORIAL_CORRIENTE)


def buscar_valor_critico(valor):
    encontrado = valor in VALORES_CORRIENTE
    es_critico = encontrado and valor > 25.0
    return encontrado, es_critico


def ejecutar():
    print("=" * 60)
    print("INICIO: BÚSQUEDA DE CORRIENTE CRÍTICA")
    print("Autor: Daniel Valenzuela")
    print("=" * 60)

    try:
        valor = float(input("Ingrese el valor de corriente: "))
    except ValueError:
        resultado = "No se ejecutó: el valor ingresado no era válido."
        print(resultado)
        print("FIN: BÚSQUEDA DE CORRIENTE CRÍTICA")
        print("=" * 60)
        return resultado

    encontrado, es_critico = buscar_valor_critico(valor)

    if not encontrado:
        resultado = "El valor no está en el historial."
    elif es_critico:
        resultado = (
            "ALERTA: el valor está en el historial y supera "
            "el límite de corriente crítica."
        )
    else:
        resultado = "El valor está en el historial y no es crítico."

    print(resultado)
    print("FIN: BÚSQUEDA DE CORRIENTE CRÍTICA")
    print("=" * 60)
    return resultado


if __name__ == "__main__":
    ejecutar()
