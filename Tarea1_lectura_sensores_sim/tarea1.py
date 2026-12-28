import time

from ultrasonic_sim import Ultrasonic
from adc_sim import ADC


def main():
    ultrasonic = Ultrasonic(max_distance=3.0)
    adc = ADC(pcb_version=1)

    try:
        while True:
            # Lecturas (secuenciales, sin hilos)
            d_cm = ultrasonic.get_distance()  # puede ser None (fallo simulado)

            ch0 = adc.read_adc(0)
            ch1 = adc.read_adc(1)
            ch2 = adc.read_adc(2)
            #ch2 = ch2 * (3 if adc.pcb_version == 1 else 2)

            # Presentación
            if d_cm is None:
                dist_str = "Ultrasonic: FAIL"
            else:
                dist_str = f"Ultrasonic: {d_cm:.1f} cm"

            print(
                f"{dist_str} | "
                f"ch0= {ch0:.2f} V | ch1= {ch1:.2f} V | ch2= {ch2:.2f} V"
            )

            # Periodo del bucle (ajusta a tu gusto)
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nEnd (Ctrl+C)")
    finally:
        # Cierre ordenado
        try:
            ultrasonic.close()
        except Exception:
            pass
        try:
            adc.close_i2c()
        except Exception:
            pass


if __name__ == "__main__":
    main()