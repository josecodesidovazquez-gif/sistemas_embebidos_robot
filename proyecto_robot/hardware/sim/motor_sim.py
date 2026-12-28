import time

class Ordinary_Car:
    def __init__(self):
        # Estado interno (simulado)
        self.closed = False
        self.last = (0, 0, 0, 0)
        print("[SIM] Ordinary_Car inicializado (sin hardware)")

    def duty_range(self, duty1, duty2, duty3, duty4):
        # Igual que el real: limita a [-4095, 4095]
        def clamp(x):
            if x > 4095:  return 4095
            if x < -4095: return -4095
            return x
        return clamp(duty1), clamp(duty2), clamp(duty3), clamp(duty4)

    # Los siguientes métodos se mantienen por compatibilidad.
    # En el real controlan pines; aquí solo almacenan estado.
    def left_upper_wheel(self, duty):  pass
    def left_lower_wheel(self, duty):  pass
    def right_upper_wheel(self, duty): pass
    def right_lower_wheel(self, duty): pass

    def set_motor_model(self, duty1, duty2, duty3, duty4):
        if self.closed:
            raise RuntimeError("Car simulado cerrado")

        duty1, duty2, duty3, duty4 = self.duty_range(duty1, duty2, duty3, duty4)
        self.last = (duty1, duty2, duty3, duty4)

        # Interpretación simple para mostrar “movimiento”
        # (mismo signo en los 4 -> forward/back, signos opuestos izq/der -> movimeinto lateral)
        if duty1 == duty2 == duty3 == duty4 == 0:
            move = "STOP"
        elif duty1 > 0 and duty2 > 0 and duty3 > 0 and duty4 > 0:
            move = "FORWARD"
        elif duty1 < 0 and duty2 < 0 and duty3 < 0 and duty4 < 0:
            move = "BACK"
        elif duty1 < 0 and duty2 < 0 and duty3 > 0 and duty4 > 0:
            move = "LEFT"
        elif duty1 > 0 and duty2 > 0 and duty3 < 0 and duty4 < 0:
            move = "RIGHT"
        else:
            move = "CUSTOM"

        print(f"[SIM] set_motor_model{self.last} -> {move}")

    def close(self):
        if not self.closed:
            self.set_motor_model(0, 0, 0, 0)
            self.closed = True
            print("[SIM] Ordinary_Car cerrado")


if __name__ == "__main__":
    PWM = Ordinary_Car()
    try:
        PWM.set_motor_model(2000, 2000, 2000, 2000)       # Forward
        time.sleep(1)
        PWM.set_motor_model(-2000, -2000, -2000, -2000)   # Back
        time.sleep(1)
        PWM.set_motor_model(-2000, -2000, 2000, 2000)     # Left
        time.sleep(1)
        PWM.set_motor_model(2000, 2000, -2000, -2000)     # Right
        time.sleep(1)
        PWM.set_motor_model(0, 0, 0, 0)                   # Stop
    except KeyboardInterrupt:
        print("\nEnd of program")
    finally:
        PWM.close()
