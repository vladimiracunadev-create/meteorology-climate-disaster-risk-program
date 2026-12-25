# Programa Integral de Meteorología, Climatología y Gestión de Catástrofes

Formación autodidacta y progresiva desde cero hasta investigación y desarrollo aplicado, con especial atención a Chile y la preparación ante amenazas meteorológicas y desastres multiamenaza.

## Estado de la publicación

**Versión:** material de trabajo para revisión (SIN etiqueta de lanzamiento `0.1`).

**Cobertura verificable:** 20 bloques, 400 fichas de clases estructuradas con preguntas, objetivos, ejercicios, evidencias y evaluación; 20 orientaciones por bloque, guías de emergencias vinculadas a SENAPRED, rutas por rol, laboratorios iniciales reproducibles y casos sintéticos. **Las 400 fichas no se presentan como 400 capítulos universitarios completos**, sino como un programa curricular desarrollado y una base docente que requiere profundización científica y revisión experta para ese estándar.

## Enfoque

**Comprender** atmósfera y clima → **observar** y verificar datos → **predecir** con física, estadística e IA → **proteger** mediante preparación, comunicación e instrucciones oficiales.

No hay semestres ni horas obligatorias. Se avanza por competencias y pruebas de dominio. Se puede estudiar sin programar en los bloques iniciales; posteriormente se introduce Python con `uv`.

### Escalas de aprendizaje

1. Fundamentos (01–05)
2. Observación y análisis (06–10)
3. Modelado y predicción (11–13)
4. Extremos y protección (14–17)
5. Operación y proyectos (18–20)

## Estructura

- [`CURRICULO.md`](CURRICULO.md): los 20 bloques y 400 clases.
- [`curriculo/catalogo.csv`](curriculo/catalogo.csv): inventario de las 400 clases.
- [`curriculo/bloque-01/`](curriculo/bloque-01/): cada bloque contiene 20 fichas y evaluación.
- [`emergencias/`](emergencias/): protocolos didácticos ANTES, DURANTE y DESPUÉS, con enlaces oficiales.
- [`rutas/`](rutas/): rutas por rol y sector.
- [`laboratorios/`](laboratorios/): actividades reproducibles y datos sintéticos.
- [`proyectos/`](proyectos/): proyectos integradores y capstone.
- [`evaluaciones/`](evaluaciones/): rúbricas y criterios de avance.
- [`docencia/`](docencia/): metodología y guía de uso de IA.
- [`fuentes/FUENTES_OFICIALES.md`](fuentes/FUENTES_OFICIALES.md): fuentes de referencia.
- [`herramientas/`](herramientas/): scripts didácticos, datos simulados y pruebas.

## Restricciones críticas de seguridad

Este repositorio **no es un servicio meteorológico oficial, no emite alertas públicas, no ordena evacuaciones y no autoriza rescates**. En emergencias reales deben seguirse las instrucciones de SENAPRED, DMC, SHOA, DIRECTEMAR, SERNAGEOMIN, DGA y autoridades locales según la amenaza. **No esperar una notificación si existen señales naturales de tsunami**, siguiendo SENAPRED. Los ejemplos, umbrales y datos sintéticos nunca deben interpretarse como condiciones vigentes.

## Cómo empezar

1. Lee `docencia/METODOLOGIA.md` y `emergencias/00-reglas-generales.md`.
2. Revisa las clases 01–20 del primer bloque; construye una bitácora de observación local sin exposición al riesgo.
3. Completa el plan familiar de emergencia desde la fuente SENAPRED.
4. Cuando llegues a programación, usa Python y `uv` (`uv run python herramientas/calidad_datos.py --help`).
5. Completa un caso integrador y documenta supuestos, evidencia y límites.

**Nota:** los informes de aprendizaje y tableros didácticos jamás deben confundirse con boletines o alertas oficiales.
