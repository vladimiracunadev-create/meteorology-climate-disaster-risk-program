<div align="center">

# 🏗️ Arquitectura

**Meteorología, Clima y Riesgo de Desastres · 950 clases · 20 bloques**

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Currículo](../CURRICULO.md) · [📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---

![Arquitectura del repositorio](../assets/arquitectura.svg)

## Principios

1. **Texto plano y abierto:** contenido en Markdown, datos en CSV/JSON, figuras en SVG.
2. **Una sola fuente de verdad:** [`curriculo/catalogo.json`](../curriculo/catalogo.json) describe las 950 clases; el CSV es su equivalente tabular.
3. **Sin dependencias:** todas las herramientas usan solo la biblioteca estándar de Python 3.11+.
4. **Línea base inmutable:** las 400 fichas originales se protegen con [`MANIFIESTO_SHA256_ORIGINALES.json`](../auditoria/MANIFIESTO_SHA256_ORIGINALES.json).

## Catálogo

Cada registro del catálogo tiene:

| Campo | Ejemplo |
|---|---|
| `id` | `MET-01-01` (bloque y clase con dos dígitos) |
| `bloque`, `clase`, `titulo`, `nivel` | `1`, `1`, «Qué estudia la meteorología», «Fundamentos» |
| `ruta` | `curriculo/bloque-01/clase-01.md` |
| `procedencia` | `original_400` o `ampliacion_550` |
| `competencia`, `proposito` | Competencia y propósito de la clase |
| `prerrequisitos` | Lista de IDs existentes |
| `contenidos_especificos` | Al menos tres contenidos |
| `tipo_practica`, `actividad`, `evidencia`, `evaluacion` | Diseño de la práctica |
| `fuentes`, `seguridad` | Referencias y conducta responsable |

## Herramientas

| Script | Función |
|---|---|
| [`validar_curriculo.py`](../herramientas/validar_curriculo.py) | Valida catálogo, rutas, prerrequisitos y huellas SHA-256 |
| [`validar_documentacion.py`](../herramientas/validar_documentacion.py) | Valida enlaces relativos y SVG |
| [`generar_svg.py`](../herramientas/generar_svg.py) | Genera las figuras de `assets/` desde el catálogo; `--check` detecta desfases |
| [`lluvia_acumulada.py`](../herramientas/lluvia_acumulada.py) | Ejercicio: misma suma, distinta intensidad |
| [`calidad_datos.py`](../herramientas/calidad_datos.py) | Ejercicio: faltantes, unidades y valores anómalos |
| [`tests/`](../herramientas/tests/test_herramientas.py) | Pruebas unitarias de los ejercicios |

## Figuras

Las figuras de [`assets/`](../assets/) **no se editan a mano**: se regeneran con `python3 herramientas/generar_svg.py` para que las cifras coincidan siempre con el catálogo. Todas incluyen `<title>` y `<desc>` para lectores de pantalla.
