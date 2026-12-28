"""
Capa de abstracción del hardware.

El resto del proyecto importa siempre desde aquí:

    from hardware import Ultrasonic, ADC, Ordinary_Car, Infrared, Servo

y, según config.SIMULACION, recibe las clases simuladas o las reales de Freenove.
Ambas versiones tienen la misma interfaz, así que el código no cambia.
"""
import sys

import config

if config.SIMULACION:
    from hardware.sim.ultrasonic_sim import Ultrasonic
    from hardware.sim.adc_sim import ADC
    from hardware.sim.motor_sim import Ordinary_Car
    from hardware.sim.infrared_sim import Infrared
    from hardware.sim.servo_sim import Servo
else:
    # Drivers reales del fabricante (carpeta Code/Server del repositorio Freenove)
    if config.FREENOVE_SERVER_PATH not in sys.path:
        sys.path.insert(0, config.FREENOVE_SERVER_PATH)
    from ultrasonic import Ultrasonic
    from adc import ADC
    from motor import Ordinary_Car
    from infrared import Infrared
    from servo import Servo

__all__ = ["Ultrasonic", "ADC", "Ordinary_Car", "Infrared", "Servo"]
