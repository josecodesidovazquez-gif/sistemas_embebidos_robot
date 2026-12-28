# El hilo principal debe estar vivo, libre y atento a señales
# hilo principal: todo lo que no está en tarea()

import threading
import time

stop_event = threading.Event()

def tarea():
    while not stop_event.is_set():
        print("Hilo en ejecución")
        time.sleep(1)
    print("Hilo detenido correctamente")

h1 = threading.Thread(target=tarea)
h1.start()

try:
    # El hilo principal se queda vivo y receptivo
    while True:
        time.sleep(0.5)
except KeyboardInterrupt:
    print("\nCtrl+C detectado")
    stop_event.set()
    h1.join()
    print("Programa finalizado")
