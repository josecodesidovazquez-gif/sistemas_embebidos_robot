import time
import random


class Infrared:
    """
    Simulación de los 3 sensores infrarrojos de línea del robot Freenove.

    Misma interfaz que infrared.py del fabricante:
        read_one_infrared(channel) -> 0/1   (channel = 1, 2 o 3)
        read_all_infrared()        -> 0..7  (bit2 = IR1 izq, bit1 = IR2 centro, bit0 = IR3 der)
        close()

    Extra solo de simulación:
        set_simulated(valor) fija lo que "ven" los sensores (0..7).
        set_simulated(None) vuelve al modo aleatorio.
    """

    # Patrones típicos al seguir una línea y su probabilidad (modo aleatorio)
    _PATRONES = [0b010, 0b110, 0b011, 0b100, 0b001, 0b000, 0b111]
    _PESOS = [60, 12, 12, 5, 5, 4, 2]

    def __init__(self):
        self.closed = False
        self._valor_fijo = None

    def set_simulated(self, valor):
        if valor is not None and not 0 <= valor <= 7:
            raise ValueError("El valor simulado debe estar entre 0 y 7")
        self._valor_fijo = valor

    def _leer(self):
        if self.closed:
            raise RuntimeError("Infrarrojos cerrados")
        if self._valor_fijo is not None:
            return self._valor_fijo
        return random.choices(self._PATRONES, weights=self._PESOS)[0]

    def read_one_infrared(self, channel: int) -> int:
        if channel not in (1, 2, 3):
            raise ValueError("Canal inválido: usar 1, 2 o 3")
        valor = self._leer()
        return (valor >> (3 - channel)) & 1

    def read_all_infrared(self) -> int:
        return self._leer()

    def close(self) -> None:
        self.closed = True


if __name__ == "__main__":
    infrared = Infrared()
    try:
        while True:
            v = infrared.read_all_infrared()
            print(f"Infrared: {v:03b}  (IR1={v >> 2 & 1} IR2={v >> 1 & 1} IR3={v & 1})")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nEnd of program")
    finally:
        infrared.close()
