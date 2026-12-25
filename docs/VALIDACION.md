<div align="center">

# ✅ Validación

**Meteorología, Clima y Riesgo de Desastres · 950 clases · 20 bloques**

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Currículo](../CURRICULO.md) · [📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---

El flujo [`validate.yml`](../.github/workflows/validate.yml) se ejecuta en cada `push` y `pull request`, en Python 3.11 y 3.13.

| Paso | Comando | Falla si… |
|---|---|---|
| Currículo | `python3 herramientas/validar_curriculo.py` | Falta una clase, se repite un ID o título, un prerrequisito no existe, cambia el conteo por bloque o se altera una ficha original |
| Pruebas | `python3 -m unittest discover -s herramientas/tests -v` | Un ejercicio produce un resultado incorrecto |
| Documentación | `python3 herramientas/validar_documentacion.py` | Un enlace relativo está roto o un SVG está mal formado o sin título |
| Figuras | `python3 herramientas/generar_svg.py --check` | Una figura no coincide con las cifras actuales del catálogo |

## Ejecutar en local

```bash
python3 herramientas/validar_curriculo.py
```

```bash
python3 -m unittest discover -s herramientas/tests -v
```

```bash
python3 herramientas/validar_documentacion.py
```

```bash
python3 herramientas/generar_svg.py --check
```

Con `uv` también funciona `uv run python herramientas/validar_curriculo.py`.

## Lo que la validación no garantiza

La validación comprueba **estructura e integridad**, no corrección científica. No detecta solapamientos semánticos entre clases ni errores conceptuales: eso requiere revisión experta.
