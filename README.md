# STELLAR ASSAULT
Videojuego arcade 2D de supervivencia galáctica,
desarrollado con Python y pygame-ce.

## Características
- Ventana vertical de 540 × 720 píxeles.
- Cinco niveles iniciales.
- Supervivencia desde la oleada 6.
- Meteoritos y naves enemigas.
- Enemigos con seguimiento y separación.
- Disparos dirigidos.
- Tres vidas.
- Efectos gráficos y sonidos.
- Menú principal.
- Registro del nombre del jugador.
- Pausa y reanudación.
- Ranking local TOP 10.

## Instalación
Crear un entorno virtual:
    python -m venv entorno
Activarlo:
    .\entorno\Scripts\Activate.ps1
Instalar dependencias:
    python -m pip install -r requirements.txt

## Generación de recursos
    python generar_recursos.py
    python generar_sonidos.py

## Ejecución
    python main.py

## Controles
- A/D o flechas: movimiento.
- ESPACIO: disparar.
- ESC: pausar o reanudar.
- Ratón: seleccionar botones.

## Ranking
Las diez mejores puntuaciones se guardan
en ranking.json.
El ranking registra el nombre, los puntos
y la mayor oleada alcanzada.

## Pruebas
    python -m unittest discover -s tests -v

## Publicación
La futura versión web utilizará Pygbag.
El ranking compartido será gestionado mediante
una API del docente, independiente del JSON local.