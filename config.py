# config.py
# STELLAR ASSAULT - Configuración general.
#
# Aquí se definen la resolución, los colores,
# las vidas, los límites del juego y las oleadas.
# ------------------------------------------
# CONFIGURACIÓN DE PANTALLA
# ------------------------------------------
ANCHO = 540
ALTO = 720
FPS = 60
# Espacio reservado para indicadores y controles.
HUD = 92
PIE = 36
# ------------------------------------------
# COLORES RGB
# ------------------------------------------
BLANCO = (235, 245, 255)
CELESTE = (65, 225, 255)
VIOLETA = (175, 105, 255)
AMARILLO = (255, 215, 75)
ROJO = (255, 85, 115)
VERDE = (70, 240, 155)
FONDO = (6, 9, 29)
# ------------------------------------------
# JUGADOR Y COMBATE
# ------------------------------------------
VIDAS_INICIALES = 3
# Velocidad horizontal de la nave.
VELOCIDAD_NAVE = 355
# Tiempo mínimo entre disparos del jugador.
DISPARO_MS = 210
# Protección después de recibir un impacto.
INVULNERABLE_MS = 1400
# ------------------------------------------
# LÍMITES DE RENDIMIENTO
# ------------------------------------------
# Evitan una cantidad excesiva de objetos.
MAX_ENEMIGOS = 12
MAX_PROYECTILES_ENEMIGOS = 30
MAX_PARTICULAS = 65
# ------------------------------------------
# RANKING
# ------------------------------------------
TOP = 10
# ------------------------------------------
# CINCO NIVELES INICIALES
# ------------------------------------------
NIVELES = [
    {
        "meta": 10,
        "meteorito_ms": 820,
        "enemigo_ms": 0,
        "rapidez": 1.0,
        "resistencia": 1,
    },
    {
        "meta": 15,
        "meteorito_ms": 680,
        "enemigo_ms": 0,
        "rapidez": 1.2,
        "resistencia": 1,
    },
    {
        "meta": 20,
        "meteorito_ms": 620,
        "enemigo_ms": 2100,
        "rapidez": 1.2,
        "resistencia": 1,
    },
    {
        "meta": 25,
        "meteorito_ms": 540,
        "enemigo_ms": 1650,
        "rapidez": 1.4,
        "resistencia": 2,
    },
    {
        "meta": 30,
        "meteorito_ms": 470,
        "enemigo_ms": 1350,
        "rapidez": 1.55,
        "resistencia": 2,
    },
]

def configuracion_oleada(oleada):
    """
    Devuelve la configuración de una oleada.
    Del nivel 1 al 5 se utilizan las
    configuraciones previamente definidas.
    Desde la oleada 6 aumenta la dificultad,
    pero con límites máximos para mantener
    el rendimiento y la jugabilidad.
    """
    if oleada < 1:
        raise ValueError("La oleada comienza en 1")
    # Cinco niveles principales.
    if oleada <= 5:
        return dict(NIVELES[oleada - 1])
    # Calcular dificultad adicional.
    extra = oleada - 5
    return {
        "meta": min(45, 30 + extra * 2),
        "meteorito_ms": max(350, 470 - extra * 18),
        "enemigo_ms": max(920, 1350 - extra * 35),
        "rapidez": min(1.85, 1.55 + extra * 0.04),
        "resistencia": 2,
    }