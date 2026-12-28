import threading
from queue import Empty
from motor_sim import Ordinary_Car

def motor_controller(cmd_queue, stop_event):
    car = Ordinary_Car()
    speed = 2000
    try:
        while not stop_event.is_set():
            try:
                cmd = cmd_queue.get(timeout=0.2)
            except Empty:
                continue

            if cmd == "FORWARD":
                car.set_motor_model(speed, speed, speed, speed)
            elif cmd == "BACKWARD":
                car.set_motor_model(-speed, -speed, -speed, -speed)
            elif cmd == "LEFT":
                car.set_motor_model(-speed, -speed, speed, speed)
            elif cmd == "RIGHT":
                car.set_motor_model(speed, speed, -speed, -speed)
            elif cmd == "STOP":
                car.set_motor_model(0, 0, 0, 0)

            cmd_queue.task_done()
    finally:
        car.close()

def start_motor_thread(cmd_queue, stop_event):
    t = threading.Thread(target=motor_controller, args=(cmd_queue, stop_event))
    t.start()
    return t
