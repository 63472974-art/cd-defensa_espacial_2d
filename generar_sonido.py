# generar_sonidos.py
# Genera efectos originales WAV sin descargas.
from pathlib import Path
import math
import random
import struct
import wave

SALIDA = Path(__file__).resolve().parent / "assets" / "sonidos"
SALIDA.mkdir(parents=True, exist_ok=True)
HZ = 22050
random.seed(2026)

def crear(nombre, duracion, tipo):
    """Genera un archivo WAV mono de 16 bits."""
    muestras = bytearray()
    for i in range(int(HZ * duracion)):
        t = i / HZ
        p = t / duracion
        envolvente = (1 - p) ** 1.5
        if tipo == "disparo":
            senal = math.sin(2 * math.pi * (900 - 500 * p) * t) * 0.28
        elif tipo == "impacto":
            senal = random.uniform(-0.4, 0.4)
        elif tipo == "victoria":
            notas = [523, 659, 784, 1046]
            indice = min(3, int(p * 4))
            senal = math.sin(2 * math.pi * notas[indice] * t) * 0.28
        else:
            senal = math.sin(2 * math.pi * (430 - 270 * p) * t) * 0.3

        valor = int(max(-1, min(1, senal * envolvente)) * 32767)
        muestras += struct.pack("<h", valor)

    ruta = SALIDA / (nombre + ".wav")
    with wave.open(str(ruta), "wb") as archivo:
        archivo.setnchannels(1)
        archivo.setsampwidth(2)
        archivo.setframerate(HZ)
        archivo.writeframes(muestras)
    print("Generado:", nombre + ".wav")

for nombre, tiempo in [
    ("disparo", 0.11),
    ("impacto", 0.25),
    ("victoria", 0.8),
    ("derrota", 0.7)
]:
    crear(nombre, tiempo, nombre)