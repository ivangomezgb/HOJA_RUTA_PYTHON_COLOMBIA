# ============================================================
# Fase 3 · Tema 5 · Proyecto P5.A — Salvapantallas con rebote
# Reto #5 del libro: Learn Python Visually (Tristan Bunn)
#
# Concepto: setup()/draw(), variables globales de estado,
#           rebote en los cuatro bordes, cambio de color.
#
# Teclas:
#   + / -   — aumentar / disminuir velocidad
#   R       — reiniciar posición y color
#   S       — guardar frame
# ============================================================

# --- estado global ------------------------------------------
px = py = 0.0      # posición del centro del logo
vx = vy = 0.0      # velocidad en píxeles por frame
r = g = b = 0      # color actual del logo
ANCHO  = 90        # ancho del logo
ALTO   = 36        # alto del logo


def setup():
    global px, py, vx, vy, r, g, b
    size(700, 460)
    px, py = width / 2.0, height / 2.0
    vx, vy = 4.2, 3.1
    r, g, b = 220, 80, 60
    textAlign(CENTER, CENTER)


def draw():
    global px, py, vx, vy, r, g, b

    # Fondo con rastro leve (no se limpia del todo)
    fill(0, 0, 0, 40)
    noStroke()
    rect(0, 0, width, height)

    # Mover
    px += vx
    py += vy

    # Rebote — se comprueba si el borde del logo tocó la pared
    rebote = False

    if px - ANCHO / 2 <= 0:
        px = ANCHO / 2.0
        vx = abs(vx)
        rebote = True
    elif px + ANCHO / 2 >= width:
        px = width - ANCHO / 2.0
        vx = -abs(vx)
        rebote = True

    if py - ALTO / 2 <= 0:
        py = ALTO / 2.0
        vy = abs(vy)
        rebote = True
    elif py + ALTO / 2 >= height:
        py = height - ALTO / 2.0
        vy = -abs(vy)
        rebote = True

    # Cambio de color al rebotar
    if rebote:
        r, g, b = _color_aleatorio()

    # Dibujar el logo (rectángulo redondeado + texto)
    fill(r, g, b)
    noStroke()
    rect(px - ANCHO / 2, py - ALTO / 2, ANCHO, ALTO, 6)
    fill(255)
    textSize(20)
    text("DVD", px, py)

    # HUD
    _hud()


def _color_aleatorio():
    """Devuelve un color vivo y diferente al negro."""
    while True:
        nr = int(random(80, 255))
        ng = int(random(80, 255))
        nb = int(random(80, 255))
        if nr + ng + nb > 300:   # evita colores muy oscuros
            return nr, ng, nb


def _hud():
    fill(120)
    noStroke()
    textSize(10)
    textAlign(LEFT, BOTTOM)
    text("+/-: velocidad  R: reiniciar  S: guardar", 8, height - 4)
    textAlign(RIGHT, BOTTOM)
    text("vel: %.1f" % sqrt(vx*vx + vy*vy), width - 8, height - 4)


def keyPressed():
    global px, py, vx, vy, r, g, b
    if key == '+':
        vx *= 1.2; vy *= 1.2
    elif key == '-':
        vx *= 0.8; vy *= 0.8
    elif key in ('r', 'R'):
        px, py = width / 2.0, height / 2.0
        vx, vy = 4.2, 3.1
        r, g, b = 220, 80, 60
    elif key in ('s', 'S'):
        saveFrame("dvd-####.png")
