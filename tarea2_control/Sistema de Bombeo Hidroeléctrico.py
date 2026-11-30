# Codigo auditado y refactorizado a partir del bloque original desordenado
nivel = 10          # Nivel inicial del tanque, en porcentaje (0-100%)
monitoreo = True    # Bandera que mantiene activo el ciclo de control
ciclo = 0           # Contador de iteraciones ya ejecutadas
MAX_CICLOS = 38      # Límite de seguridad para evitar un bucle infinito
# --- Lazo principal de control ---
while monitoreo and ciclo < MAX_CICLOS:

    ultimo_nivel_medido = nivel   # Guarda el valor recién leído, antes de modificarlo

    if nivel == 0 or nivel == 100:
        # Falla de sensor: lectura en los extremos absolutos
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False

    elif nivel < 15:
        # Nivel bajo: se activa la bomba de llenado
        print(f"Control: Bomba encendida - Nivel bajo ({nivel}%)")
        nivel += 5

    elif 15 <= nivel <= 85:
        # Rango normal de operación: no se actúa sobre la bomba
        print(f"Control: Operación hidráulica normal ({nivel}%)")
        nivel += 2

    else:
        # Nivel alto (> 85%): se apaga la bomba para evitar rebose
        print(f"Control: Bomba apagada - Tanque lleno ({nivel}%)")
        nivel -= 4

    ciclo += 1
# --- Reporte final ---
if ciclo >= MAX_CICLOS:
    print(f"AVISO: se alcanzó el límite de {MAX_CICLOS} ciclos de muestreo")
print(f"Simulación finalizada en el ciclo {ciclo}, último nivel medido: {ultimo_nivel_medido}%")
