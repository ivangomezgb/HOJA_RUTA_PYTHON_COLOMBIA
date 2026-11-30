# ============================================================
# Fase 3 · Tema 1 · Proyecto P1.A — Arcoíris
# Reto #1 del libro: Learn Python Visually (Tristan Bunn)
#
# Concepto: primitivas 2D, color hexadecimal, arc()
#
# Cómo ejecutar:
#   Processing 3.x/4.x con Python Mode activado.
#   Abre la carpeta P1A y pulsa el botón Run (▶).
# ============================================================

# --- parámetros globales ------------------------------------
COLORES = ['#FF0000', '#FF9900', '#FFFF00',
           '#00CC00', '#0099FF', '#6633FF']
DIAMETRO_MAXIMO = 480   # diámetro de la banda exterior
GROSOR_BANDA    = 44    # anchura de cada banda
MARGEN_INFERIOR = 40    # distancia del centro al borde inferior


def setup():
    size(600, 360)
    noLoop()


def draw():
    background('#E8F4FC')

    # Origen del arcoíris: centro inferior del lienzo
    cx = width / 2.0
    cy = height - MARGEN_INFERIOR

    noStroke()

    # Las bandas se dibujan de mayor a menor, cada una
    # tapando el interior de la anterior.
    for i, color in enumerate(COLORES):
        fill(color)
        d = DIAMETRO_MAXIMO - i * GROSOR_BANDA
        arc(cx, cy, d, d, PI, TWO_PI)

    # Semicírculo blanco interior para cerrar el arco
    fill('#E8F4FC')
    d_interior = DIAMETRO_MAXIMO - len(COLORES) * GROSOR_BANDA
    arc(cx, cy, d_interior, d_interior, PI, TWO_PI)

    # Banda de fondo que oculta la parte inferior de los arcos
    fill('#E8F4FC')
    rect(0, cy, width, height - cy)
