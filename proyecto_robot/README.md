# Proyecto Robot Freenove Mecanum — Sistemas Embebidos

Proyecto de la asignatura *Programación de Sistemas Embebidos* (Máster en Mecatrónica).
Robot **Freenove Mecanum Wheel Car Kit** sobre **Raspberry Pi 3B+**.

## Objetivos

1. **Control manual** del robot desde una web servida por la propia Raspberry Pi (Flask).
2. **Modo automático** activable desde un botón de la web.
3. **Sigue-líneas** sobre una línea blanca de 2 cm sobre fondo negro, **rodeando los obstáculos**
   que se coloquen en la línea y volviendo a ella.

## Estructura

```
proyecto_robot/
├── config.py          # Configuración central (SIMULACION, velocidades, pines...)
├── hardware/          # Capa de abstracción: drivers simulados o reales
│   ├── __init__.py    # Elige sim/real según config.SIMULACION
│   └── sim/           # Drivers simulados (misma interfaz que Freenove)
├── requirements.txt
└── README.md
```

## Simulación vs. robot real

- **PC (simulación):** `SIMULACION = True` en `config.py`.
- **Raspberry Pi:** `SIMULACION = False`. Se usan los drivers del repositorio de Freenove
  (`~/Freenove_4WD_Smart_Car_Kit_for_Raspberry_Pi/Code/Server`).

## Instalación

```bash
pip install -r requirements.txt
```

## Estado

- [x] Fase 1: estructura del proyecto
- [ ] Fase 2: drivers simulados (infrarrojos, servo)
- [ ] Fase 3: web de control manual con hilos
- [ ] Fase 4: modo automático
- [ ] Fase 5: sigue-líneas
- [ ] Fase 6: rodeo de obstáculos
- [ ] Fase 7: pruebas en el robot real
