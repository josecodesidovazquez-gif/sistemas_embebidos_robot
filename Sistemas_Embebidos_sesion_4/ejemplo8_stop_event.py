import threading
import time

stop_event = threading.Event()

def trabajador():
    print("Hilo trabajador iniciado")
    while not stop_event.is_set():
        print("Trabajando...")
        time.sleep(1)

    print("Hilo trabajador detenido correctamente")

hilo = threading.Thread(target=trabajador)
hilo.start()

time.sleep(5)          # Dejamos trabajar 5 segundos
stop_event.set()       # Señal de parada
hilo.join()            # Esperamos a que termine

print("Programa terminado")