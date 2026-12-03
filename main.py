# main.py
# STELLAR ASSAULT - SUPERVIVENCIA GALACTICA.
import asyncio
import random
from pathlib import Path
import pygame
from config import (
    ANCHO,
    ALTO,
    FPS,
    HUD,
    PIE,
    BLANCO,
    CELESTE,
    AMARILLO,
    ROJO,
    VERDE,
    VIOLETA,
    VIDAS_INICIALES,
    DISPARO_MS,
    INVULNERABLE_MS,
    MAX_ENEMIGOS,
    MAX_PROYECTILES_ENEMIGOS,
    configuracion_oleada,
)
from entidades import (
    Nave,
    Bala,
    Meteorito,
    Enemigo,
    Explosion,
)
from interfaz import (
    fuentes,
    texto,
    fondo,
    panel,
    boton,
    hud,
    ranking,
)
from ranking import (
    leer,
    registrar,
    nombre_valido,
)

BASE = Path(__file__).resolve().parent

def sonidos_disponibles():
    """Carga los sonidos si existe salida de audio."""
    resultado = {}
    if not pygame.mixer.get_init():
        return resultado
    for nombre in ("disparo", "impacto", "victoria", "derrota"):
        try:
            ruta = BASE / "assets" / "sonidos" / f"{nombre}.wav"
            resultado[nombre] = pygame.mixer.Sound(str(ruta))
            volumen = 0.18 if nombre == "disparo" else 0.3
            resultado[nombre].set_volume(volumen)
        except (OSError, pygame.error):
            pass
    return resultado

async def main():
    """Función principal de STELLAR ASSAULT."""
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("STELLAR ASSAULT")
    reloj = pygame.time.Clock()
    f = fuentes()

    ruta_fondo = BASE / "assets" / "imagenes" / "fondo.png"
    fondo_png = pygame.image.load(str(ruta_fondo)).convert()
    audio = sonidos_disponibles()

    def sonido(nombre):
        if nombre in audio:
            audio[nombre].play()

    nave = Nave()
    balas = pygame.sprite.Group()
    meteoritos = pygame.sprite.Group()
    enemigos = pygame.sprite.Group()
    balas_enemigas = pygame.sprite.Group()
    explosiones = pygame.sprite.Group()

    estado = "MENU"
    nombre = ""
    escritura = ""
    aviso = ""
    ranking_actual = leer()
    vidas = VIDAS_INICIALES
    puntos = 0
    oleada = 1
    bajas = 0
    segundos = 0.0
    ultimo_tiro = -DISPARO_MS / 1000
    ultimo_meteorito = 0.0
    ultimo_enemigo = 0.0
    inmune_hasta = 0.0
    desplazamiento = 0.0
    guardado = False
    error_guardado = False
    botones = []

    def limpiar():
        for grupo in (balas, meteoritos, enemigos, balas_enemigas, explosiones):
            grupo.empty()

    def iniciar_oleada(numero):
        nonlocal oleada, bajas, estado, ultimo_tiro, ultimo_meteorito, ultimo_enemigo, inmune_hasta
        oleada = numero
        bajas = 0
        limpiar()
        nave.reiniciar()
        ultimo_tiro = segundos - DISPARO_MS / 1000
        ultimo_meteorito = segundos
        ultimo_enemigo = segundos
        inmune_hasta = segundos + 0.8
        estado = "JUGANDO"

    def nueva_partida():
        nonlocal vidas, puntos, segundos, guardado, error_guardado
        vidas = VIDAS_INICIALES
        puntos = 0
        segundos = 0.0
        guardado = False
        error_guardado = False
        iniciar_oleada(1)

    def terminar():
        nonlocal estado, guardado, error_guardado, ranking_actual
        if estado == "DERROTA":
            return
        estado = "DERROTA"
        sonido("derrota")
        if not guardado:
            guardado = True
            error_guardado = not registrar(nombre, puntos, oleada)
            ranking_actual = leer()

    def accion(orden):
        nonlocal estado, escritura, nombre, aviso, ranking_actual
        if orden == "jugar":
            escritura = ""
            aviso = ""
            estado = "NOMBRE"
        elif orden == "iniciar":
            candidato = nombre_valido(escritura)
            if candidato is None:
                aviso = "Nombre: entre 3 y 15 caracteres."
            else:
                nombre = candidato
                nueva_partida()
        elif orden == "ranking":
            ranking_actual = leer()
            estado = "RANKING"
        elif orden == "instrucciones":
            estado = "INSTRUCCIONES"
        elif orden == "menu":
            limpiar()
            estado = "MENU"
        elif orden == "continuar" and estado == "PAUSA":
            estado = "JUGANDO"
        elif orden == "siguiente" and estado == "ENTRE_OLEADAS":
            iniciar_oleada(oleada + 1)
        elif orden == "reiniciar":
            nueva_partida()
        elif orden == "salir":
            return False
        return True

    def agregar_boton(orden, etiqueta, y):
        rectangulo = boton(pantalla, etiqueta, y, f["normal"])
        botones.append((orden, rectangulo))

    ejecutando = True
    while ejecutando:
        dt = min(reloj.tick(FPS) / 1000.0, 0.05)
        botones_anteriores = tuple(botones)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                for orden, rect in botones_anteriores:
                    if rect.collidepoint(evento.pos):
                        if accion(orden) is False:
                            ejecutando = False
                        break
            elif evento.type == pygame.KEYDOWN:
                if estado == "NOMBRE":
                    if evento.key == pygame.K_ESCAPE:
                        accion("menu")
                    elif evento.key == pygame.K_BACKSPACE:
                        escritura = escritura[:-1]
                    elif evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        accion("iniciar")
                    elif len(escritura) < 15 and (evento.unicode.isalnum() or evento.unicode == " "):
                        escritura += evento.unicode
                elif evento.key == pygame.K_ESCAPE:
                    if estado == "JUGANDO":
                        estado = "PAUSA"
                    elif estado == "PAUSA":
                        estado = "JUGANDO"
                    elif estado == "MENU":
                        ejecutando = False
                    elif estado in ("RANKING", "INSTRUCCIONES"):
                        accion("menu")
                elif estado == "ENTRE_OLEADAS" and evento.key == pygame.K_SPACE:
                    accion("siguiente")
                elif estado == "DERROTA" and evento.key == pygame.K_r:
                    accion("reiniciar")

        if not ejecutando:
            break

        if estado == "JUGANDO":
            segundos += dt
            desplazamiento = (desplazamiento + 18 * dt) % ALTO
            cfg = configuracion_oleada(oleada)
            teclas = pygame.key.get_pressed()
            nave.update(teclas, dt)

            if teclas[pygame.K_SPACE] and segundos - ultimo_tiro >= DISPARO_MS / 1000:
                balas.add(Bala((nave.rect.centerx, nave.rect.top)))
                ultimo_tiro = segundos
                sonido("disparo")

            if segundos - ultimo_meteorito >= cfg["meteorito_ms"] / 1000:
                meteoritos.add(Meteorito(cfg["rapidez"]))
                ultimo_meteorito = segundos

            if (
                cfg["enemigo_ms"] > 0
                and len(enemigos) < MAX_ENEMIGOS
                and segundos - ultimo_enemigo >= cfg["enemigo_ms"] / 1000
            ):
                carriles = [56, 140, 230, 315, 405, 482]
                random.shuffle(carriles)
                x = max(
                    carriles,
                    key=lambda px: min(
                        (abs(px - e.pos.x) for e in enemigos if e.pos.y < HUD + 110),
                        default=ANCHO
                    )
                )
                enemigos.add(Enemigo(x, oleada, cfg["resistencia"], cfg["rapidez"]))
                ultimo_enemigo = segundos

            vecinos = list(enemigos)
            for enemigo in vecinos:
                enemigo.update(dt, nave.rect, vecinos)
                if (
                    enemigo.alive()
                    and len(balas_enemigas) < MAX_PROYECTILES_ENEMIGOS
                    and enemigo.puede_disparar(segundos)
                ):
                    balas_enemigas.add(Bala(enemigo.rect.midbottom, True, nave.rect.center))

            meteoritos.update(dt)
            balas.update(dt)
            balas_enemigas.update(dt)
            explosiones.update(dt)

            choques_meteoritos = pygame.sprite.groupcollide(meteoritos, balas, True, True)
            for meteorito in choques_meteoritos:
                puntos += 10
                bajas += 1
                explosiones.add(Explosion(meteorito.rect.center))
                sonido("impacto")

            choques_enemigos = pygame.sprite.groupcollide(enemigos, balas, False, True)
            for enemigo, proyectiles in choques_enemigos.items():
                for _ in proyectiles:
                    if not enemigo.alive():
                        break
                    if enemigo.danar():
                        puntos += enemigo.puntos
                        bajas += 1
                        explosiones.add(Explosion(enemigo.rect.center))
                        sonido("impacto")

            if segundos >= inmune_hasta:
                choques = (
                    pygame.sprite.spritecollide(nave, meteoritos, True)
                    + pygame.sprite.spritecollide(nave, enemigos, True)
                    + pygame.sprite.spritecollide(nave, balas_enemigas, True)
                )
                if choques:
                    vidas -= 1
                    inmune_hasta = segundos + INVULNERABLE_MS / 1000
                    explosiones.add(Explosion(nave.rect.center))
                    sonido("impacto")

            if vidas <= 0:
                terminar()
            elif bajas >= cfg["meta"]:
                puntos += 100
                estado = "ENTRE_OLEADAS"
                sonido("victoria")

        fondo(pantalla, fondo_png, desplazamiento)
        botones = []

        if estado == "MENU":
            texto(pantalla, "STELLAR", f["grande"], CELESTE, ANCHO // 2, 110)
            texto(pantalla, "ASSAULT", f["grande"], VIOLETA, ANCHO // 2, 166)
            texto(pantalla, "SUPERVIVENCIA GALACTICA", f["peque"], BLANCO, ANCHO // 2, 242)
            agregar_boton("jugar", "JUGAR", 326)
            agregar_boton("ranking", "RANKING TOP 10", 393)
            agregar_boton("instrucciones", "INSTRUCCIONES", 460)
            agregar_boton("salir", "SALIR", 527)

        elif estado == "NOMBRE":
            panel(pantalla, 162, 392)
            texto(pantalla, "INGRESA TU NOMBRE", f["medio"], CELESTE, ANCHO // 2, 204)
            pygame.draw.rect(pantalla, (25, 42, 90), (74, 292, 392, 58), border_radius=9)
            pygame.draw.rect(pantalla, CELESTE, (74, 292, 392, 58), 2, border_radius=9)
            texto(pantalla, escritura + "_", f["normal"], AMARILLO, ANCHO // 2, 307)
            texto(pantalla, aviso or "3 a 15 caracteres", f["peque"], ROJO if aviso else BLANCO, ANCHO // 2, 372)
            agregar_boton("iniciar", "INICIAR PARTIDA", 430)
            agregar_boton("menu", "VOLVER", 497)

        elif estado == "INSTRUCCIONES":
            panel(pantalla, 112, 470)
            texto(pantalla, "INSTRUCCIONES", f["medio"], CELESTE, ANCHO // 2, 145)
            lineas = [
                "A/D o flechas: mover nave",
                "ESPACIO: disparar",
                "ESC: pausar o continuar",
                "Destruye enemigos y meteoritos",
                "Desde la oleada 6: supervivencia",
                "La partida termina al perder 3 vidas",
                "Solo se registran partidas finalizadas",
            ]
            for i, linea in enumerate(lineas):
                texto(pantalla, linea, f["peque"], BLANCO, ANCHO // 2, 219 + i * 42)
            agregar_boton("menu", "VOLVER", 615)

        elif estado == "RANKING":
            ranking(pantalla, f, ranking_actual)
            agregar_boton("menu", "VOLVER", 634)

        else:
            meteoritos.draw(pantalla)
            enemigos.draw(pantalla)
            balas.draw(pantalla)
            balas_enemigas.draw(pantalla)
            explosiones.draw(pantalla)

            if segundos >= inmune_hasta or int(segundos * 10) % 2 == 0:
                pantalla.blit(nave.image, nave.rect)

            cfg = configuracion_oleada(oleada)
            hud(pantalla, f, nombre, vidas, oleada, puntos, bajas, cfg["meta"])

            if estado == "PAUSA":
                panel(pantalla, 233, 248)
                texto(pantalla, "PAUSA", f["grande"], AMARILLO, ANCHO // 2, 259)
                agregar_boton("continuar", "CONTINUAR", 355)
                agregar_boton("menu", "ABANDONAR PARTIDA", 422)

            elif estado == "ENTRE_OLEADAS":
                panel(pantalla, 211, 299)
                texto(pantalla, "OLEADA COMPLETADA", f["medio"], VERDE, ANCHO // 2, 247)
                texto(pantalla, f"PUNTOS: {puntos}", f["normal"], AMARILLO, ANCHO // 2, 312)
                mensaje = "¡SUPERVIVENCIA INFINITA!" if oleada >= 5 else "SIGUE EL COMBATE"
                texto(pantalla, mensaje, f["peque"], BLANCO, ANCHO // 2, 355)
                agregar_boton("siguiente", "SIGUIENTE OLEADA", 424)

            elif estado == "DERROTA":
                panel(pantalla, 175, 392)
                texto(pantalla, "GAME OVER", f["grande"], ROJO, ANCHO // 2, 205)
                texto(pantalla, f"JUGADOR: {nombre}", f["normal"], BLANCO, ANCHO // 2, 285)
                texto(pantalla, f"OLEADA: {oleada}", f["normal"], CELESTE, ANCHO // 2, 328)
                texto(pantalla, f"PUNTOS: {puntos}", f["medio"], AMARILLO, ANCHO // 2, 365)
                if error_guardado:
                    texto(pantalla, "No se pudo guardar el ranking", f["peque"], ROJO, ANCHO // 2, 410)
                agregar_boton("reiniciar", "VOLVER A JUGAR", 444)
                agregar_boton("menu", "MENU PRINCIPAL", 508)

        pygame.display.flip()
        await asyncio.sleep(0)

    pygame.quit()

if __name__ == "__main__":
    asyncio.run(main())