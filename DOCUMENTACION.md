# Documentación — Hoja de Ruta Python Colombia

Guía técnica para entender, mantener y actualizar el sitio multipágina de **Python Colombia**.

---

## Estructura de archivos

```text
HOJA_RUTA_PYTHON_COLOMBIA/
├── index.html                  # Portada, mapa general, recursos, videos, checklist global (30 hitos) y Playground
├── fase-1.html                 # Fase 1: Pensamiento Computacional (Sin código, Cap. 1, taller bugs y quiz)
├── fase-2.html                 # Fase 2: Primeros Pasos con Python (Flujo de print() en 10 pasos, Turtle y Playground)
├── fase-3.html                 # Fase 3: Programación Visual (46h, Colab/Processing, simulador Canvas, 11 .pyde, 39 ítems)
├── fase-4.html                 # Fase 4: Problemas Reales (52h, 6 cuadernos NB-00..05, Cuentas Claras, 22 URLs, 70 ítems)
├── fase-5.html                 # Fase 5: Python Intermedio-Avanzado (35h, try/except, venv, POO, APIs, tests)
├── fase-6.html                 # Fase 6: Ecosistema de Frameworks y Perfiles de Datos 2026 + IA/Visión
├── styles.css                  # Sistema visual inspirado en python.org.co (Night + Mosaico de 6 colores)
├── app.js                      # Lógica compartida: header, drawer, stepper, checklists sincronizados, Pyodide y tabs
├── short-tema2-final.mp4       # Clase grabada: Fundamentos de Deep Learning
├── short-tema3-final.mp4       # Clase grabada: Fundamentos de Computer Vision
├── materiales/
│   ├── fase3/
│   │   ├── cuadernos/          # F3_T0, F3_T1, F3_T2 (.ipynb)
│   │   └── proyectos/          # P1A/P1A.pyde ... P_INTEGRADOR/P_INTEGRADOR.pyde
│   └── fase4/
│       └── cuadernos/          # NB-00 a NB-05 (.ipynb)
└── DOCUMENTACION.md            # Este archivo
```

No hay build step, frameworks JS ni dependencias npm locales.

---

## Cómo ejecutar localmente

- **Recomendado (evita restricciones CORS con videos y descargas):**
  ```bash
  python -m http.server 8000
  ```
  Luego abrir `http://localhost:8000` en el navegador.
- **Playground Python:** requiere conexión a internet para cargar Pyodide desde CDN (`v0.27.5`).

---

## Sincronización de Progreso (`localStorage`)

1. **Checklist Global (30 hitos — 5 por fase):**
   - Clave: `py_ruta_checklist_v8`.
   - Cada checkbox usa `data-milestone-id="f1-m1"` ... `"f6-m5"` tanto en `index.html` como en `fase-1.html`..`fase-6.html`, manteniendo sincronizada la barra del header (`nav-progress-count`) y del drawer en todas las páginas.
2. **Checklists Detallados por Fase:**
   - Fase 3 (`39 ítems`): `py_ruta_f3_checklist`.
   - Matriz de Autopercepción Fase 3 (`1–5`): `py_ruta_f3_self_rating`.
   - Fase 4 (`70 ítems`): `py_ruta_f4_checklist`.

---

## Paleta de Colores (`python.org.co`)

Definida en `:root` dentro de `styles.css`:
- Fondos: `--color-night` (`#0d0d1a`), `--color-night-soft` (`#12122a`), `--color-night-card` (`#16162e`).
- Python Colombia: `--color-python-blue` (`#306998`), `--color-python-blue-light` (`#4b8bbe`), `--color-python-yellow` (`#ffd43b`).
- Mosaico por Fase:
  - Fase 1: `--color-accent-red` (`#e24329`)
  - Fase 2: `--color-accent-orange` (`#f58220`)
  - Fase 3: `--color-python-yellow` (`#ffd43b`)
  - Fase 4: `--color-accent-green` (`#2fb350`)
  - Fase 5: `--color-python-blue-light` (`#4b8bbe`)
  - Fase 6: `--color-accent-purple` (`#5c4ee5`)
