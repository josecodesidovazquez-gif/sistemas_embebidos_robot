import time


class Servo:
    """
    Simulación de los servos del robot Freenove (PCA9685, canales '0'..'7').

    Misma interfaz que servo.py del fabricante:
        set_servo_pwm(channel: str, angle: int, error: int = 10)
        close()

    El servo '0' orienta el sensor de ultrasonidos (90 = al frente).
    """

    CANALES = [str(i) for i in range(8)]

    def __init__(self):
        self.closed = False
        self.angulos = {c: 90 for c in self.CANALES}
        print("[SIM] Servo inicializado (sin hardware)")

    def set_servo_pwm(self, channel: str, angle: int, error: int = 10) -> None:
        if self.closed:
            raise RuntimeError("Servo simulado cerrado")
        # Igual que el real: el canal debe ser texto ('0'), no entero (0)
        if channel not in self.CANALES:
            raise ValueError(f"Invalid channel: {channel!r}. Valid channels are {self.CANALES}.")
        angle = max(0, min(180, int(angle)))
        self.angulos[channel] = angle
        print(f"[SIM] Servo {channel} -> {angle}°")

    def get_angle(self, channel: str) -> int:
        """Extra solo de simulación: ángulo actual del servo."""
        return self.angulos[str(channel)]

    def close(self) -> None:
        self.closed = True


if __name__ == "__main__":
    servo = Servo()
    try:
        for angulo in (90, 30, 150, 90):
            servo.set_servo_pwm('0', angulo)
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nEnd of program")
    finally:
        servo.close()
