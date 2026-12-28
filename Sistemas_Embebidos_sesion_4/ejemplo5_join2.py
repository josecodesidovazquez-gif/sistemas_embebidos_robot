import threading
import time

hilos = []

def tarea(id):
    time.sleep(1)
    print(f"Hilo {id} terminado")

for i in range(3):
    h = threading.Thread(target=tarea, args=(i,))
    h.start()
    hilos.append(h)

for h in hilos:
    h.join()

print("Todos los hilos han terminado")
