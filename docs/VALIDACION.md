<div align="center">

# ✅ Validación

**Meteorología, Clima y Riesgo de Desastres · 27 bloques · 6 etapas**

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Índice](../curriculo/INDICE.md) · [📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---

El flujo [`validate.yml`](../.github/workflows/validate.yml) se ejecuta en cada `push` a `main` y en cada `pull request`, con Python 3.11 y 3.13.

| Paso | Comando | Falla si… |
|---|---|---|
| Contrato pedagógico | `python3 herramientas/construir.py --check` | Una clase incumple el contrato (secciones, extensión, ejercicios, fuentes, prerrequisitos) o una salida generada no está al día |
| Currículo e integridad | `python3 herramientas/validar_curriculo.py` | Hay IDs o títulos repetidos, faltan secciones, una clase heredada no tiene destino o se alteró una ficha original |
| Pruebas | `python3 -m unittest discover -s herramientas/tests -v` | Un ejercicio de código da un resultado incorrecto |
| Figuras | `python3 herramientas/generar_svg.py --check` | Una figura no coincide con el catálogo |
| Documentación | `python3 herramientas/validar_documentacion.py` | Un enlace relativo está roto o un SVG está mal formado |

## Ejecutar en local

```bash
python3 herramientas/construir.py --check
```

```bash
python3 herramientas/validar_curriculo.py
```

```bash
python3 -m unittest discover -s herramientas/tests -v
```

```bash
python3 herramientas/generar_svg.py --check
```

```bash
python3 herramientas/validar_documentacion.py
```

## Lo que la validación no garantiza

La validación comprueba **estructura, completitud e integridad**, no la corrección científica. No detecta errores conceptuales ni cálculos equivocados: eso requiere revisión experta.
