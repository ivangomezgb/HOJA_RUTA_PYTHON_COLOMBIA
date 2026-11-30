# ============================================================
# Fase 3 · Proyecto Integrador — Ecosistema Generativo Interactivo
# "Acuario nocturno"
#
# Requisitos cubiertos:
#   R1  — >10 elementos gráficos con coordenadas calculadas
#   R2  — dos notaciones de color + transparencia
#   R3  — dos decisiones condicionales con operadores lógicos
#   R4  — bucle anidado (burbuja de fondo)
#   R5  — random() en posición y velocidad de los peces
#   R6  — tres funciones propias; pez_color() usa return
#   R7  — setup()/draw() con estado en variables globales
#   R8  — pushMatrix()/popMatrix() en peces y algas
#   R9  — mouse: asusta peces | tecla P: pausa / C: más cardumen
#   R10 — código comentado; S guarda frame
#
# Teclas:
#   P      — pausa / reanuda la simulación
#   C      — añade 3 peces al cardumen
#   S      — guarda un frame como PNG
#   R      — reinicia el ecosistema
# ============================================================

# --- constantes de diseño -----------------------------------
NUM_PECES_INICIAL = 8
NUM_ALGAS         = 6
FONDO_COLOR       = '#0A1628'     # hex: azul marino muy oscuro
COLOR_ARENA       = (80, 60, 30)
ALTO_ARENA        = 60

# --- estado global ------------------------------------------
peces    = []     # lista de dicts, uno por pez
algas    = []     # lista de dicts, uno por alga
burbujas = []     # lista de dicts, estado de burbujas
pausado  = [False]
t        = [0]    # contador de tiempo (frames)


def setup():
    size(800, 560)
    _inicializar()


def _inicializar():
    """Crea el estado inicial del ecosistema."""
    global peces, algas, burbujas
    randomSeed(42)
    peces    = [_nuevo_pez() for _ in range(NUM_PECES_INICIAL)]
    algas    = [_nueva_alga() for _ in range(NUM_ALGAS)]
    burbujas = [_nueva_burbuja() for _ in range(30)]
    t[0]     = 0


# ============================================================
# DRAW
# ============================================================

def draw():
    if not pausado[0]:
        t[0] += 1

    # Fondo
    background(FONDO_COLOR)

    # Luz submarina desde arriba (gradiente simulado)
    for i in range(12):
        fill(20, 60, 120, 8)
        rect(0, i * (height / 12), width, height / 12 + 1)

    _dibujar_burbujas()
    _dibujar_algas()
    _dibujar_arena()
    _dibujar_peces()
    _dibujar_hud()

    if not pausado[0]:
        _actualizar_peces()
        _actualizar_burbujas()


# ============================================================
# PECES
# ============================================================

def _nuevo_pez():
    """Crea un pez con posición y velocidad aleatorias."""
    return {
        'x':      random(60, width - 60),
        'y':      random(80, height - ALTO_ARENA - 40),
        'vx':     random(-2.5, 2.5) or 1.5,   # evitar vx == 0
        'vy':     random(-0.8, 0.8),
        'tam':    random(28, 55),
        'tipo':   int(random(3)),               # 0, 1 o 2
        'fase':   random(TWO_PI),               # fase de oscilación
        'espant': 0,                            # frames de pánico restantes
    }


def pez_color(tipo, espantado=False):
    """R6: función que DEVUELVE el color según el tipo de pez.
    Si el pez está espantado, el color se aclara.
    """
    paleta = [
        (255, 140,  60),   # naranja
        ( 80, 200, 240),   # azul claro
        (200,  80, 200),   # violeta
    ]
    r, g, b = paleta[tipo % len(paleta)]
    if espantado:
        return (min(r + 80, 255), min(g + 80, 255), min(b + 80, 255))
    return (r, g, b)


def _dibujar_peces():
    for p in peces:
        _dibujar_pez(p)


def _dibujar_pez(p):
    """Dibuja un pez orientado según su dirección de movimiento."""
    espantado = p['espant'] > 0
    cr, cg, cb = pez_color(p['tipo'], espantado)

    pushMatrix()
    translate(p['x'], p['y'])

    # Orientación: girar si nada hacia la izquierda
    if p['vx'] < 0:
        scale(-1, 1)

    # Oscilación vertical del cuerpo
    oscilar = sin(t[0] * 0.12 + p['fase']) * 3
    rotate(radians(oscilar))

    tam = p['tam']

    # Cuerpo
    noStroke()
    fill(cr, cg, cb, 220)
    ellipse(0, 0, tam, tam * 0.55)

    # Cola (triángulo)
    fill(cr, cg, cb, 180)
    triangle(-tam * 0.45, 0,
             -tam * 0.75, -tam * 0.25,
             -tam * 0.75,  tam * 0.25)

    # Aleta dorsal
    fill(cr, cg, cb - 30, 160)
    triangle(0, -tam * 0.25,
             tam * 0.15, -tam * 0.42,
             tam * 0.3, -tam * 0.25)

    # Ojo
    fill(255)
    ellipse(tam * 0.28, -tam * 0.06, tam * 0.15, tam * 0.15)
    fill(20)
    ellipse(tam * 0.30, -tam * 0.06, tam * 0.08, tam * 0.08)

    # Boca
    stroke(cr - 40, cg - 40, cb - 40)
    strokeWeight(1.5)
    noFill()
    arc(tam * 0.46, 0, tam * 0.12, tam * 0.10, -HALF_PI, HALF_PI)
    noStroke()

    popMatrix()


def _actualizar_peces():
    """Mueve los peces y aplica R3: dos decisiones condicionales."""
    for p in peces:
        if p['espant'] > 0:
            p['espant'] -= 1

        p['x'] += p['vx']
        p['y'] += p['vy'] + sin(t[0] * 0.08 + p['fase']) * 0.4

        # R3a: rebote en los bordes laterales y verticales
        limite_y = height - ALTO_ARENA - p['tam'] / 2
        if p['x'] < p['tam'] / 2 or p['x'] > width - p['tam'] / 2:
            p['vx'] = -p['vx']
        if p['y'] < 60 or p['y'] > limite_y:
            p['vy'] = -p['vy']

        # R3b: huir del ratón si está a menos de 90 px
        d = dist(p['x'], p['y'], mouseX, mouseY)
        if d < 90 and d > 0:
            p['espant'] = 40
            fuga = 3.5
            p['vx'] += (p['x'] - mouseX) / d * fuga
            p['vy'] += (p['y'] - mouseY) / d * fuga
            # Limitar velocidad máxima
            vel = sqrt(p['vx']**2 + p['vy']**2)
            if vel > 6:
                p['vx'] = p['vx'] / vel * 6
                p['vy'] = p['vy'] / vel * 6


# ============================================================
# ALGAS  (R8: pushMatrix/popMatrix)
# ============================================================

def _nueva_alga():
    return {
        'x':    random(40, width - 40),
        'alto': random(60, 150),
        'fase': random(TWO_PI),
        'tam':  random(8, 16),
        'color': (int(random(20, 60)), int(random(140, 200)), int(random(40, 90))),
    }


def _dibujar_algas():
    for a in algas:
        _dibujar_alga(a)


def _dibujar_alga(a):
    segmentos = int(a['alto'] / 20)
    base_y = height - ALTO_ARENA

    pushMatrix()
    translate(a['x'], base_y)

    for i in range(segmentos):
        oscil = sin(t[0] * 0.05 + a['fase'] + i * 0.4) * (6 + i * 1.5)
        r, g, b = a['color']
        fill(r, g, b, 200 - i * 15)
        noStroke()
        ellipse(oscil, -i * 22, a['tam'], 22)

    popMatrix()


# ============================================================
# BURBUJAS  (R4: bucle anidado)
# ============================================================

def _nueva_burbuja():
    return {
        'x': random(width),
        'y': random(height),
        'r': random(2, 9),
        'v': random(0.4, 1.2),
    }


def _dibujar_burbujas():
    """R4: doble bucle para cuadrícula de brillo de fondo."""
    noStroke()
    for fila in range(4):
        for col in range(8):
            glow_x = col * (width / 8) + (width / 16)
            glow_y = fila * 100 + 60
            fase_g = sin(t[0] * 0.02 + fila + col) * 0.5 + 0.5
            fill(20, 80, 160, int(fase_g * 12))
            ellipse(glow_x, glow_y, 80, 80)

    # Burbujas flotantes individuales
    stroke(180, 220, 255, 100)
    strokeWeight(1)
    noFill()
    for b in burbujas:
        ellipse(b['x'], b['y'], b['r'] * 2, b['r'] * 2)


def _actualizar_burbujas():
    for b in burbujas:
        b['y'] -= b['v']
        b['x'] += sin(t[0] * 0.04 + b['y'] * 0.05) * 0.5
        if b['y'] < -10:
            b['y'] = height
            b['x'] = random(width)


# ============================================================
# FONDO MARINO
# ============================================================

def _dibujar_arena():
    # Capa de arena
    noStroke()
    fill(*COLOR_ARENA)
    rect(0, height - ALTO_ARENA, width, ALTO_ARENA)

    # Textura: piedras generadas con semilla fija
    pushMatrix()
    randomSeed(7)
    fill(100, 80, 50, 120)
    for i in range(18):
        rx = random(width)
        ry = height - ALTO_ARENA + random(10, ALTO_ARENA - 10)
        rw = random(12, 45)
        ellipse(rx, ry, rw, rw * 0.6)
    randomSeed(millis())   # restaurar aleatoriedad
    popMatrix()

    # Borde superior de la arena con ondulación
    stroke(100, 75, 40, 160)
    strokeWeight(3)
    noFill()
    beginShape()
    for x in range(0, width + 20, 20):
        onda = sin(x * 0.03 + t[0] * 0.02) * 5
        vertex(x, height - ALTO_ARENA + onda)
    endShape()
    noStroke()


# ============================================================
# HUD
# ============================================================

def _dibujar_hud():
    noStroke()
    fill(0, 0, 0, 100)
    rect(0, 0, width, 24)
    fill(200)
    textSize(11)
    textAlign(LEFT, CENTER)
    text("P: pausa  C: +peces  S: guardar  R: reiniciar  |  "
         "Peces: %d  Tiempo: %d" % (len(peces), t[0]), 8, 12)
    if pausado[0]:
        fill(255, 200, 50)
        textAlign(CENTER, CENTER)
        textSize(22)
        text("PAUSADO", width / 2, height / 2)


# ============================================================
# EVENTOS
# ============================================================

def keyPressed():
    if key in ('p', 'P'):
        pausado[0] = not pausado[0]
    elif key in ('c', 'C'):
        for _ in range(3):
            peces.append(_nuevo_pez())
    elif key in ('s', 'S'):
        saveFrame("ecosistema-####.png")
    elif key in ('r', 'R'):
        _inicializar()


def mousePressed():
    """Clic: asusta a todos los peces."""
    for p in peces:
        p['espant'] = 60
