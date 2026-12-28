import threading
import time

def tarea():
    while True:
        print("Hilo en ejecución")
        time.sleep(1)

h1 = threading.Thread(target=tarea)
h1.start()