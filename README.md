# Ulanzi TC001 — marcador / mensajes (MicroPython)

Firmware propio del Ulanzi TC001 (ESP32-D0WD, matriz 32x8 WS2812). Independiente del
firmware genérico `awtrix_python`: aquí está el hardware real del TC001 (layout en zigzag,
botones, sensor de luz LDR, batería, sensor temperatura/humedad) y el OTA apunta a este repo.

## Brillo
- **Automático por el sensor de luz** (`ajustes_tc001.py`): con poca luz baja mucho (de noche
  no deslumbra), con mucha luz sube hasta `max`. Curva `gamma` (por defecto 2.5): a más gamma,
  más se aplasta la zona de poca luz hacia el mínimo.
- El escalado de color (`my_display.scale_rgb`) **conserva el tono** al atenuar (redondeo real;
  un naranja ya no se vuelve rojo a brillo bajo).
- Ajustable por API: `GET/POST /api/ajustes` con `{"brillo": {"max":35,"min":1,"luz_oscuro":180,"luz_max":700,"gamma":2.5,"auto":true}}`.

## Grabar en una unidad EN BLANCO
1. Flashear MicroPython en el TC001 (ESP32).
2. `cp config.example.json config.json` y poner el WiFi (o dejarlo y configurarlo por el
   portal cautivo al arrancar).
3. Subir todos los `.py`, la carpeta `ICONS/` y `config.json` con `ampy` (o `subir_tc001.sh`).
4. Reiniciar. WiFi por portal cautivo si no hay credenciales.

## Hardware (pines, en `hw_tc001.py`)
- Matriz WS2812: GPIO32. Zumbador: GPIO15. Botones: izq 26 / centro 27 / der 14 (activos a bajo).
- LDR (luz): GPIO35. Batería: GPIO34. I2C (SHT31/HTU21): SDA 21 / SCL 22.

## OTA
`my_shared.UPDATE_URL` apunta a `version.json` de este repo. Al subir la `version` y empujar
los cambios, el aparato se actualiza solo (nunca toca `my_shared.py` ni `config.json`).

## No se versiona (ver `.gitignore`)
`config.json` (WiFi/token), `ajustes_tc001.json` (incluye la clave del relay) y los ficheros
de estado (`estado.json`, `partidos.json`, etc.).
