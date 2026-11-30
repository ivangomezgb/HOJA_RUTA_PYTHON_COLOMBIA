# ============================================================
# Fase 3 · Tema 2 · Proyecto P2.A — Cuatro cuadrantes
# Reto #3 del libro: Learn Python Visually (Tristan Bunn)
#
# Concepto: if/elif/else, operadores lógicos (and),
#            detección de región en el plano.
#
# Mueve el ratón sobre el lienzo: el círculo sigue al cursor
# y cambia de color según el cuadrante donde esté.
# ============================================================

# Posiciones de prueba estáticas (descomentar para probar
# sin ratón, útil en presentaciones):
# PRUEBA_X, PRUEBA_Y = 120, 90    # cuadrante R (rojo)
# PRUEBA_X, PRUEBA_Y = 310, 90    # cuadrante B (azul)
# PRUEBA_X, PRUEBA_Y = 120, 270   # cuadrante P (morado)
# PRUEBA_X, PRUEBA_Y = 310, 270   # cuadrante O (naranja)

COLORES_CUADRANTE = {
    'R': (220,  50,  50),
    'B': ( 40, 100, 220),
    'P': (140,  50, 200),
    'O': (240, 140,  20),
}

RADIO_PUNTO = 26
FONDO       = 245


def setup():
    size(460, 360)


def draw():
    background(FONDO)
    cx = width  / 2.0
    cy = height / 2.0

    # Cuadrantes de fondo
    _dibujar_fondo_cuadrantes(cx, cy)

    # Coordenadas activas: ratón o valores de prueba
    px = mouseX
    py = mouseY

    # Decisión de cuadrante con if/elif/else + and
    if px < cx and py < cy:
        letra = 'R'
    elif px >= cx and py < cy:
        letra = 'B'
    elif px < cx and py >= cy:
        letra = 'P'
    else:
        letra = 'O'

    color = COLORES_CUADRANTE[letra]

    # Punto indicador
    noStroke()
    fill(*color)
    ellipse(px, py, RADIO_PUNTO * 2, RADIO_PUNTO * 2)

    # Etiqueta del cuadrante dentro del punto
    fill(255)
    textAlign(CENTER, CENTER)
    textSize(18)
    text(letra, px, py)

    # Ejes divisorios
    stroke(180)
    strokeWeight(1.5)
    line(cx, 0, cx, height)
    line(0, cy, width, cy)

    # Leyenda inferior
    _dibujar_leyenda()


def _dibujar_fondo_cuadrantes(cx, cy):
    """Pinta los cuatro cuadrantes con color muy tenue."""
    datos = [
        ('R', 0,   0,  cx,  cy),
        ('B', cx,  0,  cx,  cy),
        ('P', 0,  cy,  cx,  cy),
        ('O', cx, cy,  cx,  cy),
    ]
    noStroke()
    for letra, x, y, w, h in datos:
        r, g, b = COLORES_CUADRANTE[letra]
        fill(r, g, b, 28)
        rect(x, y, w, h)


def _dibujar_leyenda():
    textSize(12)
    textAlign(LEFT, CENTER)
    noStroke()
    for i, (letra, color) in enumerate(COLORES_CUADRANTE.items()):
        fill(*color)
        ellipse(12 + i * 110, height - 18, 14, 14)
        fill(60)
        text(letra, 22 + i * 110, height - 18)
