# generar_recursos.py
# Crea los sprites y el fondo de STELLAR ASSAULT.
from pathlib import Path
import random
import pygame
from config import ANCHO, ALTO

SALIDA = Path(__file__).resolve().parent / "assets" / "imagenes"
SALIDA.mkdir(parents=True, exist_ok=True)
pygame.init()

def guardar(nombre, superficie):
    """Guarda una superficie como imagen PNG."""
    pygame.image.save(superficie, str(SALIDA / nombre))
    print("Generado:", nombre)

def nave():
    """Dibuja la nave principal con estilo arcade."""
    s = pygame.Surface((96, 100), pygame.SRCALPHA)
    pygame.draw.polygon(
        s,
        (108, 60, 223),
        [
            (48, 3), (22, 49), (4, 63),
            (15, 87), (36, 72), (48, 91),
            (60, 72), (81, 87), (92, 63),
            (74, 49)
        ]
    )
    pygame.draw.polygon(
        s,
        (249, 159, 70),
        [
            (48, 11), (34, 52), (23, 67),
            (39, 68), (48, 83), (57, 68),
            (73, 67), (62, 52)
        ]
    )
    pygame.draw.polygon(
        s,
        (52, 194, 243),
        [(48, 10), (42, 38), (48, 58), (54, 38)]
    )
    pygame.draw.circle(s, (175, 255, 115), (48, 55), 9)
    pygame.draw.polygon(s, (255, 77, 139), [(34, 80), (40, 96), (44, 80)])
    pygame.draw.polygon(s, (255, 77, 139), [(52, 80), (56, 96), (62, 80)])
    return s

def enemigo(fuerte=False):
    """Crea dos tipos de naves enemigas."""
    s = pygame.Surface((80, 70), pygame.SRCALPHA)
    if fuerte:
        base = (180, 80, 235)
        borde = (250, 155, 92)
    else:
        base = (75, 214, 92)
        borde = (30, 105, 75)
    pygame.draw.polygon(
        s,
        borde,
        [
            (40, 67), (29, 42), (7, 46),
            (0, 25), (25, 29), (40, 4),
            (55, 29), (80, 25), (73, 46),
            (51, 42)
        ]
    )
    pygame.draw.polygon(
        s,
        base,
        [
            (40, 61), (32, 33), (12, 39),
            (26, 22), (40, 10), (54, 22),
            (68, 39), (48, 33)
        ]
    )
    pygame.draw.circle(s, (255, 220, 120), (40, 36), 9)
    pygame.draw.circle(s, (65, 230, 255), (18, 37), 4)
    pygame.draw.circle(s, (65, 230, 255), (62, 37), 4)
    return s

def meteorito():
    """Genera un meteorito con superficie irregular."""
    s = pygame.Surface((72, 72), pygame.SRCALPHA)
    pygame.draw.polygon(
        s,
        (60, 65, 92),
        [
            (21, 5), (48, 3), (68, 23),
            (61, 50), (44, 68), (17, 63),
            (3, 40), (7, 19)
        ]
    )
    pygame.draw.polygon(
        s,
        (151, 151, 181),
        [
            (20, 11), (47, 9), (60, 24),
            (54, 46), (42, 61), (18, 55),
            (10, 35)
        ]
    )
    pygame.draw.circle(s, (65, 74, 105), (24, 28), 10)
    pygame.draw.circle(s, (89, 96, 124), (47, 43), 7)
    pygame.draw.polygon(s, (194, 196, 220), [(15, 18), (30, 10), (25, 24)])
    return s

def fondo():
    """Crea un fondo vertical con nebulosas y estrellas."""
    s = pygame.Surface((ANCHO, ALTO))
    rng = random.Random(2026)
    for y in range(ALTO):
        p = y / ALTO
        color = (int(5 + 14 * p), int(10 + 5 * p), int(31 + 24 * p))
        pygame.draw.line(s, color, (0, y), (ANCHO, y))
    nebulosa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    datos = [
        (100, 170, 165, (85, 35, 166, 22)),
        (450, 440, 180, (20, 110, 185, 23)),
        (270, 610, 150, (158, 45, 105, 19)),
    ]
    for x, y, radio, color in datos:
        pygame.draw.circle(nebulosa, color, (x, y), radio)
    s.blit(nebulosa, (0, 0))
    for _ in range(220):
        x = rng.randrange(ANCHO)
        y = rng.randrange(ALTO)
        brillo = rng.randint(110, 255)
        pygame.draw.circle(
            s,
            (brillo, brillo, min(255, brillo + 12)),
            (x, y),
            rng.choice((1, 1, 1, 2))
        )
    return s

guardar("nave.png", nave())
guardar("enemigo.png", enemigo())
guardar("enemigo_fuerte.png", enemigo(True))
guardar("meteorito.png", meteorito())
guardar("fondo.png", fondo())
pygame.quit()