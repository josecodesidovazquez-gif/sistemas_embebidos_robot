import threading
from queue import Queue
from flask import Flask, request, redirect, url_for, render_template_string

from sensor_threads import start_sensor_threads
from motor_threads import start_motor_thread

app = Flask(__name__)

# Estado compartido de sensores
state = {"ultra": None, "adc": None}
lock = ...

# Señal de parada global
stop = ...

# Cola de comandos hacia el hilo de motor
cmd_queue = ...


HTML = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Monitorización + Control</title>
  <meta http-equiv="refresh" content="1">
  <style>
    body { font-family: sans-serif; padding: 20px; }
    .panel { display: flex; gap: 40px; align-items: flex-start; }
    .box { padding: 12px 16px; border: 1px solid #ccc; border-radius: 12px; }
    .pad {
      display: grid;
      grid-template-columns: 80px 80px 80px;
      grid-template-rows: 80px 80px 80px;
      gap: 10px;
      width: max-content;
      margin-top: 10px;
    }
    button {
      font-size: 28px;
      width: 80px; height: 80px;
      border-radius: 12px;
      border: 1px solid #999;
      cursor: pointer;
    }
    .empty { visibility: hidden; }
    .small { color: #555; font-size: 14px; }
  </style>
</head>
<body>
  <h2>Monitorización + Control </h2>

  <div class="panel">
    <div class="box">
      <h3>Sensores</h3>
      <p>Ultrasonic: <b>{{ ultra }}</b> cm</p>
      <p>ADC (ch0): <b>{{ adc }}</b> V</p>
      <p class="small">Último comando: <b>{{ last_cmd }}</b></p>
    </div>

    <div class="box">
      <h3>Control</h3>
      <div class="pad">
        <div class="empty"></div>
        <form method="post" action="/cmd"><button name="action" value="FORWARD">↑</button></form>
        <div class="empty"></div>

        <form method="post" action="/cmd"><button name="action" value="LEFT">←</button></form>
        <form method="post" action="/cmd"><button name="action" value="STOP">■</button></form>
        <form method="post" action="/cmd"><button name="action" value="RIGHT">→</button></form>

        <div class="empty"></div>
        <form method="post" action="/cmd"><button name="action" value="BACKWARD">↓</button></form>
        <div class="empty"></div>
      </div>

      <p class="small">
        Flask solo mete comandos en una Queue. El hilo del motor los ejecuta.
      </p>
    </div>
  </div>
</body>
</html>
"""

@app.get("/")
def home():
    with lock:
        ultra = state["ultra"]
        adc = state["adc"]
    return render_template_string(HTML, ultra=ultra, adc=adc, last_cmd=last_cmd["value"])

@app.post("/cmd")
def cmd():
    action = request.form.get("action", "")
    if action in ...


    return redirect(url_for("home"))

if __name__ == "__main__":
    # 1) Arrancar hilos de sensores (simulados)
    sensor_threads = ...
    # 2) Arrancar hilo del motor (simulado)
    motor_thread = ...

    try:
        app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)
    finally:
        # Parada
        stop...

        # Esperar a que terminen los hilos
        ...

        ...

        print("Fin del programa.")
