# 🧪 Laboratorios

<sub>[🏠 Inicio](README.md) · [📋 Índice de clases](curriculo/INDICE.md) · [🗺️ Programa](docs/PROGRAMA.md)</sub>

El programa tiene tres niveles de práctica:

1. **Práctica de cada clase:** el [estándar de clase](docs/ESTANDAR_DE_CLASE.md) exige una actividad segura con pasos, producto verificable y consigna de seguridad; la tienen las clases ya desarrolladas.
2. **Laboratorios avanzados:** fichas de diseño de prácticas integradoras por bloque (tabla siguiente).
3. **Laboratorios reproducibles con código:** cinco prácticas con datos sintéticos y scripts en Python estándar.

Cada práctica usa datos históricos con licencia o datos **sintéticos rotulados como tales**, con control de unidades, metadatos, supuestos y análisis de error. Ninguna práctica exige exponerse a un fenómeno peligroso.

## Laboratorios avanzados por bloque

| Laboratorio | Bloque | Tema |
|---|---|---|
| [LAB-01](laboratorios/avanzados/LAB-01.md) | [01 · Tiempo, clima y sistema Tierra](curriculo/bloque-01/README.md) | Introducción a la meteorología y ciencias de la Tierra |
| [LAB-02](laboratorios/avanzados/LAB-02.md) | [02 · Matemáticas para las ciencias atmosféricas](curriculo/bloque-02/README.md) | Matemáticas aplicadas a la atmósfera |
| [LAB-03](laboratorios/avanzados/LAB-03.md) | [03 · Física y termodinámica de la atmósfera](curriculo/bloque-03/README.md) | Física, energía y termodinámica |
| [LAB-04](laboratorios/avanzados/LAB-04.md) | [06 · Composición, estructura y química atmosférica](curriculo/bloque-06/README.md) | Composición y estructura atmosférica |
| [LAB-05](laboratorios/avanzados/LAB-05.md) | [07 · Humedad, nubes y precipitación](curriculo/bloque-07/README.md) | Humedad, nubes y precipitaciones |
| [LAB-06](laboratorios/avanzados/LAB-06.md) | [08 · Dinámica atmosférica](curriculo/bloque-08/README.md) | Vientos y dinámica atmosférica |
| [LAB-07](laboratorios/avanzados/LAB-07.md) | [11 · Instrumentos y redes de observación](curriculo/bloque-11/README.md) | Instrumentos y observación meteorológica |
| [LAB-08](laboratorios/avanzados/LAB-08.md) | [12 · Teledetección: satélites y radar](curriculo/bloque-12/README.md) | Satélites, radares y teledetección |
| [LAB-09](laboratorios/avanzados/LAB-09.md) | [14 · Meteorología sinóptica y de mesoescala](curriculo/bloque-14/README.md) | Meteorología sinóptica y sistemas frontales |
| [LAB-10](laboratorios/avanzados/LAB-10.md) | [15 · Océano, criosfera y climas de Chile](curriculo/bloque-15/README.md) | Oceanografía y climatología |
| [LAB-11](laboratorios/avanzados/LAB-11.md) | [13 · Estadística y análisis de datos meteorológicos](curriculo/bloque-13/README.md) | Estadística, datos y programación científica |
| [LAB-12](laboratorios/avanzados/LAB-12.md) | [16 · Predicción numérica del tiempo](curriculo/bloque-16/README.md) | Modelos numéricos de predicción |
| [LAB-13](laboratorios/avanzados/LAB-13.md) | [18 · Inteligencia artificial aplicada a la meteorología](curriculo/bloque-18/README.md) | Inteligencia artificial aplicada a meteorología |
| [LAB-14](laboratorios/avanzados/LAB-14.md) | [21 · Fenómenos extremos y tiempo severo](curriculo/bloque-21/README.md) | Fenómenos meteorológicos extremos |
| [LAB-15](laboratorios/avanzados/LAB-15.md) | [22 · Hidrometeorología: crecidas, aluviones y remociones en masa](curriculo/bloque-22/README.md) | Hidrometeorología, inundaciones y aluviones |
| [LAB-16](laboratorios/avanzados/LAB-16.md) | [23 · Incendios, sequía, calor extremo y calidad del aire](curriculo/bloque-23/README.md) | Incendios forestales, sequías y calor extremo |
| [LAB-17](laboratorios/avanzados/LAB-17.md) | [24 · Amenazas costeras, geofísicas y cadenas multiamenaza](curriculo/bloque-24/README.md) | Catástrofes multiamenaza y efectos en cadena |
| [LAB-18](laboratorios/avanzados/LAB-18.md) | [25 · Alerta temprana, comunicación y respuesta](curriculo/bloque-25/README.md) | Sistemas de alerta temprana y respuesta |
| [LAB-19](laboratorios/avanzados/LAB-19.md) | [26 · Territorio, resiliencia, adaptación y recuperación](curriculo/bloque-26/README.md) | Gestión territorial, resiliencia y recuperación |
| [LAB-20](laboratorios/avanzados/LAB-20.md) | [27 · Investigación y proyecto integrador](curriculo/bloque-27/README.md) | Investigación y proyecto integrador profesional |

Los bloques 04, 09, 10, 17, 19 y 20 trabajan con las prácticas de sus clases y con los proyectos integradores de cada módulo.

## Laboratorios reproducibles con código

| Laboratorio | Qué se aprende | Herramienta |
|---|---|---|
| [L01 · Observación segura](laboratorios/L01-observacion-segura.md) | Bitácora de presión, viento y humedad sin exposición al peligro | Papel u hoja de cálculo |
| [L02 · Intensidad de lluvia](laboratorios/L02-intensidad-de-lluvia.md) | La misma suma puede ocultar intensidades muy distintas | [`lluvia_acumulada.py`](herramientas/lluvia_acumulada.py) |
| [L03 · Validación de pronósticos](laboratorios/L03-validacion-pronosticos.md) | Matriz de contingencia sin publicar alertas | Hoja de cálculo |
| [L04 · Calidad de datos](laboratorios/L04-calidad-de-datos.md) | Faltantes, unidades y valores anómalos | [`calidad_datos.py`](herramientas/calidad_datos.py) |
| [L05 · Comunicación del riesgo](laboratorios/L05-comunicacion-riesgo.md) | Boletín educativo accesible sin imitar a una autoridad | Texto |

```bash
python3 herramientas/lluvia_acumulada.py
```

```bash
python3 herramientas/calidad_datos.py
```

