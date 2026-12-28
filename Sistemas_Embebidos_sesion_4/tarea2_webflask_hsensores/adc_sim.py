import time
import random

class ADC:
    def __init__(self, pcb_version=1):
        self.pcb_version = pcb_version
        self.adc_voltage_coefficient = 3.3 if pcb_version == 1 else 5.2
        self.closed = False

    def read_adc(self, channel):
        if self.closed:
            raise RuntimeError("ADC cerrado")

        # Simula lectura rápida (0.05s ± 5%)
        time.sleep(0.05 * (1 + random.uniform(-0.05, 0.05)))

        # Valor base por canal (V)
        if channel == 0:
            base = 1.5
        elif channel == 1:
            base = 1.7
        else:
            base = 2.2

        # Ruido alrededor del valor base (±0.1V)
        v = base + random.uniform(-0.1, 0.1)

        # Limita al rango permitido
        v = max(0.0, min(v, self.adc_voltage_coefficient))
        return round(v, 2)

    def close_i2c(self):
        self.closed = True


if __name__ == "__main__":
    adc = ADC(pcb_version=1)
    try:
        while True:
            left = adc.read_adc(0)
            right = adc.read_adc(1)
            power = adc.read_adc(2) * (3 if adc.pcb_version == 1 else 2)
            print("Left:", left, "V | Right:", right, "V | Power:", round(power, 2), "V")
            time.sleep(1)
    except KeyboardInterrupt:
        adc.close_i2c()
        print("\nEnd")
