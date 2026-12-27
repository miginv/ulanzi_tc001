#!/bin/bash
# Sube el firmware del TC001 a la placa por ampy. Uso: ./subir_tc001.sh [puerto]
AMPY=/Users/miguel/Library/Python/3.11/bin/ampy
PORT=${1:-$(ls /dev/cu.usbserial* /dev/cu.wchusbserial* /dev/cu.SLAB_USBtoUART 2>/dev/null | head -1)}
if [ -z "$PORT" ]; then echo "ERROR: no encuentro el TC001 (CH340). Conéctalo o pasa el puerto."; exit 1; fi
echo "Puerto: $PORT"
cd "$(dirname "$0")"
for f in *.py; do echo "  $f"; $AMPY -p "$PORT" put "$f" "$f"; done
[ -f config.json ] && { echo "  config.json"; $AMPY -p "$PORT" put config.json config.json; } || echo "  (sin config.json: se configura por portal cautivo)"
echo "  ICONS/"; for g in ICONS/*.gif; do $AMPY -p "$PORT" put "$g" "$g"; done
echo "Reiniciando..."; $AMPY -p "$PORT" reset
echo "Listo."
