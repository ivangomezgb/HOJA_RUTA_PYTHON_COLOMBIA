# ============================================================
# Fase 3 · Tema 3 · Proyecto P3.A — Patrones de líneas
# Reto #4 del libro: Learn Python Visually (Tristan Bunn)
#
# Concepto: for, range(), operador módulo (%), if/else en bucle.
#
# Tres patrones distintos en una sola pantalla dividida.
# Pulsa cualquier tecla para ver la pantalla limpia de cada
# patrón por separado (cicla entre ellos).
# ============================================================

patron_actual = [0]   # lista para mutabilidad en keyPressed


def setup():
    size(720, 340)
    noLoop()


def draw():
    background(250)

    # División en tres paneles iguales
    ancho_panel = width / 3.0

    # Bordes de separación
    stroke(210)
    strokeWeight(1)
    line(ancho_panel, 0, ancho_panel, height)
    line(ancho_panel * 2, 0, ancho_panel * 2, height)

    _patron_alturas(0, 0, ancho_panel, height)
    _patron_abanico(ancho_panel, 0, ancho_panel, height)
    _patron_alternado(ancho_panel * 2, 0, ancho_panel, height)

    # Etiquetas
    noStroke()
    fill(80)
    textSize(11)
    textAlign(CENTER, BOTTOM)
    text("Patrón 1 — Alturas crecientes", ancho_panel / 2, height - 6)
    text("Patrón 2 — Abanico",           ancho_panel * 1.5, height - 6)
    text("Patrón 3 — Alternancia",       ancho_panel * 2.5, height - 6)


# --- los tres patrones --------------------------------------

def _patron_alturas(ox, oy, w, h):
    """Patrón 1: líneas verticales con altura creciente."""
    paso = 14
    stroke(40, 90, 180)
    strokeWeight(3)
    n = int(w / paso)
    for i in range(n):
        x = ox + paso / 2 + i * paso
        alto = map(i, 0, n - 1, 10, h - 30)
        line(x, oy + h - 24, x, oy + h - 24 - alto)


def _patron_abanico(ox, oy, w, h):
    """Patrón 2: líneas que irradian desde un punto central inferior."""
    origen_x = ox + w / 2
    origen_y = oy + h - 24
    n = 28
    stroke(200, 80, 40)
    strokeWeight(2)
    for i in range(n):
        # Distribuir los extremos superiores de izquierda a derecha
        x_top = ox + map(i, 0, n - 1, 8, w - 8)
        y_top = oy + 20
        line(origen_x, origen_y, x_top, y_top)


def _patron_alternado(ox, oy, w, h):
    """Patrón 3: líneas de dos colores y largos alternados (módulo)."""
    paso = 14
    n = int(w / paso)
    strokeWeight(5)
    for i in range(n):
        x = ox + paso / 2 + i * paso
        if i % 2 == 0:
            stroke(30, 150, 90)
            y1 = oy + h * 0.2
            y2 = oy + h * 0.8
        else:
            stroke(220, 170, 30)
            y1 = oy + h * 0.35
            y2 = oy + h * 0.65
        line(x, y1 - 20, x, y2 - 20)
