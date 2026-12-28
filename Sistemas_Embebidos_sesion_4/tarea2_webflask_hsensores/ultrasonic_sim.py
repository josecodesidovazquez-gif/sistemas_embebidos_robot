import time
import random

class Ultrasonic:
    def __init__(self, trigger_pin=27, echo_pin=22, max_distance=3.0):
        self.trigger_pin = trigger_pin
        self.echo_pin = echo_pin
        self.max_distance = max_distance  # metros
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

    def get_distance(self):
        if self.closed:
            raise RuntimeError("Sensor cerrado")

        # Simula tiempo de lectura: 0.05s ± 5%
        t_read = 0.05 * (1 + random.uniform(-0.05, 0.05))
        time.sleep(t_read)

        # Simula fallo ocasional
        if random.random() < 0.02:
            return None

        # Simula una distancia en cm (0 .. max_distance)
        max_cm = self.max_distance * 100
        distance_cm = random.uniform(0, max_cm)
        return round(distance_cm, 1)

    def close(self):
        self.closed = True


if __name__ == "__main__":
    with Ultrasonic(max_distance=3.0) as ultrasonic:
        try:
            while True:
                d = ultrasonic.get_distance()
                print("Ultrasonic distance:", d, "cm")
                time.sleep(0.5)
        except KeyboardInterrupt:
            print("\nEnd of program")