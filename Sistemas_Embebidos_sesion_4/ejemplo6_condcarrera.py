import threading
import time

contador = 0
ITERACIONES = 100000

def incrementar():
    global contador
    for _ in range(ITERACIONES):
        aux = contador
        time.sleep(0)
        contador = aux + 1  

h1 = threading.Thread(target=incrementar)
h2 = threading.Thread(target=incrementar)

h1.start()
h2.start()

h1.join()
h2.join()

print("Valor final:", contador)
print("Valor esperado:", 2 * ITERACIONES)