import threading
import time

def leer_sensor(nombre, periodo):
    while True:
        print(f"Leyendo {nombre}")
        time.sleep(periodo)

h1 = threading.Thread(
    target=leer_sensor,
    args=("Temperatura", 2),
    daemon=True
)
h1.start()