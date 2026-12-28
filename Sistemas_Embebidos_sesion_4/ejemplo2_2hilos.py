import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Número: {i}")
        time.sleep(2)

def print_letters():
    for letter in "ABCDE":
        print(f"Letra: {letter}")
        time.sleep(1)

# Crear hilos
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Iniciar hilos
t1.start()
t2.start()

# Esperar a que terminen
t1.join()
t2.join()

print("¡Fin del programa!")