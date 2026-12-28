import threading
import time
import random

stop_event = threading.Event()
datos = {"S1": None, "S2": None}

def sensor(nombre, periodo):
    while not stop_event.is_set():
        # Simula el tiempo de lectura (0.05 s con ±5%)
        t_lectura = 0.05 * (1 + random.uniform(-0.05, 0.05))
        time.sleep(t_lectura)

        # Simula un valor medido
        datos[nombre] = round(random.uniform(0, 100), 2)

        # Espera hasta la siguiente lectura
        time.sleep(periodo)

# Periodos configurables (entre 0.1 y 0.5)
p1 = 0.2
p2 = 0.4

h1 = threading.Thread(target=sensor, args=("S1", p1))
h2 = threading.Thread(target=sensor, args=("S2", p2))

h1.start()
h2.start()

try:
    while True:
        print("S1:", datos["S1"], "| S2:", datos["S2"])
        time.sleep(0.2)
except KeyboardInterrupt:
    print("\nParando...")

stop_event.set()
h1.join()
h2.join()
print("Fin.")