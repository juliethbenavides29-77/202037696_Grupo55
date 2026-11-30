# =====================================================================
# Julieth Alexandra Benavides Ortiz_Grupo: 55
# Lenguajes Interpretados
# TAREA 3 - ESCENARIO 4: Analizador de redes electricas Eastron SDM630
# Script de consulta segura para un diccionario anidado usando .get()
# =====================================================================

# BLOQUE 1: MAPA DE MEMORIA (diccionario anidado corregido)
# este diccionario guarda datos en pares "clave": valor, aqui cada clave es la direccion hexadecimal del registro y cada valor es otro diccionario 
# con los parametros de ese registro, es un diccionario dentro de otro.
power_sdm = {
    "0x00": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 250},     # Voltaje L1 (V)
    "0x06": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 100},     # Corriente L1 (A)
    "0x46": {"phase": "System", "data_format": "Float32", "alarm_threshold": 52},  # Frecuencia (Hz)
}

# BLOQUE 2: TABLAS AUXILIARES
# NOMBRES: permite que el usuario escriba el NOMBRE del registro
NOMBRES = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia": "0x46",
}

# DESCRIPCIONES: texto legible de cada registro para mostrarlo en pantalla.
DESCRIPCIONES = {
    "0x00": "Voltaje L1 (V)",
    "0x06": "Corriente L1 (A)",
    "0x46": "Frecuencia (Hz)",
}

# BLOQUE 3: CONSTANTES DE CONTROL NUMERICO
# Son los "limites de seguridad" del programa. 
MAX_CONSULTAS = 5   # Maximo de consultas permitidas para evitar un ciclo infinito
MAX_LONGITUD = 20   # Maximo de caracteres aceptados por entrada para evitar textos enormes

# BLOQUE 4: FUNCION normalizar()
# Recibe lo que escribio el usuario y lo convierte en una clave valida del diccionario (por ejemplo "0x00"), Si lo escrito no tiene un formato valido, devuelve None
# None significa que no hay valor
def normalizar(entrada): 
    # Quita espacios y pasa a minusculas, para que "0X06" y "0x06" sean iguales
    entrada = entrada.strip().lower()

    # Si esta vacia o es demasiado larga, no es valida
    if not entrada or len(entrada) > MAX_LONGITUD:
        return None

    # Si es un nombre conocido devuelve su direccion, si no, devuelve lo escrito tal cual y .get() decidira si existe
    return NOMBRES.get(entrada, entrada)

# BLOQUE 5: FUNCION consultar() - programa principal
def consultar():
    # Contador de consultas realizadas, empieza en 0
    consultas = 0

    # CICLO CONTROLADO: se repite mientras no se alcance el limite
    # Cuando consultas llegue a 5, la condicion es falsa y el ciclo termina.
    while consultas < MAX_CONSULTAS:

        # input() muestra el mensaje y espera a que el usuario escriba
        entrada = input("\nIngrese una dirección (ej. 0x00) o nombre del registro (ej. volatje l1), (o 'salir'): ")

        # Si el usuario escribe "salir", break rompe el ciclo y termina
        if entrada.strip().lower() == "salir":
            break

        # Sumamos 1 al contador: esta consulta cuenta, sea correcta o no
        consultas += 1

        # Convertimos lo escrito en una clave del diccionario (o None)
        direccion = normalizar(entrada)

        # METODO SEGURO .get(): busca la clave en el diccionario
        # Si existe, devuelve su valor (el sub-diccionario del registro)
        # Si NO existe, devuelve None en lugar de dar error (KeyError), asi que el ciclo continua
        registro = power_sdm.get(direccion)

        # consulta erronea controlada
        if registro is None:
            print(f"[ERROR] Registro '{entrada.strip()}' no encontrado en el mapa de memoria.")

        # consulta exitosa
        else:
            print("\n--- Especificaciones del registro ---")
            print(f"Dirección       : {direccion}")
            # .get("clave", "N/D") busca esa clave dentro del registro:
            # Si la clave existe, devuelve su valor 
            # Si la clave no existe, devuelve "N/D" (no disponible)
            # en lugar de generar un error, asi el programa no se detiene
            print(f"Descripción     : {DESCRIPCIONES.get(direccion, 'N/D')}")
            print(f"Fase            : {registro.get('phase', 'N/D')}")
            print(f"Formato de dato : {registro.get('data_format', 'N/D')}")
            print(f"Umbral de alarma: {registro.get('alarm_threshold', 'N/D')}")

        # Mostramos cuantas consultas le quedan al usuario
        print(f"Consultas restantes: {MAX_CONSULTAS - consultas}")

    # Esta linea se ejecuta cuando el ciclo termina (por limite o por "salir")
    print("\nFin del programa.")

# BLOQUE 6: EJECUCION
# esta linea llama a consultar() y es la que arranca el programa
consultar()