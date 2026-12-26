<div align="center">

# 🌦️ Meteorología, Clima y Riesgo de Desastres

![Portada del programa con sus cifras principales](assets/portada.svg)

<!-- cifras:inicio -->
## **1.711 clases · 165 módulos · 27 bloques · 6 etapas**

[![Clases](https://img.shields.io/badge/clases-1.711%20·%20165%20módulos-0284c7?style=for-the-badge)](curriculo/INDICE.md)
[![Contenidos](https://img.shields.io/badge/contenidos%20específicos-6.848-0f766e?style=for-the-badge)](curriculo/INDICE.md)
[![Horas](https://img.shields.io/badge/estudio-≈2.114%20h-7c3aed?style=for-the-badge)](docs/PROGRAMA.md)
<!-- cifras:fin -->

**Programa integral de aprendizaje en español sobre meteorología, climatología y gestión del riesgo de desastres.**
De la física de la atmósfera a la alerta temprana y la recuperación, con foco en Chile y marco internacional de la OMM.

[![Validación](https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program/actions/workflows/validate.yml)

[![Idioma](https://img.shields.io/badge/idioma-español-7c3aed?style=for-the-badge)](docs/EMPIEZA-AQUI.md)
[![Estado](https://img.shields.io/badge/estado-borrador%200.1.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-0f766e?style=for-the-badge)](LICENSE-CONTENT.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B%20sin%20dependencias-3776ab?style=for-the-badge)](INSTALL.md)

[👋 Empieza aquí](docs/EMPIEZA-AQUI.md) · [📋 Índice de clases](curriculo/INDICE.md) · [🗺️ Programa](docs/PROGRAMA.md) · [🧭 Rutas](rutas/RUTAS.md) · [🧪 Laboratorios](LABORATORIOS.md) · [🚨 Emergencias](emergencias/GUIA_RAPIDA.md) · [💯 Evaluación](evaluaciones/RUBRICA.md) · [📖 Glosario](docs/GLOSARIO.md) · [📚 Bibliografía](fuentes/BIBLIOGRAFIA.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md) · [🗺️ Roadmap](ROADMAP.md) · [🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!CAUTION]
> **Este repositorio no es un servicio de pronóstico ni emite alertas, avisos oficiales u órdenes de evacuación.** Ante una amenaza vigente sigue a [SENAPRED](https://www.senapred.cl/), la [Dirección Meteorológica de Chile](https://www.meteochile.gob.cl/), [SHOA](https://www.shoa.cl/), [SERNAGEOMIN](https://www.sernageomin.cl/), la [DGA](https://dga.mop.gob.cl/) o la autoridad local. Ante señales naturales de tsunami, **evacúa sin esperar un mensaje**.

> [!NOTE]
> **Estado honesto:** el programa está **reordenado y ampliado como plan**. Cada clase tiene su ficha con módulo, nivel, duración, prerrequisitos y contenidos específicos, y enlaza las guías de la edición anterior de 950 clases que tratan su tema. Hay una clase modelo desarrollada con el estándar completo. La redacción de las demás espera la **aprobación del plan** y luego necesitará **revisión científica humana**. Mientras tanto la versión sigue siendo el borrador 0.1.0. Detalle en [alcance y estado](docs/ALCANCE_Y_ESTADO.md).

## 🎯 Qué es

Un currículo autodidacta, sin semestres ni plazos obligatorios, ordenado en **etapas → bloques → módulos → clases**, que recorre el camino completo de la ciencia atmosférica a la protección de las personas.

<!-- etapas:inicio -->
| Etapa | Bloques | Módulos | Clases | Qué se aprende |
|---|:-:|:-:|:-:|---|
| 🔵 **Bases científicas** | 01–05 | 33 | 313 | Tiempo, clima y sistema Tierra, Matemáticas para las ciencias atmosféricas, Física y termodinámica de la atmósfera, Radiación y balance de energía, Programación científica y datos meteorológicos |
| 🟢 **La atmósfera física** | 06–10 | 32 | 319 | Composición, estructura y química atmosférica, Humedad, nubes y precipitación, Dinámica atmosférica, Capa límite, turbulencia y meteorología local y de montaña, Circulación general y variabilidad climática |
| 🟣 **Observar y analizar** | 11–15 | 30 | 315 | Instrumentos y redes de observación, Teledetección, Estadística y análisis de datos meteorológicos, Meteorología sinóptica y de mesoescala, Océano, criosfera y climas de Chile |
| 🟠 **Predecir y aplicar** | 16–20 | 30 | 303 | Predicción numérica del tiempo, Verificación, postproceso y pronóstico probabilístico, Inteligencia artificial aplicada a la meteorología, Clima y cambio climático, Meteorología aplicada a sectores |
| 🟡 **Riesgo y protección** | 21–26 | 35 | 395 | Fenómenos extremos y tiempo severo, Hidrometeorología, Incendios, sequía, calor extremo y calidad del aire, Amenazas costeras, geofísicas y cadenas multiamenaza, Alerta temprana, comunicación y respuesta, Territorio, resiliencia, adaptación y recuperación |
| 🩷 **Investigación aplicada** | 27 | 5 | 66 | Investigación y proyecto integrador |
<!-- etapas:fin -->

![Mapa de los bloques con su número de clases y módulos](assets/mapa-bloques.svg)

## 🧱 Cómo está construida cada clase

Cada clase tiene hoy una **ficha de plan**. Al desarrollarse según el [estándar de clase](docs/ESTANDAR_DE_CLASE.md), responde una pregunta guía y enseña de verdad: conceptos clave, desarrollo del mecanismo con sus supuestos y límites, formulación matemática con unidades cuando corresponde, un esquema causal, un ejemplo resuelto paso a paso, el contexto chileno, errores frecuentes, una práctica segura con producto verificable, tres ejercicios con solución razonada, preguntas de recuperación activa y fuentes verificables.

![Componentes de cada clase](assets/ciclo-clase.svg)

<!-- ejemplo:inicio -->
Mira una clase completa como ejemplo: [MET-03-039 · Ecuación de Clausius-Clapeyron](curriculo/bloque-03/clase-039.md).
<!-- ejemplo:fin -->

## 📖 Glosarios profesionales

Glosario simple y técnico, magnitudes con símbolo y unidad, conceptos que se confunden, inglés técnico con falsos amigos, siglas e instituciones, por letra y por bloque, con cada término enlazado a las clases donde se estudia.

[![Los glosarios del programa](assets/glosarios.svg)](docs/GLOSARIO.md)

## 🌪️ Del fenómeno a la protección de las personas

La etapa de riesgo se organiza alrededor de la cadena **amenaza × exposición × vulnerabilidad = riesgo** y de los cuatro pilares de la iniciativa *Early Warnings for All* de la OMM.

![Cadena del riesgo y pilares de alerta temprana](assets/cadena-riesgo.svg)

## 🧭 Rutas por rol

Itinerarios no habilitantes que priorizan bloques sin duplicar clases: del meteorólogo en formación al especialista en IA, el hidrometeorólogo o el gestor comunitario de prevención.

![Matriz de rutas por rol y bloques prioritarios](assets/rutas.svg)

## 🚨 Preparación por amenaza

Guías breves de conducta segura, cada una enlazada a su fuente oficial, y un banco de [simulacros de mesa ficticios](emergencias/SIMULACROS.md).

![Guías por amenaza](assets/amenazas.svg)

## 🚀 Inicio rápido

1. Lee las [reglas generales de seguridad](emergencias/00-reglas-generales.md).
2. Abre [👋 Empieza aquí](docs/EMPIEZA-AQUI.md) y el [bloque 01](curriculo/bloque-01/README.md).
3. Completa la etapa 1 (bloques 01–05) y elige una [ruta por rol](rutas/RUTAS.md).
4. Estudia cada clase con su ficha y las guías enlazadas, y haz los [laboratorios](LABORATORIOS.md) integradores.
5. Cierra con el [proyecto integrador](curriculo/bloque-27/README.md) del bloque 27.

Para ejecutar las herramientas solo necesitas Python 3.11+ ([instalación](INSTALL.md)):

```bash
git clone https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program.git
```

```bash
cd meteorology-climate-disaster-risk-program
```

```bash
python3 herramientas/validar_curriculo.py
```

## 🗂️ Estructura

![Arquitectura del repositorio y flujo de construcción](assets/arquitectura.svg)

| Carpeta | Contenido |
|---|---|
| [`curriculo/`](curriculo/INDICE.md) | Clases generadas por bloque, [índice](curriculo/INDICE.md) y catálogo [CSV](curriculo/catalogo.csv) / [JSON](curriculo/catalogo.json) |
| [`datos/`](datos/) | Fuente de verdad: [programa](datos/programa.json), [plan por bloque](datos/plan/), clases desarrolladas y [bibliografía](datos/bibliografia.json) |
| [`docs/`](docs/README.md) | Programa, guías del estudiante y del formador, glosario, FAQ, arquitectura y validación |
| [`rutas/`](rutas/RUTAS.md) | Itinerarios por rol |
| [`laboratorios/`](LABORATORIOS.md) | Laboratorios integradores y reproducibles con código |
| [`emergencias/`](emergencias/GUIA_RAPIDA.md) | Guías por amenaza y simulacros de mesa |
| [`evaluaciones/`](evaluaciones/RUBRICA.md) | Rúbrica y [matriz de competencias](evaluaciones/MATRIZ_COMPETENCIAS.md) con correspondencia orientativa OMM |
| [`proyectos/`](proyectos/README.md) | Proyectos y [casos chilenos](proyectos/CASOS_CHILE.md) |
| [`fuentes/`](fuentes/BIBLIOGRAFIA.md) | Bibliografía y [fuentes oficiales](fuentes/FUENTES_OFICIALES.md) |
| [`herramientas/`](herramientas/) | Constructor, validadores, generador de figuras, ejercicios y pruebas (Python estándar) |
| [`auditoria/`](auditoria/MAPEO_950.md) | Edición de 950 clases archivada, [mapeo](auditoria/MAPEO_950.md) y manifiesto SHA-256 |

Más detalle en [arquitectura](docs/ARQUITECTURA.md).

## ✅ Calidad verificable

Cada `push` y `pull request` ejecuta en GitHub Actions, con Python 3.11 y 3.13:

| Control | Qué comprueba |
|---|---|
| `construir.py --check` | Cada ficha de plan es válida (módulo, nivel, contenidos, prerrequisitos, legado), cada clase desarrollada cumple el estándar y todo lo generado está al día |
| `validar_curriculo.py` | IDs y títulos únicos, prerrequisitos válidos, 950 clases heredadas con destino único, 400 originales intactas por SHA-256 |
| `unittest` | Ejercicios de código de los laboratorios |
| `generar_svg.py --check` | Las figuras coinciden con las cifras del catálogo |
| `validar_documentacion.py` | Enlaces relativos y SVG bien formados y accesibles |

Ver [validación](docs/VALIDACION.md).

## 📜 Reglas que no se negocian

| Regla | Qué significa |
|---|---|
| 🚫 Sin alertas | Ningún ejercicio se presenta como aviso, pronóstico oficial u orden de evacuación |
| 🧪 Datos rotulados | Todo dato es histórico con licencia o **sintético** y declarado como tal |
| 🔎 Fuentes verificables | Las clases solo citan la [bibliografía](fuentes/BIBLIOGRAFIA.md) del programa; sin fuente, pendiente |
| 🛡️ Seguridad primero | Ninguna práctica exige exponerse a tormentas, crecidas, incendios ni costa en marejada |
| 📊 Cifras desde el catálogo | README y figuras se generan desde los datos; el About de GitHub copia esas mismas cifras |

## 🌐 Familia de programas

Este programa forma parte del [🧭 Ecosistema de aprendizaje permanente](https://github.com/vladimiracunadev-create/lifelong-learning-ecosystem), una serie abierta de currículos en español del mismo autor. Programas relacionados:

- [🌌 Astronomía, astrofísica y ciencias espaciales](https://github.com/vladimiracunadev-create/astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program)
- [🌱 Agricultura y sistemas agroalimentarios](https://github.com/vladimiracunadev-create/integral-agriculture-and-agrofood-systems-program)
- [📐 Matemática del azar e incertidumbre](https://github.com/vladimiracunadev-create/mathematics-of-chance-and-uncertainty-program)
- [🧮 Matemática computacional](https://github.com/vladimiracunadev-create/computational-mathematics-program)
- [🎓 Ciencia de datos con Python](https://github.com/vladimiracunadev-create/python-data-science-program)
- [🧠 Inteligencia artificial](https://github.com/vladimiracunadev-create/artificial-intelligence-evolution-program)

## 📄 Licencias y propiedad intelectual

- **Contenido educativo** (clases, guías, rutas, laboratorios, simulacros, documentación y figuras): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md).
- **Código** de `herramientas/`: [MIT](LICENSE).
- **Datos y recursos gráficos:** [DATA_LICENSES.md](DATA_LICENSES.md) · [ASSET_LICENSES.md](ASSET_LICENSES.md).
- **Terceros y marcas:** las obras e instituciones citadas conservan sus derechos; ver [avisos de terceros](THIRD_PARTY_NOTICES.md), [marcas](TRADEMARKS.md) y [auditoría de licencias](LICENSING_AUDIT.md).

Para citar el repositorio usa [CITATION.cff](CITATION.cff). Copyright © 2026 **Vladimir Acuña** (`vladimiracunadev-create`).

## 🤝 Comunidad

[Contribuir](CONTRIBUTING.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Soporte](SUPPORT.md) · [Seguridad](SECURITY.md) · [Instalación](INSTALL.md) · [Agentes de IA](AGENTS.md) · [Roadmap](ROADMAP.md) · [Cambios](CHANGELOG.md) · [Citar](CITATION.cff)

<!-- pie:inicio -->
---

<div align="center">

**Hecho para quien quiere entender el tiempo, el clima y el riesgo en serio, empezando desde donde esté.**

[⬆️ Empezar por el índice de clases](curriculo/INDICE.md) · [👋 ¿No sabes por dónde entrar?](docs/EMPIEZA-AQUI.md) · [🧭 Elige tu ruta](rutas/RUTAS.md)

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/meteorology-climate-disaster-risk-program?style=social)](https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/meteorology-climate-disaster-risk-program?style=social)](https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

<sub>Material educativo: no sustituye a la autoridad, al pronóstico oficial ni a una habilitación profesional.</sub>

Hecho con 🌦️ y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
