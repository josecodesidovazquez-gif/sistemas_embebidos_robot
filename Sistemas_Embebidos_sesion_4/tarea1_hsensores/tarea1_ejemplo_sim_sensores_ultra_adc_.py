import threading
import time

from ultrasonic_sim import Ultrasonic
from adc_sim import ADC

#definición de stop_event, lock
stop_event =
lock =

def ultrasonic_thread():


def adc_thread():


def main():
    # definición de los hilos
    h_ultra = threading.Thread(target=____)
    h_adc = threading.Thread(target=____)
    
    # lanzamiento de los hilos
    h_ultra.start()


    try:
 
    except KeyboardInterrupt:
        print("\nParando...")
    
    
    #joins
    print("Fin.")

if __name__ == "__main__":
    main()
