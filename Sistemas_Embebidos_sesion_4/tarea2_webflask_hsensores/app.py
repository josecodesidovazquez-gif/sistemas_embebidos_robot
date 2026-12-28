import threading
from queue import Queue
from flask import Flask, request, redirect, url_for, render_template_string

from sensor_threads import start_all

app = Flask(__name__)

# Estado compartido (sensores)
state = {"ultra": None, "adc": None}

# lock stop_event
...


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
  <h2>Monitorización Robot</h2>

  <div class="panel">
    <div class="box">
      <h3>Sensores</h3>
      <p>Ultrasonic: <b>{{ ultra }}</b> cm</p>
      <p>ADC (ch0): <b>{{ adc }}</b> V</p>
      <p class="small">Último comando: <b>{{ last_cmd }}</b></p>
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


if __name__ == "__main__":
    # ejecutar hilos de sensores
    threads = ...
    try:
        app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)
    finally:
        stop.set()
        # finalizar hilos
        ...
        print("Fin.")
