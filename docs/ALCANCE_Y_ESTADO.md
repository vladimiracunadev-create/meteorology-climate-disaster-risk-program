<div align="center">

# ⚖️ Alcance y estado

**Meteorología, Clima y Riesgo de Desastres · 27 bloques · 6 etapas**

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Índice](../curriculo/INDICE.md) · [📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---

![Estado honesto del programa](../assets/estado.svg)

## Qué es

- Un **programa completo y ordenado**: cada clase tiene su lugar (etapa, bloque, módulo), nivel, duración, prerrequisitos y 3 a 6 contenidos específicos.
- Un **estándar de clase** común ([ver](ESTANDAR_DE_CLASE.md)) con una clase modelo ya desarrollada; las demás se redactan por bloques una vez aprobado el plan.
- Un **material autodidacta** y base para cursos, talleres y desarrollo académico: las guías de la edición anterior siguen enlazadas desde cada clase nueva.
- Un **sistema verificable**: los datos en JSON generan el Markdown y el CI comprueba el contrato pedagógico de cada clase.

## Qué no es

| No es | Por qué importa |
|---|---|
| Un servicio de pronóstico | Los pronósticos los emite la Dirección Meteorológica de Chile u otro servicio nacional |
| Un sistema de alerta | Las alertas y órdenes de evacuación son competencia de SENAPRED, SHOA, SERNAGEOMIN y otras autoridades |
| Una titulación acreditada | La correspondencia con la OMM (OMM-N.° 1083, BIP-M) es **orientativa** |
| Una habilitación profesional | Las rutas por rol son itinerarios de estudio |
| Un texto revisado por pares | Ver «Cómo se produjo» |

## Cómo se produjo

1. **Edición 0.1 (950 clases):** fichas estructuradas generadas por plantilla, con mucho texto repetido. Se conservan archivadas en [`auditoria/edicion_950_curriculo/`](../auditoria/edicion_950_curriculo/) y sus 400 fichas originales se verifican por SHA-256.
2. **Propuesta de reorganización (pendiente de aprobación):** rediseño del programa en 27 bloques y 6 etapas, con módulos y orden pedagógico corregido (por ejemplo, la programación pasa a la etapa 1, la radiación tiene bloque propio y los temas duplicados se fusionan). Cada clase heredada tiene un destino documentado en el [mapeo](../auditoria/MAPEO_950.md) y se añaden centenares de temas nuevos.
3. El plan se elaboró **con asistencia de IA** y se valida automáticamente (numeración, prerrequisitos, títulos únicos, cobertura del legado). Las clases desarrolladas siguen el estándar y citan solo la [bibliografía cerrada](../fuentes/BIBLIOGRAFIA.md).

## Qué falta antes de una versión estable

1. Aprobación del plan y redacción de las clases según el [estándar](ESTANDAR_DE_CLASE.md), bloque por bloque.
1. Revisión de cada bloque por una persona competente en meteorología, hidrología o gestión del riesgo.
2. Verificación independiente de cálculos, ejemplos y afirmaciones sobre eventos chilenos.
3. Correspondencia BIP-M y BIP-MT contrastada con el texto vigente.
4. Laboratorios con datos históricos reales y licencias registradas.
5. Revisión periódica de enlaces oficiales y de accesibilidad.
6. Versión PDF y portal web.

El seguimiento está en la [hoja de ruta](../ROADMAP.md).
