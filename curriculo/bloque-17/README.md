# Bloque 17 · Verificación, postproceso y pronóstico probabilístico

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 16](../bloque-16/README.md) · [Bloque 18 →](../bloque-18/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟠 Predecir y aplicar | 6 | 52 | 68 | [13](../bloque-13/README.md), [16](../bloque-16/README.md) |

## 🎯 Resultado de aprendizaje

Medir la calidad de un pronóstico, corregir sesgos y comunicar probabilidades de forma honesta.

**Fuera de alcance aquí:** IA (bloque 18).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Fundamentos de la verificación"]
    M2["2 · Eventos categóricos y raros"]
    M3["3 · Pronóstico probabilístico y conjuntos"]
    M4["4 · Verificación espacial"]
    M5["5 · Postproceso y reducción de escala"]
    M6["6 · Valor, impactos y comunicación"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Fundamentos de la verificación

Define para qué se verifica y cómo se preparan pares pronóstico-observación antes de calcular cualquier puntaje.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-17-001](clase-001.md) | Por qué verificar un pronóstico y para quién | verificación administrativa, científica y económica; consistencia, calidad y valor de Murphy; usuarios y decisiones; guías de la OMM | inicial | 60 |
| [MET-17-002](clase-002.md) | Atributos de calidad de un pronóstico | sesgo y exactitud; confiabilidad y resolución; discriminación y agudeza; distribución conjunta de Murphy | inicial | 75 |
| [MET-17-003](clase-003.md) | Pares pronóstico-observación y su emparejamiento | hora de validez y plazo; interpolación de malla a punto; corrección por altitud; control de calidad previo | inicial | 75 |
| [MET-17-004](clase-004.md) | Pronósticos de referencia: climatología y persistencia | climatología como piso; persistencia a corto plazo; período independiente; comparación justa | inicial | 60 |
| [MET-17-005](clase-005.md) | Validación temporal y separación de muestras | entrenamiento, validación y prueba; orden cronológico; actualización móvil; contaminación de la evaluación | intermedio | 75 |
| [MET-17-006](clase-006.md) | Error absoluto, cuadrático y sesgo en variables continuas | MAE y RMSE; error medio; descomposición del error cuadrático; sensibilidad a valores grandes | inicial | 90 |
| [MET-17-007](clase-007.md) | Verificación por plazo y escala temporal | error según horas de antelación; ciclo diurno; promedios diarios y semanales; mezcla de estaciones del año | intermedio | 75 |
| [MET-17-008](clase-008.md) | Análisis de sesgo sistemático por región | sesgo en costa, valle y cordillera; estratificación por régimen; mapas de error; causas plausibles | intermedio | 90 |
| [MET-17-009](clase-009.md) | Diagramas de Taylor y sus límites | correlación, desviación y error centrado; comparación de varios modelos; sesgo invisible en el diagrama; alternativas complementarias | intermedio | 75 |
| [MET-17-010](clase-010.md) | Herramientas y código reproducible para verificar | bibliotecas scores y xskillscore; MET y verif; pruebas unitarias de métricas; manejo de datos faltantes | inicial | 75 |
| [MET-17-011](clase-011.md) | Variables difíciles: viento, lluvia acumulada y nubosidad | error vectorial y dirección circular; distribución con muchos ceros; puntaje SEEPS; octas y categorías | intermedio | 75 |
| [MET-17-012](clase-012.md) | Caso integrador: verificar temperaturas pronosticadas en Santiago y Valparaíso | datos sintéticos rotulados; referencias y métricas; sesgo costa-interior; informe con tamaño de muestra | intermedio | 90 |

**Producto integrador del módulo:** Plan de verificación con preguntas, pares de datos, líneas de referencia y métricas elegidas de antemano.

## Módulo 2 · Eventos categóricos y raros

Pasa de errores continuos a aciertos y fallas en eventos definidos por umbral, con especial cuidado cuando son infrecuentes.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-17-013](clase-013.md) | Matriz de contingencia de sucesos y no sucesos | aciertos, fallas y falsas alarmas; tasa base; sesgo de frecuencia; elección del umbral | inicial | 75 |
| [MET-17-014](clase-014.md) | Probabilidad de detección y razón de falsas alarmas | POD y FAR; tasa de falsa detección; diagrama de desempeño de Roebber; compromiso entre ambas | inicial | 75 |
| [MET-17-015](clase-015.md) | Puntajes CSI, ETS y Heidke | índice de éxito crítico; corrección por azar; dependencia de la tasa base; equidad de un puntaje | intermedio | 75 |
| [MET-17-016](clase-016.md) | Cobertura estratégica y puntajes impropios | sobrepronóstico deliberado; puntajes propios e impropios; incentivos del pronosticador; conjunto de métricas | intermedio | 60 |
| [MET-17-017](clase-017.md) | Verificación de eventos raros | degeneración de CSI hacia cero; índices EDI y SEDI; Peirce skill score; muestras mínimas | avanzado | 90 |
| [MET-17-018](clase-018.md) | Intervalos de confianza para los puntajes | bootstrap por bloques; comparación pareada de sistemas; prueba de Diebold-Mariano; dependencia espacial | avanzado | 75 |
| [MET-17-019](clase-019.md) | Tablas multicategoría y verificación ordenada | puntaje de Gerrity; acierto por categorías de intensidad; categorías por terciles; penalizar según distancia entre clases | intermedio | 60 |
| [MET-17-020](clase-020.md) | Umbrales por percentil y comparabilidad entre climas | percentiles locales; desierto frente a sur lluvioso; tasa base homogénea; mezcla de muestras y paradoja de Simpson | avanzado | 60 |
| [MET-17-021](clase-021.md) | Caso integrador: verificación de avisos de heladas en el valle central | umbral de cero grados en abrigo; contingencia por comuna sintética; costo de falla frente a falsa alarma; recomendación de umbral | avanzado | 90 |

**Producto integrador del módulo:** Informe de desempeño para un umbral de lluvia o helada con tabla, puntajes e intervalos.

## Módulo 3 · Pronóstico probabilístico y conjuntos

Evalúa pronósticos expresados como probabilidades o ensambles, donde la honestidad de la incertidumbre es lo que se mide.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-17-022](clase-022.md) | Puntaje de Brier y probabilidades | error cuadrático de la probabilidad; puntaje propio; referencia climatológica; cálculo manual | intermedio | 75 |
| [MET-17-023](clase-023.md) | Descomposición del puntaje de Brier | confiabilidad, resolución e incertidumbre; descomposición de Murphy; efecto de agrupar en intervalos; lectura conjunta | avanzado | 75 |
| [MET-17-024](clase-024.md) | Diagramas de confiabilidad y agudeza | frecuencia observada frente a probabilidad; líneas de no habilidad; histograma de uso; barras de consistencia | intermedio | 90 |
| [MET-17-025](clase-025.md) | Curva ROC y discriminación | POD frente a falsa detección; área bajo la curva; insensibilidad al sesgo; curva precisión-exhaustividad en eventos raros | intermedio | 75 |
| [MET-17-026](clase-026.md) | CRPS para pronósticos de distribución | integral de diferencias acumuladas; relación con el error absoluto; CRPS de un ensamble; versión ponderada en colas | avanzado | 90 |
| [MET-17-027](clase-027.md) | Diagramas de rango para conjuntos | histograma de Talagrand; formas en U y en domo; relación dispersión-error; efecto del error de observación | avanzado | 75 |
| [MET-17-028](clase-028.md) | Skill scores frente a climatología y persistencia | BSS y CRPSS; habilidad negativa; elección de la referencia; promedios engañosos de puntajes | intermedio | 75 |
| [MET-17-029](clase-029.md) | Puntajes propios, ignorancia y elección de métrica | puntaje logarítmico; propiedad de propio estricto; puntaje de energía multivariado; cuándo difieren los rankings | avanzado | 60 |
| [MET-17-030](clase-030.md) | Caso integrador: evaluar probabilidades de lluvia de un ensamble para Concepción | meteogramas de ensamble; Brier y confiabilidad; diagrama de rango; conclusión sobre subdispersión | avanzado | 90 |

**Producto integrador del módulo:** Diagnóstico gráfico y numérico de un sistema probabilístico con confiabilidad, discriminación y habilidad relativa.

## Módulo 4 · Verificación espacial

Aborda campos de precipitación y otros patrones donde un pequeño desplazamiento castiga doblemente a un pronóstico útil.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-17-031](clase-031.md) | El problema de la doble penalización en campos | desplazamiento de fase; resolución fina penalizada; observación grillada; familias de métodos | intermedio | 60 |
| [MET-17-032](clase-032.md) | Puntaje de habilidad fraccionaria FSS | fracciones en vecindades; escala útil; umbral absoluto y percentil; implementación en Python | avanzado | 90 |
| [MET-17-033](clase-033.md) | Verificación por objetos: métodos SAL y MODE | identificación de objetos; estructura, amplitud y ubicación; emparejamiento de rasgos; librería MET | avanzado | 90 |
| [MET-17-034](clase-034.md) | Observaciones de verificación en terreno complejo | estaciones escasas en la cordillera; productos satelitales y CR2MET; análisis no independiente del modelo; incertidumbre de la referencia | avanzado | 75 |
| [MET-17-035](clase-035.md) | Caso integrador: la lluvia de un río atmosférico pronosticada con desplazamiento | campo sintético rotulado; FSS por escala; objetos por cuenca; implicancia para crecidas | avanzado | 90 |

**Producto integrador del módulo:** Comparación punto a punto, por vecindad y por objetos de un campo de lluvia con sus diferencias explicadas.

## Módulo 5 · Postproceso y reducción de escala

Usa los errores diagnosticados para corregir la salida de los modelos sin destruir su información física ni su honestidad probabilística.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-17-036](clase-036.md) | Postprocesamiento estadístico y MOS | perfect prog frente a MOS; regresión por estación y plazo; actualización móvil; cambios de versión del modelo | intermedio | 90 |
| [MET-17-037](clase-037.md) | Corrección de sesgos y filtro de Kalman escalar | media móvil del error; filtro adaptativo; mapeo de cuantiles; cuidado con los extremos | intermedio | 75 |
| [MET-17-038](clase-038.md) | Reducción de escala para el pronóstico operativo | gradiente altitudinal; métodos de análogos; supuesto de estacionariedad; sesgos en precipitación andina | avanzado | 90 |
| [MET-17-039](clase-039.md) | Regresión logística y calibración de probabilidades | probabilidad de superar un umbral; regresión isotónica; predictores del ensamble; riesgo de sobreajuste | avanzado | 75 |
| [MET-17-040](clase-040.md) | EMOS: regresión no homogénea de ensambles | media y varianza como predictores; distribuciones censuradas para lluvia; minimización del CRPS; ventana de entrenamiento | avanzado | 90 |
| [MET-17-041](clase-041.md) | Promediado bayesiano de modelos BMA | mezcla ponderada de densidades; estimación por algoritmo EM; comparación con EMOS; miembros intercambiables | avanzado | 75 |
| [MET-17-042](clase-042.md) | Regresión por cuantiles en el postproceso | función de pérdida pinball; cruce de cuantiles; predictores múltiples; verificación por cuantil | avanzado | 75 |
| [MET-17-043](clase-043.md) | Coherencia espacial y temporal de campos postprocesados | cópulas empíricas ECC; Schaake shuffle; acumulados en una cuenca; trayectorias plausibles | avanzado | 60 |
| [MET-17-044](clase-044.md) | Caso integrador: corregir temperatura mínima en una estación de valle | salida cruda frente a corregida; datos de prueba posteriores; cambios en eventos de helada; límite de transferencia a otro sitio | avanzado | 90 |

**Producto integrador del módulo:** Cadena de postproceso reproducible evaluada en datos independientes frente a la salida cruda.

## Módulo 6 · Valor, impactos y comunicación

Cierra conectando la calidad medida con la utilidad para decidir y con una comunicación de probabilidades que no exagere certezas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-17-045](clase-045.md) | Valor económico y modelo costo-pérdida | razón costo-pérdida; umbral óptimo de probabilidad; curva de valor relativo; calidad no implica valor | intermedio | 90 |
| [MET-17-046](clase-046.md) | Verificación de avisos basados en impactos | Registros de impacto como observación; Tablas de contingencia para avisos; Reportes de daños como verdad de terreno; Retroalimentación entre DMC y SENAPRED | avanzado | 75 |
| [MET-17-047](clase-047.md) | Verificar impactos y avisos con datos imperfectos | reportes de daños; sesgo de reporte urbano; paradoja de la acción preventiva; evaluación cualitativa complementaria | avanzado | 60 |
| [MET-17-048](clase-048.md) | Comunicación de probabilidades al público | significado de 30 por ciento de lluvia; clase de referencia; frecuencias naturales; escalas verbales ambiguas | intermedio | 75 |
| [MET-17-049](clase-049.md) | Publicar el desempeño con honestidad | tablero de verificación periódica; selección interesada de casos; cambios documentados; lenguaje sobre limitaciones | avanzado | 60 |
| [MET-17-050](clase-050.md) | Habilidad de sistemas operativos y marcadores públicos | puntajes del ECMWF y la OMM; correlación de anomalías a 500 hPa; comparar centros con la misma verificación; hemisferio sur frente a norte | intermedio | 60 |
| [MET-17-051](clase-051.md) | Umbrales interpretables y diseño de gráficos probabilísticos | pictogramas y conos; colores y accesibilidad; pruebas de comprensión con usuarios; versión y hora de emisión | intermedio | 75 |
| [MET-17-052](clase-052.md) | Proyecto integrador: verificación y postproceso para una estación chilena | protocolo fijado de antemano; línea base, corrección y prueba; análisis de valor para un usuario; informe reproducible | avanzado | 180 |

**Producto integrador del módulo:** Panel de desempeño y guía de comunicación probabilística para un usuario chileno con decisión definida.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

