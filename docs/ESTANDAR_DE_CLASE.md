<div align="center">

# 🧱 Estándar de clase

**Meteorología, Clima y Riesgo de Desastres · 27 bloques · 6 etapas**

[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Índice](../curriculo/INDICE.md) · [📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)

</div>

---

Cada clase pasa por dos estados. El constructor ([`construir.py`](../herramientas/construir.py)) valida ambos y el CI rechaza cualquier clase que no cumpla.

| Estado | Fuente | Qué contiene |
|---|---|---|
| 🗂️ **Planificada** | `datos/plan/bloque-XX.json` | Título, módulo, nivel, duración, prerrequisitos, 3 a 6 contenidos específicos y enlaces al material de la edición anterior |
| ✅ **Desarrollada** | `datos/clases/bloque-XX/*.json` | Todo lo anterior más los componentes de la tabla siguiente |

![Componentes de cada clase](../assets/ciclo-clase.svg)

## Prerrequisitos

Cada clase declara de 0 a 4 prerrequisitos **pedagógicos** (lo que debe saberse antes, no la posición en la lista): un número para una clase anterior del mismo bloque o un ID `MET-BB-NNN` para una clase de un bloque anterior. El constructor rechaza prerrequisitos inexistentes, posteriores o repetidos.

## Componentes de una clase desarrollada

| Componente | Mínimo exigido |
|---|---|
| Pregunta guía y propósito | Pregunta de ≥6 palabras; propósito de ≥15 |
| Objetivos | 3 a 6, observables |
| Conceptos clave | 3 a 8, con definición propia |
| Desarrollo | 3 a 6 secciones de ≥50 palabras (≥220 en total) |
| Formulación | Opcional; con variables, significado y unidades |
| Esquema | Diagrama causal de 3 a 8 nodos (Mermaid) |
| Ejemplo resuelto | ≥2 pasos razonados |
| En Chile | Contexto nacional real (≥25 palabras) |
| Errores frecuentes | 2 a 5 |
| Práctica segura | ≥3 pasos, producto y condición de seguridad |
| Ejercicios | 3 a 5 (básico, intermedio, desafío) con solución razonada |
| Recuperación activa | 3 a 6 preguntas |
| Fuentes | 2 a 6 IDs de la [bibliografía cerrada](../fuentes/BIBLIOGRAFIA.md) |
| Cierre | ≥15 palabras |

La clase modelo es [`datos/EJEMPLO_CLASE.json`](../datos/EJEMPLO_CLASE.json) (ecuación de Clausius-Clapeyron).

## Cómo se desarrolla una clase

1. Toma su ficha de plan: título, contenidos y prerrequisitos ya están fijados.
2. Redáctala en `datos/clases/bloque-XX/` con el mismo número `n`, siguiendo el [prompt maestro](../docencia/PROMPT_MAESTRO.md).
3. Ejecuta `python3 herramientas/construir.py --bloque XX` hasta que pase.
4. Abre un pull request; la revisión experta del bloque decide su publicación.
