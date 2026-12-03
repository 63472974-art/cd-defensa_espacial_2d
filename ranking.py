# ranking.py
# STELLAR ASSAULT - Ranking TOP 10.
import json
from datetime import datetime
from pathlib import Path
from config import TOP

RUTA = Path(__file__).resolve().parent / "ranking.json"

def nombre_valido(texto):
    """Valida un alias de 3 a 15 caracteres."""
    limpio = " ".join(str(texto).split())
    if 3 <= len(limpio) <= 15 and all(c.isalnum() or c == " " for c in limpio):
        return limpio
    return None

def ordenar(datos):
    """Ordena por mayor puntuación, mayor oleada y fecha más antigua."""
    return sorted(
        datos,
        key=lambda d: (-d["puntos"], -d["oleada"], d["fecha"])
    )[:TOP]

def leer(ruta=RUTA):
    """Lee el ranking guardado en JSON."""
    try:
        datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
        if not isinstance(datos, list):
            return []
        validos = []
        for d in datos:
            if not isinstance(d, dict):
                continue
            if (
                nombre_valido(d.get("nombre", "")) is not None
                and type(d.get("puntos")) is int
                and d["puntos"] >= 0
                and type(d.get("oleada")) is int
                and d["oleada"] >= 1
                and isinstance(d.get("fecha"), str)
            ):
                validos.append(d)
        return ordenar(validos)
    except (OSError, ValueError, TypeError):
        return []

def registrar(nombre, puntos, oleada, ruta=RUTA):
    """Registra una partida finalizada."""
    alias = nombre_valido(nombre)
    if (
        alias is None
        or type(puntos) is not int
        or puntos < 0
        or type(oleada) is not int
        or oleada < 1
    ):
        return False

    datos = leer(ruta)
    datos.append({
        "nombre": alias,
        "puntos": puntos,
        "oleada": oleada,
        "fecha": datetime.now().isoformat(timespec="seconds")
    })
    try:
        ruta = Path(ruta)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        temporal = ruta.with_suffix(".tmp")
        temporal.write_text(
            json.dumps(ordenar(datos), ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        temporal.replace(ruta)
        return True
    except OSError:
        return False