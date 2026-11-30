# ============================================================
# Fase 3 · Tema 1 · Proyecto P1.B — Autorretrato geométrico
#
# Concepto: composición libre con primitivas 2D, múltiples
# notaciones de color, curvas, variables parametrizadas.
#
# Este sketch representa una escena de escritorio/oficina.
# Para personalizarlo: cambia los parámetros de la sección
# "PARÁMETROS" y el bloque draw() se adapta.
# ============================================================

# --- parámetros de la composición ---------------------------
FONDO        = '#1E2A3A'     # color de fondo (hexadecimal)
COLOR_MESA   = (80, 55, 40)  # RGB: madera oscura
COLOR_PC     = (200, 200, 200, 230)  # RGBA: pantalla con transparencia
COLOR_TAZA   = '#C0392B'     # hexadecimal: taza roja
COLOR_PLANTA = (40, 160, 80) # RGB: verde planta
ALTO_MESA    = 0.62          # fracción del alto del lienzo


def setup():
    size(700, 480)
    noLoop()


def draw():
    background(FONDO)
    y_mesa = height * ALTO_MESA

    _dibujar_fondo(y_mesa)
    _dibujar_monitor(y_mesa)
    _dibujar_teclado(y_mesa)
    _dibujar_taza(y_mesa)
    _dibujar_planta(y_mesa)
    _dibujar_mesa(y_mesa)
    _dibujar_lampara(y_mesa)


# --- funciones de dibujo ------------------------------------

def _dibujar_fondo(y_mesa):
    """Pared y suelo."""
    # Pared con gradiente simulado usando rectángulos
    for i in range(20):
        inter = map(i, 0, 20, 30, 50)
        fill(inter, inter + 10, inter + 25)
        rect(0, i * (y_mesa / 20), width, y_mesa / 20 + 1)
    fill(50, 35, 25)
    rect(0, y_mesa, width, height - y_mesa)


def _dibujar_mesa(y_mesa):
    """Superficie de la mesa."""
    fill(*COLOR_MESA)
    noStroke()
    rect(0, y_mesa, width, 18)
    # Patas
    fill(60, 40, 28)
    rect(40, y_mesa + 18, 22, height - y_mesa - 18)
    rect(width - 62, y_mesa + 18, 22, height - y_mesa - 18)


def _dibujar_monitor(y_mesa):
    """Monitor + pantalla + código falso."""
    # Soporte
    fill(80, 80, 85)
    noStroke()
    rect(width / 2 - 6, y_mesa - 55, 12, 55)
    ellipse(width / 2, y_mesa, 60, 8)

    # Carcasa
    fill(40, 40, 45)
    stroke(60)
    strokeWeight(2)
    rect(width / 2 - 150, y_mesa - 270, 300, 210, 6, 6, 0, 0)

    # Pantalla
    fill(*COLOR_PC)
    noStroke()
    rect(width / 2 - 138, y_mesa - 260, 276, 190)

    # Líneas de "código" en la pantalla
    stroke(0, 255, 120, 180)
    strokeWeight(2)
    sangrias = [0, 16, 32, 16, 0, 16, 32]
    for i, s in enumerate(sangrias):
        largo = int(random(60, 200))
        line(width / 2 - 130 + s, y_mesa - 245 + i * 23,
             width / 2 - 130 + s + largo, y_mesa - 245 + i * 23)
    noStroke()


def _dibujar_teclado(y_mesa):
    """Teclado con teclas individuales."""
    fill(50, 50, 55)
    noStroke()
    rect(width / 2 - 120, y_mesa - 30, 240, 22, 4)
    fill(70, 70, 75)
    cols, filas = 12, 2
    tw, th = 16, 7
    for f in range(filas):
        for c in range(cols):
            rect(width / 2 - 112 + c * (tw + 2),
                 y_mesa - 26 + f * (th + 2), tw, th, 2)


def _dibujar_taza(y_mesa):
    """Taza de café con vapor usando curvas."""
    cx = width / 2 + 220
    cy = y_mesa - 10

    # Cuerpo de la taza
    fill(COLOR_TAZA)
    noStroke()
    beginShape()
    vertex(cx - 22, cy - 38)
    vertex(cx + 22, cy - 38)
    vertex(cx + 18, cy)
    vertex(cx - 18, cy)
    endShape(CLOSE)

    # Asa
    noFill()
    stroke(COLOR_TAZA)
    strokeWeight(4)
    arc(cx + 22, cy - 20, 22, 24, -HALF_PI, HALF_PI)

    # Borde superior
    fill(255, 80, 80)
    noStroke()
    ellipse(cx, cy - 38, 44, 10)

    # Platillo
    fill(200, 180, 160)
    ellipse(cx, cy + 2, 56, 10)

    # Vapor: curvas Bézier
    noFill()
    stroke(220, 220, 220, 160)
    strokeWeight(2)
    for dx in [-8, 0, 8]:
        bezier(cx + dx, cy - 44,
               cx + dx - 6, cy - 58,
               cx + dx + 6, cy - 70,
               cx + dx, cy - 84)
    noStroke()


def _dibujar_planta(y_mesa):
    """Planta en maceta usando formas libres."""
    cx = 95
    cy = y_mesa

    # Maceta
    fill(160, 90, 50)
    noStroke()
    beginShape()
    vertex(cx - 22, cy)
    vertex(cx + 22, cy)
    vertex(cx + 16, cy - 35)
    vertex(cx - 16, cy - 35)
    endShape(CLOSE)
    fill(140, 75, 40)
    rect(cx - 24, cy - 40, 48, 8, 3)

    # Tierra
    fill(60, 40, 20)
    ellipse(cx, cy - 37, 40, 8)

    # Tallos y hojas con curvas
    stroke(*COLOR_PLANTA)
    strokeWeight(3)
    noFill()
    # Tallo central
    bezier(cx, cy - 40, cx - 5, cy - 70, cx + 5, cy - 90, cx, cy - 110)
    # Hojas
    for angulo, lado in [(-40, -1), (30, 1), (-20, 1)]:
        rad = radians(angulo)
        bx = cx + lado * 30
        fill(40, 160, 80, 200)
        stroke(*COLOR_PLANTA)
        strokeWeight(1)
        beginShape()
        vertex(cx, cy - 60)
        bezierVertex(bx - lado * 10, cy - 80,
                     bx + lado * 5, cy - 90,
                     bx, cy - 75)
        bezierVertex(bx - lado * 5, cy - 65,
                     cx + lado * 5, cy - 55,
                     cx, cy - 60)
        endShape(CLOSE)
    noStroke()


def _dibujar_lampara(y_mesa):
    """Lámpara de escritorio."""
    bx = 100
    by = y_mesa

    # Base
    fill(200, 200, 200)
    noStroke()
    ellipse(bx, by, 50, 10)

    # Brazo
    stroke(180, 180, 180)
    strokeWeight(5)
    line(bx, by, bx + 30, by - 80)
    line(bx + 30, by - 80, bx + 10, by - 150)

    # Pantalla
    noStroke()
    fill(240, 220, 120)
    beginShape()
    vertex(bx + 10, by - 150)
    vertex(bx - 20, by - 120)
    vertex(bx + 10, by - 110)
    vertex(bx + 40, by - 120)
    endShape(CLOSE)

    # Halo de luz
    fill(255, 245, 180, 30)
    noStroke()
    ellipse(bx + 10, by - 80, 90, 60)
