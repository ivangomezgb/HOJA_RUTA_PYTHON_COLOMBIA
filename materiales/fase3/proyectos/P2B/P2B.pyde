# ============================================================
# Fase 3 · Tema 2 · Proyecto P2.B — Termómetro visual
#
# Concepto: if/elif/else con ≥4 rangos, texto en pantalla,
#           validación de valores fuera de rango.
#
# Arrastra el ratón verticalmente para cambiar la temperatura.
# El termómetro, el color y el mensaje responden en tiempo real.
# Rango real del instrumento: -10 °C a 50 °C.
# ============================================================

T_MIN    = -10.0
T_MAX    =  50.0
COLUMNA  = 320     # x del termómetro


def setup():
    size(500, 480)


def draw():
    background(240)

    # Temperatura mapeada al movimiento del ratón (eje Y invertido)
    temperatura = map(mouseY, height - 60, 60, T_MIN, T_MAX)
    temperatura = constrain(temperatura, T_MIN, T_MAX)

    color_actual, etiqueta = _clasificar(temperatura)

    _dibujar_fondo()
    _dibujar_termometro(temperatura, color_actual)
    _dibujar_panel(temperatura, color_actual, etiqueta)
    _dibujar_instruccion()


# --- lógica -------------------------------------------------

def _clasificar(t):
    """Devuelve (color_RGB, etiqueta) según el rango de temperatura."""
    if t < T_MIN or t > T_MAX:
        return (120, 120, 120), "Fuera de rango"
    elif t < 0:
        return ( 40, 120, 220), "Bajo cero"
    elif t < 15:
        return ( 80, 170, 220), "Frío"
    elif t < 25:
        return ( 40, 180, 110), "Templado"
    elif t < 35:
        return (240, 160,  30), "Cálido"
    else:
        return (220,  50,  50), "Muy caliente"


# --- dibujo -------------------------------------------------

def _dibujar_fondo():
    noStroke()
    fill(230)
    rect(0, 0, width, height)


def _dibujar_termometro(t, color_rgb):
    cx = COLUMNA
    y_top    = 60.0
    y_bottom = height - 60.0
    r_tubo   = 14
    r_bulbo  = 28

    # Escala de fondo
    stroke(180)
    strokeWeight(1)
    for grado in range(int(T_MIN), int(T_MAX) + 1, 5):
        y = map(grado, T_MIN, T_MAX, y_bottom, y_top)
        largo = 18 if grado % 10 == 0 else 10
        line(cx - r_tubo - largo, y, cx - r_tubo - 4, y)
        if grado % 10 == 0:
            fill(80)
            noStroke()
            textAlign(RIGHT, CENTER)
            textSize(12)
            text(str(grado) + " C", cx - r_tubo - 24, y)
            stroke(180)
            strokeWeight(1)

    # Tubo exterior (fondo blanco)
    noStroke()
    fill(255)
    rect(cx - r_tubo, y_top, r_tubo * 2, y_bottom - y_top, r_tubo, r_tubo, 0, 0)
    ellipse(cx, y_bottom, r_bulbo * 2, r_bulbo * 2)

    # Líquido coloreado
    y_nivel = map(t, T_MIN, T_MAX, y_bottom, y_top)
    fill(*color_rgb)
    rect(cx - r_tubo + 4, y_nivel, (r_tubo - 4) * 2, y_bottom - y_nivel)
    ellipse(cx, y_bottom, (r_bulbo - 4) * 2, (r_bulbo - 4) * 2)

    # Borde del tubo
    noFill()
    stroke(140)
    strokeWeight(2)
    rect(cx - r_tubo, y_top, r_tubo * 2, y_bottom - y_top, r_tubo, r_tubo, 0, 0)
    ellipse(cx, y_bottom, r_bulbo * 2, r_bulbo * 2)
    noStroke()


def _dibujar_panel(t, color_rgb, etiqueta):
    """Panel derecho con el valor numérico y la etiqueta."""
    px = 30
    py = 120

    fill(*color_rgb)
    rect(px, py, 240, 130, 10)

    fill(255)
    textAlign(CENTER, CENTER)
    textSize(54)
    text("%.1f" % t, px + 120, py + 52)

    textSize(14)
    text("grados Celsius", px + 120, py + 98)

    fill(*color_rgb)
    rect(px, py + 140, 240, 46, 8)
    fill(255)
    textSize(20)
    text(etiqueta, px + 120, py + 163)


def _dibujar_instruccion():
    fill(120)
    textSize(11)
    textAlign(CENTER, BOTTOM)
    text("Mueve el raton arriba y abajo para cambiar la temperatura",
         width / 2, height - 8)
