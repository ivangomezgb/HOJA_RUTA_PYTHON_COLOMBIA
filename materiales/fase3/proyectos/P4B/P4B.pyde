# ============================================================
# Fase 3 · Tema 4 · Proyecto P4.B — Jardín modular / Lissajous
#
# Concepto: def con return, keyword arguments, funciones en bucles.
#
# Teclas:
#   J — Jardín modular (función flor() llamada en bucle)
#   L — Curvas de Lissajous (función punto_lissajous() con return)
#   S — guardar imagen
# ============================================================

modo = ['jardin']   # 'jardin' o 'lissajous'


def setup():
    size(700, 520)
    noLoop()
    randomSeed(42)


def draw():
    if modo[0] == 'jardin':
        _dibujar_jardin()
    else:
        _dibujar_lissajous()


# ============================================================
# OPCIÓN A — JARDÍN MODULAR
# ============================================================

def flor(x, y, petalos=6, radio=40, color=(255, 153, 0)):
    """Dibuja una flor centrada en (x, y).
    Parámetros:
        x, y    — posición del centro
        petalos — número de pétalos (int)
        radio   — radio del pétalo en px
        color   — tupla RGB del pétalo
    """
    noStroke()
    # Pétalos: círculos distribuidos en corona
    for i in range(petalos):
        ang = TWO_PI * i / petalos
        px = x + cos(ang) * radio * 0.55
        py = y + sin(ang) * radio * 0.55
        fill(*color, 200)
        ellipse(px, py, radio, radio)
    # Centro
    fill(255, 240, 180)
    ellipse(x, y, radio * 0.45, radio * 0.45)


def _dibujar_jardin():
    background(15, 30, 20)

    # Suelo
    noStroke()
    fill(20, 45, 25)
    rect(0, height * 0.72, width, height * 0.28)

    # Flores en el jardín
    randomSeed(7)
    flores = [
        # (x, y, petalos=, radio=, color=)
        dict(x=100, y=360, petalos=5,  radio=55, color=(255, 80,  80)),
        dict(x=220, y=330, petalos=8,  radio=45, color=(255, 200,  0)),
        dict(x=350, y=370, petalos=6,  radio=60, color=(80,  180, 255)),
        dict(x=470, y=345, petalos=7,  radio=50, color=(180,  80, 255)),
        dict(x=590, y=360, petalos=9,  radio=40, color=(60,  230, 130)),
        dict(x=160, y=410, petalos=5,  radio=35, color=(255, 153,   0)),
        dict(x=290, y=415, petalos=10, radio=30, color=(255,  80, 180)),
        dict(x=420, y=405, petalos=6,  radio=38, color=(255, 220,  80)),
        dict(x=540, y=400, petalos=7,  radio=42, color=(80,  200, 255)),
        dict(x=650, y=370, petalos=8,  radio=48, color=(255, 120,  60)),
    ]

    for f in flores:
        # Tallo
        stroke(50, 140, 60)
        strokeWeight(3)
        line(f['x'], f['y'] + f['radio'] * 0.2,
             f['x'] + random(-15, 15), height * 0.72)
        noStroke()
        # Flor con keyword arguments
        flor(x=f['x'], y=f['y'],
             petalos=f['petalos'], radio=f['radio'], color=f['color'])

    _titulo("Jardin modular — tecla L: ver Lissajous")


# ============================================================
# OPCIÓN B — CURVAS DE LISSAJOUS
# ============================================================

def punto_lissajous(t, A, B, a, b, delta=0):
    """Calcula un punto (x, y) en la curva de Lissajous.
    Parámetros:
        t     — parámetro de la curva (0 a TWO_PI)
        A, B  — amplitud horizontal y vertical
        a, b  — frecuencias (enteros)
        delta — desfase
    Devuelve:
        (x, y) — coordenada del punto
    """
    x = A * sin(a * t + delta)
    y = B * sin(b * t)
    return (x, y)


def _dibujar_lissajous():
    background(10, 12, 25)

    # Parámetros de las seis curvas en pantalla
    curvas = [
        dict(A=100, B=100, a=1, b=2, delta=0,           color=(255, 80,  80), grosor=2),
        dict(A=100, B=100, a=1, b=3, delta=HALF_PI,     color=(255, 200,  0), grosor=2),
        dict(A=100, B=100, a=2, b=3, delta=PI/4,        color=( 80, 180, 255), grosor=2),
        dict(A=100, B=100, a=3, b=4, delta=0,           color=(180,  80, 255), grosor=1.5),
        dict(A=100, B=100, a=3, b=5, delta=HALF_PI,     color=( 60, 220, 130), grosor=1.5),
        dict(A=100, B=100, a=5, b=6, delta=PI/6,        color=(255, 153,   0), grosor=1.5),
    ]

    posiciones = [
        (175, 160), (350, 160), (525, 160),
        (175, 360), (350, 360), (525, 360),
    ]

    N = 600   # puntos por curva

    for (cx, cy), params in zip(posiciones, curvas):
        stroke(*params['color'])
        strokeWeight(params['grosor'])
        noFill()

        puntos = []
        for i in range(N + 1):
            t = TWO_PI * i / N
            # Llamada con keyword arguments
            x, y = punto_lissajous(t=t, A=params['A'], B=params['B'],
                                    a=params['a'],  b=params['b'],
                                    delta=params['delta'])
            puntos.append((cx + x, cy + y))

        # Dibujar la curva uniendo los puntos consecutivos
        beginShape()
        for px, py in puntos:
            vertex(px, py)
        endShape(CLOSE)

        # Etiqueta de frecuencias
        noStroke()
        fill(200)
        textSize(10)
        textAlign(CENTER, TOP)
        text("a=%d b=%d" % (params['a'], params['b']), cx, cy + 108)

    _titulo("Curvas de Lissajous — tecla J: ver Jardin")


# --- utilidades comunes -------------------------------------

def _titulo(txt):
    noStroke()
    fill(180)
    textSize(12)
    textAlign(CENTER, BOTTOM)
    text(txt, width / 2, height - 6)


def keyPressed():
    if key in ('l', 'L'):
        modo[0] = 'lissajous'; redraw()
    elif key in ('j', 'J'):
        modo[0] = 'jardin'; redraw()
    elif key in ('s', 'S'):
        saveFrame("p4b-####.png")
