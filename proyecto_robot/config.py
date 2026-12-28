"""
Configuración central del proyecto.

Cambiar SIMULACION a False para ejecutar en el robot real (Raspberry Pi).
"""
import os

# ---------------------------------------------------------------------------
# Modo de ejecución
# ---------------------------------------------------------------------------
# True  -> drivers simulados (PC, sin hardware)
# False -> drivers reales del fabricante Freenove (Raspberry Pi)
SIMULACION = True

# Ruta al código del fabricante en la Raspberry Pi (solo se usa si SIMULACION = False)
FREENOVE_SERVER_PATH = os.path.expanduser(
    "~/Freenove_4WD_Smart_Car_Kit_for_Raspberry_Pi/Code/Server"
)

# ---------------------------------------------------------------------------
# Servidor web
# ---------------------------------------------------------------------------
WEB_HOST = "0.0.0.0"   # accesible desde cualquier equipo de la red
WEB_PORT = 5000

# ---------------------------------------------------------------------------
# Motores (duty PWM en el rango [-4095, 4095])
# ---------------------------------------------------------------------------
VELOCIDAD_MANUAL = 1500
VELOCIDAD_LINEA = 1000
VELOCIDAD_MAX = 4095

# ---------------------------------------------------------------------------
# Sensores
# ---------------------------------------------------------------------------
ULTRASONIC_TRIGGER_PIN = 27
ULTRASONIC_ECHO_PIN = 22
ULTRASONIC_MAX_DISTANCIA_M = 3.0

# Distancia (cm) a la que se considera que hay un obstáculo delante
DISTANCIA_OBSTACULO_CM = 20

# Periodos de lectura de los hilos de sensores (s)
PERIODO_ULTRASONIC = 0.1
PERIODO_INFRARROJO = 0.02
PERIODO_ADC = 1.0

# Línea BLANCA sobre fondo NEGRO.
# Si el sensor IR devuelve 1 sobre la línea blanca, dejar en False.
# Si devuelve 0 sobre la línea blanca, poner True. (Calibrar en el robot real.)
# NOTA: la lógica de Freenove (car.py) está pensada para línea NEGRA sobre fondo
# blanco, por lo que con nuestra pista lo más probable es que haya que poner True.
INVERTIR_INFRARROJOS = False

# Versión de la placa (afecta al coeficiente de tensión del ADC).
# Solo la usa el ADC simulado: el ADC real no admite parámetros (ADC()) y la lee
# de params.json. Por eso en el código se debe crear siempre con ADC().
PCB_VERSION = 1
