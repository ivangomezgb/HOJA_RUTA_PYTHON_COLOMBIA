# ============================================================
# Fase 3 · Tema 3 · Proyecto P3.B — Mosaico de teselas de Truchet
#
# Concepto: bucles anidados, random(), if/else, rejilla.
#
# Teclas:
#   ESPACIO  — nueva semilla aleatoria (nuevo mosaico)
#   S        — guarda una imagen del mosaico actual
#   1 / 2 / 3 — cambia entre tres paletas de color
# ============================================================

CELDA   = 60     # tamaño de cada tesela en píxeles
GROSOR  = 6      # grosor del trazo

PALETAS = [
    ((245, 246, 250), (30,  60, 120)),   # blanco / azul
    (( 20,  20,  30), (255,153,   0)),   # oscuro / naranja
    ((245, 240, 230), (120,  40,  20)),   # crema  / terracota
]

semilla      = [0]
paleta_idx   = [0]
frame_count_ = [0]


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

    cols = width  // CELDA
    filas = height // CELDA

    for fila in range(filas):
        for col in range(cols):
            x = col  * CELDA
            y = fila * CELDA
            _tesela(x, y, CELDA)

    _dibujar_hud()


def _tesela(x, y, tam):
    """Dibuja una tesela de Truchet eligiendo aleatoriamente entre
    dos variantes: arcos que unen lados opuestos del cuadrado."""
    if random(1) < 0.5:
        # Variante A: arcos en esquinas superior-izquierda e inferior-derecha
        arc(x,       y,       tam, tam,        0,    HALF_PI)
        arc(x + tam, y + tam, tam, tam,    PI, PI + HALF_PI)
    else:
        # Variante B: arcos en esquinas superior-derecha e inferior-izquierda
        arc(x + tam, y,       tam, tam, HALF_PI,        PI)
        arc(x,       y + tam, tam, tam, PI + HALF_PI, TWO_PI)


def _dibujar_hud():
    fondo, _ = PALETAS[paleta_idx[0]]
    noStroke()
    fill(*fondo)
    rect(0, height - 28, width, 28)
    fill(120)
    textSize(11)
    textAlign(LEFT, CENTER)
    text("ESPACIO: nuevo  |  1/2/3: paleta  |  S: guardar", 10, height - 14)
    textAlign(RIGHT, CENTER)
    text("semilla: " + str(semilla[0]), width - 10, height - 14)


def keyPressed():
    if key == ' ':
        semilla[0] = int(random(9999))
        redraw()
    elif key == 's' or key == 'S':
        saveFrame("truchet-####.png")
    elif key == '1':
        paleta_idx[0] = 0; redraw()
    elif key == '2':
        paleta_idx[0] = 1; redraw()
    elif key == '3':
        paleta_idx[0] = 2; redraw()
