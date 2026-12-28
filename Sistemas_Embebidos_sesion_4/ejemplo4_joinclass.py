import threading 

class SensorThread(threading.Thread):
    def __init__(self, nombre, periodo):
        super().__init__()
        self.nombre = nombre
        self.periodo = periodo

    def run(self):
        print(self.nombre, self.periodo)

h1 = SensorThread("Temperatura", 2)
h1.start()