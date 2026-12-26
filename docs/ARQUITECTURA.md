<div align="center">

# 🏗️ Arquitectura

**Meteorología, Clima y Riesgo de Desastres · 27 bloques · 6 etapas**

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Índice](../curriculo/INDICE.md) · [📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---

![Arquitectura del repositorio](../assets/arquitectura.svg)

## Principios

1. **Los datos son la fuente de verdad.** El contenido vive en JSON dentro de [`datos/`](../datos/); el Markdown se genera.
2. **Todo se valida.** El constructor rechaza clases incompletas, referencias inexistentes o prerrequisitos inválidos.
3. **Sin dependencias.** Todas las herramientas usan solo la biblioteca estándar de Python 3.11+.
4. **El pasado no se borra.** La edición de 950 clases está archivada y mapeada.

## Datos

| Archivo | Contenido |
|---|---|
| [`datos/programa.json`](../datos/programa.json) | Etapas, bloques, resultado de aprendizaje, temas obligatorios, alcance, bloques previos, meta de clases y clases heredadas asignadas |
| `datos/clases/bloque-XX/mYY.json` | Un módulo con sus clases |
| [`datos/bibliografia.json`](../datos/bibliografia.json) | Referencias citables por ID |
| [`datos/EJEMPLO_CLASE.json`](../datos/EJEMPLO_CLASE.json) | Clase modelo |
| `datos/plan/bloque-XX.json` | Módulos y fichas de plan de cada clase |
| `datos/glosario/bloque-XX.json`, [`siglas.json`](../datos/glosario/siglas.json), [`pares.json`](../datos/glosario/pares.json) | Términos (simple, técnica, inglés, magnitud, confusiones), siglas por ámbito y pares de conceptos |

### Campos de una clase

`n`, `titulo`, `nivel`, `duracion_min`, `pregunta`, `proposito`, `objetivos`, `prerrequisitos`, `legado`, `conceptos`, `desarrollo`, `formula` (opcional), `esquema`, `ejemplo`, `chile`, `errores`, `practica`, `ejercicios`, `recuperacion`, `fuentes`, `cierre`. Los mínimos se definen en `validar_clase` de [`construir.py`](../herramientas/construir.py).

## Salidas generadas

| Salida | Generador |
|---|---|
| `curriculo/bloque-XX/clase-NNN.md` y `README.md` de cada bloque | `construir.py` |
| [`curriculo/INDICE.md`](../curriculo/INDICE.md), [`catalogo.json`](../curriculo/catalogo.json), [`catalogo.csv`](../curriculo/catalogo.csv) | `construir.py` |
| [`docs/GLOSARIO.md`](GLOSARIO.md), `docs/GLOSARIO_SIMPLE.md`, `docs/GLOSARIO_TECNICO.md`, `docs/glosarios/**` | `construir.py` vía [`glosarios.py`](../herramientas/glosarios.py) |
| [`docs/PROGRAMA.md`](PROGRAMA.md), [`fuentes/BIBLIOGRAFIA.md`](../fuentes/BIBLIOGRAFIA.md), [`auditoria/MAPEO_950.md`](../auditoria/MAPEO_950.md) | `construir.py` |
| Cifras del [README](../README.md) (entre marcadores `<!-- … -->`) | `construir.py` |
| [`assets/*.svg`](../assets/) | `generar_svg.py` |

Los esquemas de cada clase son diagramas Mermaid y las fórmulas usan LaTeX; GitHub los muestra de forma nativa.

## Herramientas

| Script | Función |
|---|---|
| [`construir.py`](../herramientas/construir.py) | Valida los datos y genera el currículo; `--check` detecta salidas desactualizadas; `--bloque N` valida un bloque |
| [`glosarios.py`](../herramientas/glosarios.py) | Valida y genera los glosarios; `--validar [--bloque N]` |
| [`validar_curriculo.py`](../herramientas/validar_curriculo.py) | Catálogo, secciones, extensión, mapeo de la edición 950 y SHA-256 de originales |
| [`generar_svg.py`](../herramientas/generar_svg.py) | Figuras desde el catálogo; `--check` detecta desfases |
| [`validar_documentacion.py`](../herramientas/validar_documentacion.py) | Enlaces relativos y SVG |
| [`lluvia_acumulada.py`](../herramientas/lluvia_acumulada.py), [`calidad_datos.py`](../herramientas/calidad_datos.py) | Ejercicios de laboratorio con datos sintéticos |
