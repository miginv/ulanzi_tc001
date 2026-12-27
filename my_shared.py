BRIGHTNESS = 0.3
GIF_BRIGHTNESS = 0.6
MESSAGE_QUEUE_MAX = 4
MATRIX_TILES = 17  # 4=cuatro 8x8 en zigzag, 1=32x8 zigzag, 17=32x8 con 33 LEDs/fila (1=única, 7=filas sin última)
TEXT_LINE = 1  # Línea donde se muestra el texto: 0 (más baja), 1, 2, 3 (más alta)
HOUR_OFFSET = 2  # Corrección de horas: suma este valor a la hora obtenida (ej: 2 para que muestre 2 horas más)
BLACK_THRESHOLD = 30  # Umbral para considerar un píxel como negro en GIF: si max(R,G,B) < BLACK_THRESHOLD, se ignora
FIRMWARE_VERSION = "1.0.2"  # Versión actual del firmware
# OTA desde el repo PROPIO del TC001 (no el genérico awtrix_python)
GITHUB_RAW_BASE = "https://raw.githubusercontent.com/miginv/ulanzi_tc001/main/"
UPDATE_URL = GITHUB_RAW_BASE + "version.json"
UPDATE_FILES = ["my_display.py", "my_server.py", "my_network.py", "boot.py",
                "hw_tc001.py", "ajustes_tc001.py", "marcador_disp.py", "marcador_fbm.py",
                "modo_fbm.py", "mensajes_tc001.py", "mensajes_remotos.py", "pub_marcador.py",
                "fbm_http.py", "wifi_portal.py", "font_narrow.py",
                "awtrix_font.py", "awtrix_font_8px.py"]

# Diccionario de iconos LaMetric para tu sistema de energía
# Formato: ID: Lista de 64 colores hexadecimales
# Colores: N=Negro, O=Naranja(Balón), W=Blanco(Red/Tablero), R=Rojo(Aro)
N = "#000000"
O = "#FF4500"
W = "#FFFFFF"
R = "#FF0000"
