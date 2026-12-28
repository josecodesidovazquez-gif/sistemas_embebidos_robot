import threading, time
from ultrasonic_sim import Ultrasonic
from adc_sim import ADC

def sensor_ultra(state, lock, stop, period=1.0):
    with Ultrasonic() as u:
        while not stop.is_set():
            d = u.get_distance()
            with lock:
                state["ultra"] = d
            stop.wait(period)

def sensor_adc(state, lock, stop, period=0.2):
    a = ADC()
    try:
        while not stop.is_set():
            v = a.read_adc(0)  # canal 0
            with lock:
                state["adc"] = v
            stop.wait(period)
    finally:
        a.close_i2c()

def start_sensor_threads(state, lock, stop, p_ultra=2, p_adc=0.3):
    threads = [
        threading.Thread(target=sensor_ultra, args=(state, lock, stop, p_ultra)),
        threading.Thread(target=sensor_adc,   args=(state, lock, stop, p_adc)),
    ]
    for t in threads: 
        t.start()
        print("iniciando hilos")
    return threads
