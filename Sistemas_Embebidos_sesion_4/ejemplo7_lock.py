import time
import threading

contador = 0
lock = threading.Lock()

def tarea():
    global contador
    for _ in range(100000):
        with lock:            # Sección crítica
            #contador += 1
            aux = contador
            time.sleep(0)
            contador = aux + 1 

hilo1 = threading.Thread(target=tarea)
hilo2 = threading.Thread(target=tarea)

hilo1.start()
hilo2.start()

hilo1.join()
hilo2.join()

print(contador)