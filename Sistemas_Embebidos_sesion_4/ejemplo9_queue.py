import threading
import time
from queue import Queue

cola = Queue()

def productor():
    for i in range(5):
        print(f"Productor genera: {i}")
        cola.put(i)
        time.sleep(0.5)

def consumidor():
    while True:
        dato = cola.get()
        print(f"Consumidor recibe: {dato}")
        cola.task_done()
        if dato == 4:
            break

h_prod = threading.Thread(target=productor)
h_cons = threading.Thread(target=consumidor)

h_prod.start()
h_cons.start()

h_prod.join()
cola.join()   # Espera a que todos los datos sean procesados

print("Fin del programa")
