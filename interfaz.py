# interfaz.py
# STELLAR ASSAULT - Interfaz gráfica.
import pygame
from config import (
    ANCHO,
    ALTO,
    HUD,
    PIE,
    CELESTE,
    AMARILLO,
    BLANCO,
    ROJO,
)

def fuentes():
    """Crea las fuentes utilizadas en la interfaz."""
    return {
        "grande": pygame.font.Font(None, 64),
        "medio": pygame.font.Font(None, 38),
        "normal": pygame.font.Font(None, 28),
        "peque": pygame.font.Font(None, 22),
    }

def texto(pantalla, mensaje, fuente, color, centro_x, y):
    """Dibuja texto centrado en una posición horizontal."""
    imagen = fuente.render(str(mensaje), True, color)
    pantalla.blit(imagen, (centro_x - imagen.get_width() // 2, y))

def fondo(pantalla, imagen, desplazamiento):
    """Dibuja el fondo con desplazamiento vertical."""
    y = int(desplazamiento) % ALTO
    pantalla.blit(imagen, (0, y - ALTO))
    pantalla.blit(imagen, (0, y))

def panel(pantalla, y, alto):
    """Dibuja un panel oscuro con borde luminoso."""
    rect = pygame.Rect(25, y, ANCHO - 50, alto)
    capa = pygame.Surface(rect.size, pygame.SRCALPHA)
    capa.fill((10, 20, 55, 235))
    pantalla.blit(capa, rect.topleft)
    pygame.draw.rect(pantalla, CELESTE, rect, 2, border_radius=14)

def boton(pantalla, etiqueta, y, fuente, ancho=360):
    """Dibuja un botón y devuelve su rectángulo."""
    rect = pygame.Rect((ANCHO - ancho) // 2, y, ancho, 50)
    hover = rect.collidepoint(pygame.mouse.get_pos())
    color_fondo = (43, 62, 112) if hover else (17, 34, 75)
    color_borde = AMARILLO if hover else CELESTE
    pygame.draw.rect(pantalla, color_fondo, rect, border_radius=11)
    pygame.draw.rect(pantalla, color_borde, rect, 2, border_radius=11)
    texto(pantalla, etiqueta, fuente, BLANCO, ANCHO // 2, y + 12)
    return rect

def hud(pantalla, f, nombre, vidas, oleada, puntos, progreso, meta):
    """Dibuja los indicadores de la partida."""
    capa = pygame.Surface((ANCHO, HUD), pygame.SRCALPHA)
    capa.fill((5, 12, 37, 245))
    pantalla.blit(capa, (0, 0))
    texto(pantalla, f"JUGADOR: {nombre}", f["peque"], BLANCO, 116, 7)
    texto(pantalla, f"VIDAS: {vidas}", f["normal"], ROJO, 72, 31)
    texto(pantalla, f"OLEADA: {oleada}", f["normal"], CELESTE, ANCHO // 2, 31)
    texto(pantalla, f"{puntos} PTS", f["normal"], AMARILLO, ANCHO - 83, 31)
    texto(pantalla, f"OBJETIVOS {min(progreso, meta)}/{meta}", f["peque"], BLANCO, ANCHO // 2, 68)
    pygame.draw.line(pantalla, CELESTE, (0, HUD), (ANCHO, HUD), 2)
    pygame.draw.rect(pantalla, (7, 15, 38), (0, ALTO - PIE, ANCHO, PIE))
    texto(pantalla, "A/D: MOVER  |  ESPACIO: DISPARAR  |  ESC: PAUSA", f["peque"], BLANCO, ANCHO // 2, ALTO - PIE + 8)

def ranking(pantalla, f, datos):
    """Dibuja los diez mejores resultados."""
    panel(pantalla, 92, 530)
    texto(pantalla, "TOP 10 GALACTICO", f["medio"], AMARILLO, ANCHO // 2, 115)
    texto(pantalla, "POS.      JUGADOR                  PUNTOS", f["peque"], CELESTE, ANCHO // 2, 178)
    if not datos:
        texto(pantalla, "Todavia no hay puntuaciones", f["normal"], BLANCO, ANCHO // 2, 350)
    for i, registro in enumerate(datos[:10]):
        y = 211 + i * 35
        color = AMARILLO if i < 3 else BLANCO
        nombre = registro["nombre"][:15]
        texto(pantalla, f"{i + 1:02}", f["normal"], color, 70, y)
        texto(pantalla, nombre, f["normal"], BLANCO, 240, y)
        texto(pantalla, str(registro["puntos"]), f["normal"], color, 427, y)