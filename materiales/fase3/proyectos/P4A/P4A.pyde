# ============================================================
# Fase 3 · Tema 4 · Proyecto P4.A — Refactorización guiada
#
# Concepto: def, parámetros, funciones llamadas desde bucles.
#
# El mosaico de Truchet (P3.B) refactorizado:
# cada variante de tesela es ahora una función con parámetros.
# Resultado visual idéntico, código modular y extensible.
#
# Teclas: igual que P3.B
# ============================================================

CELDA  = 60
GROSOR = 6

PALETAS = [
    ((245, 246, 250), (30,  60, 120)),
    (( 20,  20,  30), (255, 153,  0)),
    ((245, 240, 230), (120,  40,  20)),
]

semilla    = [0]
paleta_idx = [0]


def setup():
    size(600, 600)
    noLoop()
    semilla[0] = int(random(9999))


def draw():
    fondo, trazo = PALETAS[paleta_idx[0]]
    background(*fondo)
    randomSeed(semilla[0])
    noFill()
    stroke(*trazo)
    strokeWeight(GROSOR)

    cols  = width  // CELDA
    filas = height // CELDA

    for fila in range(filas):
        for col in range(cols):
            x = col  * CELDA
            y = fila * CELDA
            # La decisión sigue aquí; el dibujo va a las funciones
            if random(1) < 0.5:
                tesela_a(x, y, CELDA)
            else:
                tesela_b(x, y, CELDA)

    _hud()


# --- funciones de tesela ------------------------------------

def tesela_a(x, y, tam):
    """Variante A: arcos en esquinas NW-SE."""
    arc(x,       y,       tam, tam,        0,    HALF_PI)
    arc(x + tam, y + tam, tam, tam,    PI, PI + HALF_PI)


def tesela_b(x, y, tam):
    """Variante B: arcos en esquinas NE-SW."""
    arc(x + tam, y,       tam, tam, HALF_PI,        PI)
    arc(x,       y + tam, tam, tam, PI + HALF_PI, TWO_PI)


# --- utilidades ---------------------------------------------

def _hud():
    fondo, _ = PALETAS[paleta_idx[0]]
    noStroke(); fill(*fondo)
    rect(0, height - 28, width, 28)
    fill(120); textSize(11); textAlign(LEFT, CENTER)
    text("ESPACIO: nuevo  |  1/2/3: paleta  |  S: guardar", 10, height - 14)
    textAlign(RIGHT, CENTER)
    text("semilla: " + str(semilla[0]), width - 10, height - 14)


def keyPressed():
    if key == ' ':
        semilla[0] = int(random(9999)); redraw()
    elif key in ('s', 'S'):
        saveFrame("p4a-####.png")
    elif key == '1':
        paleta_idx[0] = 0; redraw()
    elif key == '2':
        paleta_idx[0] = 1; redraw()
    elif key == '3':
        paleta_idx[0] = 2; redraw()
