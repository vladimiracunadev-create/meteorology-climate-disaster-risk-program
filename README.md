<div align="center">

# 🌦️ Meteorología, Clima y Riesgo de Desastres

![Portada: 950 clases, 20 bloques, 25 laboratorios y 15 rutas por rol](assets/portada.svg)

## **950 clases · 20 bloques · 25 laboratorios · 15 rutas por rol**

**Programa integral de aprendizaje en español sobre meteorología, climatología y gestión del riesgo de desastres.**
De la física de la atmósfera a la alerta temprana y la recuperación, con foco en Chile y marco internacional de la OMM.

[![Validación](https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program/actions/workflows/validate.yml)

[![Clases](https://img.shields.io/badge/clases-950%20·%2020%20bloques-0284c7?style=for-the-badge)](CURRICULO.md)
[![Idioma](https://img.shields.io/badge/idioma-español-7c3aed?style=for-the-badge)](docs/EMPIEZA-AQUI.md)
[![Estado](https://img.shields.io/badge/estado-borrador%200.1.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-0f766e?style=for-the-badge)](LICENSE-CONTENT.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B%20sin%20dependencias-3776ab?style=for-the-badge)](herramientas/)

[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Currículo](CURRICULO.md) · [🗺️ Programa](docs/PROGRAMA.md) · [🧭 Rutas](rutas/RUTAS_950.md) · [🧪 Laboratorios](LABORATORIOS_950.md) · [🚨 Emergencias](emergencias/GUIA_RAPIDA.md) · [💯 Evaluación](evaluaciones/RUBRICA.md) · [🏛️ Fuentes](fuentes/FUENTES_OFICIALES.md) · [📖 Glosario](docs/GLOSARIO.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!CAUTION]
> **Este repositorio no es un servicio de pronóstico ni emite alertas, avisos oficiales u órdenes de evacuación.** Ante una amenaza vigente sigue a [SENAPRED](https://www.senapred.cl/), la [Dirección Meteorológica de Chile](https://www.meteochile.gob.cl/), [SHOA](https://www.shoa.cl/), [SERNAGEOMIN](https://www.sernageomin.cl/), la [DGA](https://dga.mop.gob.cl/) o la autoridad local. Ante señales naturales de tsunami, **evacúa sin esperar un mensaje**.

> [!NOTE]
> **Estado honesto:** hay **950 guías de clase estructuradas** (400 originales con huella SHA-256 + 550 de ampliación), no 950 capítulos exhaustivos ni una titulación acreditada. Falta revisión experta por especialidad. Detalle en [alcance y estado](docs/ALCANCE_Y_ESTADO.md) y en la [auditoría](auditoria/NOTAS_DE_REVISION_950.md).

## 🎯 Qué es

Un currículo autodidacta, sin semestres ni horas obligatorias, que recorre el camino completo de la ciencia atmosférica a la protección de las personas:

| Etapa | Bloques | Clases | Qué se aprende |
|---|:-:|:-:|---|
| 🔵 **Fundamentos** | 01–05 | 183 | Sistema Tierra, matemáticas, termodinámica, composición atmosférica, nubes y precipitación |
| 🟢 **Observación y análisis** | 06–10 | 226 | Dinámica, instrumentos, satélites y radares, meteorología sinóptica, océano y clima |
| 🟣 **Predicción y modelos** | 11–13 | 158 | Estadística y programación científica, modelos numéricos, inteligencia artificial |
| 🟡 **Riesgos y protección** | 14–19 | 319 | Extremos, hidrometeorología, incendios y sequías, multiamenaza, alerta temprana, resiliencia |
| 🩷 **Investigación aplicada** | 20 | 64 | Proyecto integrador profesional reproducible |

![Mapa de los 20 bloques con su número de clases](assets/mapa-bloques.svg)

## 🧱 Cómo está construida cada clase

Cada ficha responde una pregunta, fija cuatro objetivos verificables, guía el desarrollo (concepto, mecanismo, observación, análisis y límites), propone un laboratorio con datos con licencia o sintéticos, evalúa con rúbrica de 100 puntos, explica la conducta responsable y exige trazabilidad de fuentes.

![Ciclo de siete pasos de cada clase](assets/ciclo-clase.svg)

## 🌪️ Del fenómeno a la protección de las personas

Los bloques 14 a 19 se organizan alrededor de la cadena **amenaza × exposición × vulnerabilidad = riesgo** y de los cuatro pilares de la iniciativa *Early Warnings for All* de la OMM.

![Cadena del riesgo y pilares de alerta temprana](assets/cadena-riesgo.svg)

## 🧭 Rutas por rol

Quince itinerarios no habilitantes que priorizan bloques sin duplicar clases: del meteorólogo en formación al gestor comunitario de prevención o el especialista en IA meteorológica.

![Matriz de 15 rutas por rol y bloques prioritarios](assets/rutas.svg)

## 🚨 Preparación por amenaza

Guías breves de conducta segura, cada una enlazada a su fuente oficial, y un banco de [15 simulacros de mesa ficticios](emergencias/SIMULACROS_950.md).

![Doce guías por amenaza](assets/amenazas.svg)

## 🚀 Inicio rápido

```bash
git clone https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program.git
```

```bash
cd meteorology-climate-disaster-risk-program
```

```bash
python3 herramientas/validar_curriculo.py
```

1. Lee las [reglas generales de seguridad](emergencias/00-reglas-generales.md).
2. Empieza por el [bloque 01](curriculo/bloque-01/README.md) y avanza hasta el 05.
3. Elige una [ruta por rol](rutas/RUTAS_950.md) sin saltarte los fundamentos.
4. Practica con los [laboratorios](LABORATORIOS_950.md) y los datos sintéticos de [`datos/`](datos/).
5. Cierra con el [proyecto integrador](proyectos/README.md).

Guía completa en [👋 Empieza aquí](docs/EMPIEZA-AQUI.md).

## 🗂️ Estructura

![Arquitectura del repositorio y flujo de validación](assets/arquitectura.svg)

| Carpeta | Contenido |
|---|---|
| [`curriculo/`](curriculo/) | 950 fichas en `bloque-01` … `bloque-20` y catálogo [CSV](curriculo/catalogo.csv) / [JSON](curriculo/catalogo.json) |
| [`laboratorios/`](laboratorios/README.md) | 5 prácticas originales y 20 avanzadas, una por bloque |
| [`emergencias/`](emergencias/GUIA_RAPIDA.md) | Guías por amenaza y simulacros de mesa |
| [`rutas/`](rutas/RUTAS_950.md) | 15 itinerarios por rol |
| [`evaluaciones/`](evaluaciones/RUBRICA.md) | Rúbrica y [matriz de competencias](evaluaciones/MATRIZ_COMPETENCIAS_950.md) con correspondencia orientativa OMM |
| [`proyectos/`](proyectos/README.md) | Proyectos y [casos chilenos](proyectos/CASOS_CHILE.md) |
| [`docencia/`](docencia/METODOLOGIA.md) | Metodología y [prompt maestro](docencia/PROMPT_MAESTRO.md) |
| [`fuentes/`](fuentes/FUENTES_OFICIALES.md) | Fuentes oficiales y referencias |
| [`herramientas/`](herramientas/) | Validadores, generador de figuras, ejercicios y pruebas (Python estándar) |
| [`auditoria/`](auditoria/NOTAS_DE_REVISION_950.md) | Línea base de 400 clases y manifiesto SHA-256 |
| [`docs/`](docs/README.md) | Documentación del programa |

Más detalle en [arquitectura](docs/ARQUITECTURA.md).

## ✅ Calidad verificable

Cada `push` y `pull request` ejecuta en GitHub Actions:

| Control | Qué comprueba |
|---|---|
| `validar_curriculo.py` | 950 IDs y títulos únicos, 20 bloques con su conteo exacto, rutas y prerrequisitos válidos, 400 originales intactas por SHA-256 |
| `unittest` | Ejercicios de lluvia acumulada y calidad de datos |
| `validar_documentacion.py` | Todos los enlaces relativos de Markdown y los SVG bien formados y accesibles |
| `generar_svg.py --check` | Las figuras coinciden con las cifras reales del catálogo |

Ver [validación](docs/VALIDACION.md).

## 📜 Reglas que no se negocian

| Regla | Qué significa |
|---|---|
| 🚫 Sin alertas | Ningún ejercicio se presenta como aviso, pronóstico oficial u orden de evacuación |
| 🧪 Datos rotulados | Todo dato es histórico con licencia o **sintético** y declarado como tal |
| 🔎 Trazabilidad | Autor, versión, fecha y URL en cada fuente; sin fuente, pendiente |
| 🛡️ Seguridad primero | Observación sin exposición a tormentas, crecidas, incendios ni costa en marejada |
| 🔒 Originales intactas | Las 400 fichas de la línea base no se editan: se amplían en archivos nuevos |

## 🌐 Familia de programas

Este programa forma parte de una serie abierta de currículos en español del mismo autor, entre ellos [astronomía y ciencias espaciales](https://github.com/vladimiracunadev-create/astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program), [agricultura y sistemas agroalimentarios](https://github.com/vladimiracunadev-create/integral-agriculture-and-agrofood-systems-program), [matemática del azar e incertidumbre](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program), [ciencia de datos con Python](https://github.com/vladimiracunadev-create/python-data-science-program) y [cliodinámica y sistemas sociales](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program).

## 📄 Licencia y cita

- Contenido educativo, datos y figuras: [CC BY-NC-SA 4.0](LICENSE-CONTENT.md).
- Código de `herramientas/`: [MIT](LICENSE).
- Para citar, usa [`CITATION.cff`](CITATION.cff) o el botón *Cite this repository* de GitHub.

[🗺️ Hoja de ruta](ROADMAP.md) · [📝 Cambios](CHANGELOG.md) · [🔒 Seguridad](SECURITY.md) · [💬 Soporte](SUPPORT.md) · [🤝 Código de conducta](CODE_OF_CONDUCT.md)
