# ============================================================
# Fase 3 · Tema 5 · Proyecto P5.B — Reloj analógico
# Reto #6 del libro: Learn Python Visually (Tristan Bunn)
#
# Concepto: setup()/draw(), translate()/rotate(),
#           pushMatrix()/popMatrix(), hour()/minute()/second().
#
# Teclas:
#   D — alterna entre estilo claro y oscuro
#   S — guarda un frame
# ============================================================

estilo_oscuro = [False]


def setup():
    size(480, 480)


def draw():
    oscuro = estilo_oscuro[0]
    fondo  = 20  if oscuro else 245
    primary = 255 if oscuro else 20
    background(fondo)

    cx = width  / 2.0
    cy = height / 2.0
    R  = 190        # radio de la esfera

    _dibujar_esfera(cx, cy, R, oscuro)
    _dibujar_marcas(cx, cy, R, primary)
    _dibujar_manecillas(cx, cy, R, oscuro)
    _dibujar_centro(cx, cy)


# --- componentes del reloj ----------------------------------

def _dibujar_esfera(cx, cy, R, oscuro):
    noStroke()
    # Sombra
    fill(0, 0, 0, 40)
    ellipse(cx + 6, cy + 6, R * 2 + 10, R * 2 + 10)
    # Fondo de la esfera
    if oscuro:
        fill(30, 35, 45)
    else:
        fill(250, 248, 240)
    stroke(100)
    strokeWeight(3)
    ellipse(cx, cy, R * 2, R * 2)
    noStroke()


def _dibujar_marcas(cx, cy, R, primary):
    """Marcas horarias generadas con un bucle."""
    for i in range(60):
        ang = TWO_PI * i / 60 - HALF_PI
        es_hora = (i % 5 == 0)
        largo = 18 if es_hora else 8
        grosor = 3 if es_hora else 1.2

        x_ext = cx + cos(ang) * (R - 8)
        y_ext = cy + sin(ang) * (R - 8)
        x_int = cx + cos(ang) * (R - 8 - largo)
        y_int = cy + sin(ang) * (R - 8 - largo)

        stroke(primary, primary, primary, 200 if es_hora else 120)
        strokeWeight(grosor)
        line(x_int, y_int, x_ext, y_ext)

    # Números de las horas principales
    noStroke()
    textAlign(CENTER, CENTER)
    for h in [12, 3, 6, 9]:
        ang = TWO_PI * h / 12 - HALF_PI
        hx = cx + cos(ang) * (R - 38)
        hy = cy + sin(ang) * (R - 38)
        fill(primary)
        textSize(20)
        text(str(h), hx, hy)


def _dibujar_manecillas(cx, cy, R, oscuro):
    h = hour()   % 12
    m = minute()
    s = second()

    # Ángulos: el 12 está en -HALF_PI (hacia arriba)
    ang_h = map(h * 60 + m, 0, 720,  -HALF_PI, -HALF_PI + TWO_PI)
    ang_m = map(m * 60 + s, 0, 3600, -HALF_PI, -HALF_PI + TWO_PI)
    ang_s = map(s,          0, 60,   -HALF_PI, -HALF_PI + TWO_PI)

    # Manecilla de horas
    _manecilla(cx, cy, ang_h, R * 0.50, 7,
               (80, 80, 90) if oscuro else (50, 50, 60))

    # Manecilla de minutos
    _manecilla(cx, cy, ang_m, R * 0.75, 5,
               (60, 60, 70) if oscuro else (70, 70, 80))

    # Manecilla de segundos (roja)
    _manecilla(cx, cy, ang_s, R * 0.85, 2, (220, 60, 60))
    # Contrapeso del segundero
    _manecilla(cx, cy, ang_s + PI, R * 0.15, 2, (220, 60, 60))


def _manecilla(cx, cy, angulo, largo, grosor, color_rgb):
    """Dibuja una manecilla desde el centro con pushMatrix/popMatrix."""
    pushMatrix()
    translate(cx, cy)
    rotate(angulo)
    stroke(*color_rgb)
    strokeWeight(grosor)
    line(0, 0, largo, 0)
    popMatrix()


def _dibujar_centro(cx, cy):
    """Pivote central."""
    noStroke()
    fill(220, 60, 60)
    ellipse(cx, cy, 14, 14)
    fill(180, 30, 30)
    ellipse(cx, cy, 6, 6)


def keyPressed():
    if key in ('d', 'D'):
        estilo_oscuro[0] = not estilo_oscuro[0]
    elif key in ('s', 'S'):
        saveFrame("reloj-####.png")
