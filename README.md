# 202037696_Grupo55

Repositorio del Grupo 55 para scripts de control y consulta de registros.

## Integrantes

| Integrante | Rol | Archivos Tarea 2 y Tarea 3 |
|---|---|---|
| Julieth Alexandra Benavides Ortiz | Líder de integración | `sistema_bombeo_hidroelectrico.py`, `eastron_sdm630.py` |
| Sharon Vivian Bolaños Campo | Auditora PEP 8 | `banco_baterias_ina219.py` |
| Daniel Delgado | Revisor de calidad | `control_presion.py`, `consulta_modbus.py` |
| Juan David Ríos Garavito | Redactor técnico | `mpu6050.py` |

## Ejecutar el menú

Desde la carpeta raíz del repositorio:

```
python main.py
```

El menú busca recursivamente archivos `.py` con un `.json` compañero del mismo nombre. Muestra el descriptor del JSON como opción. Al seleccionar una opción, informa el nombre del archivo Python y ejecuta su función `ejecutar()`.

## Scripts disponibles

### `scripts_control/`

- **Búsqueda de corriente crítica** (`buscar_corriente_critica.py`): busca el valor ingresado en el historial. Por ejemplo, `30.2` genera una alerta crítica; `12.8` está en el historial sin ser crítico; `8.0` no aparece.
- **Control de presión** (`control_presion.py`): simula diez lecturas y muestra las acciones según el nivel. En el menú, ingresa por ejemplo `5.5` bar. También acepta un argumento al ejecutarlo directamente:

  ```
  python scripts_control\control_presion.py 5.5
  ```

- **Gestión de voltaje en banco de baterías (INA219)** (`banco_baterias_ina219.py`): simula el control de carga del banco según el voltaje medido: detiene el proceso por encima de 30 V, carga rápido por debajo de 21 V, carga lento entre 21 y 27,5 V y descarga en otro caso. No requiere entrada.
- **Sistema de bombeo hidroeléctrico** (`sistema_bombeo_hidroelectrico.py`): simula el control del nivel del tanque, empezando en 10 %, hasta un máximo de 38 ciclos. No requiere entrada.

### `scripts_diccionarios/`

- **Analizador eléctrico Eastron SDM630** (`eastron_sdm630.py`): consulta registros por dirección o nombre. Ejemplos: `0x00` o `voltaje l1`; `0x06` o `corriente l1`; `0x46` o `frecuencia`. Permite hasta cinco consultas o salir escribiendo `salir`.
- **Consulta de registros del sensor MPU6050** (`mpu6050.py`): consulta los registros del acelerómetro y giroscopio MPU6050 por su dirección hexadecimal. Por ejemplo, ingresa `0x3b`.
- **Consulta de registros Modbus** (`consulta_modbus.py`): consulta los códigos `0x01`, `0x03` y `0x09`. Por ejemplo, ingresa `0x01` para ver el registro Flow Rate. Permite hasta tres intentos.

## Agregar un script

Guarda el archivo Python y su JSON compañero en la carpeta correspondiente, con el mismo nombre base. Por ejemplo:

```
scripts_control/
├── mi_script.py
└── mi_script.json
```

El archivo Python debe definir `ejecutar()`. El JSON debe contener estos campos:

```json
{
  "titulo": "Nombre descriptivo que aparecerá en el menú",
  "autor": "Nombre y apellido",
  "intencion": "Qué hace el script",
  "resultado": "Qué salida produce"
}
```

El menú encuentra automáticamente los pares válidos; no es necesario agregar el script manualmente en `main.py`.

## Estilo de código (PEP 8)

Todo el código Python del repositorio se revisó con **pycodestyle**:

```
pip install pycodestyle
python -m pycodestyle .
```

Se corrigieron las faltas detectadas (líneas de más de 79 caracteres, líneas en blanco entre funciones y salto de línea al final del archivo). La verificación final no reporta errores.

## Flujo de trabajo colaborativo

Cada integrante subió sus aportes en una rama propia y los envió mediante Pull Requests, que la líder de integración revisó y fusionó en `main`. Las ramas se conservan como evidencia del trabajo.

## Archivos ignorados por Git

`.gitignore` excluye entornos virtuales, caché de Python, archivos temporales, configuraciones locales del editor y archivos de entorno. No agregues contraseñas, tokens ni credenciales al repositorio.
