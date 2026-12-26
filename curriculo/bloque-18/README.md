# Bloque 18 · Inteligencia artificial aplicada a la meteorología

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 17](../bloque-17/README.md) · [Bloque 19 →](../bloque-19/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟠 Predecir y aplicar | 6 | 62 | 83 | [05](../bloque-05/README.md), [13](../bloque-13/README.md), [16](../bloque-16/README.md), [17](../bloque-17/README.md) |

## 🎯 Resultado de aprendizaje

Construir y evaluar modelos de aprendizaje automático con comparación justa frente a líneas base y modelos físicos.

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Problema, datos y evaluación justa"]
    M2["2 · Modelos tabulares y clasificación de eventos"]
    M3["3 · Redes neuronales para series y campos"]
    M4["4 · Nowcasting y modelos globales de IA"]
    M5["5 · Probabilidad, explicabilidad y robustez"]
    M6["6 · Operación responsable y gobernanza"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Problema, datos y evaluación justa

Antes de entrenar modelos se define la tarea, se arman datos sin fugas y se fijan las líneas base que habrá que superar.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-18-001](clase-001.md) | Aprendizaje automático aplicado al tiempo: tareas y límites | aprendizaje supervisado y no supervisado; regresión, clasificación y generación; emulación frente a corrección; cuándo no usar IA | inicial | 60 |
| [MET-18-002](clase-002.md) | Entorno de experimentación y reproducibilidad en aprendizaje automático | cuadernos y scripts; semillas y determinismo; registro de experimentos; cómputo disponible y costo | inicial | 75 |
| [MET-18-003](clase-003.md) | Datos de entrenamiento y construcción de etiquetas | variables de estaciones y ERA5; definición del evento y ventana; calidad y sesgo de etiquetas; ficha del conjunto de datos | inicial | 90 |
| [MET-18-004](clase-004.md) | Separación cronológica de entrenamiento, validación y prueba | corte temporal; brecha entre particiones; prueba usada una sola vez; cambio climático dentro del registro | inicial | 75 |
| [MET-18-005](clase-005.md) | Fuga temporal en ventanas y rezagos | predictores del futuro; ventanas solapadas; suavizado centrado; pruebas automáticas de fuga | intermedio | 75 |
| [MET-18-006](clase-006.md) | Separación por evento y por estación | agrupar tormentas completas; dejar estaciones fuera; transferencia territorial; validación por grupos | intermedio | 75 |
| [MET-18-007](clase-007.md) | Dependencia espacial entre estaciones vecinas | correlación entre sitios; bloques geográficos; desempeño inflado; distancia de exclusión | intermedio | 60 |
| [MET-18-008](clase-008.md) | Imputación entrenada solo con datos históricos | transformadores ajustados en entrenamiento; tuberías de scikit-learn; indicador de dato faltante; disponibilidad en tiempo real | intermedio | 75 |
| [MET-18-009](clase-009.md) | Persistencia y climatología como líneas base | persistencia por plazo; climatología diaria; regresión simple y modelo numérico crudo; mismo conjunto de prueba | inicial | 75 |
| [MET-18-010](clase-010.md) | Caso integrador: diseñar el experimento de heladas en Curicó | objetivo y plazo de 12 horas; datos sintéticos rotulados; plan contra fugas; líneas base calculadas | intermedio | 90 |

**Producto integrador del módulo:** Protocolo de experimento con objetivo, particiones, líneas base y criterios de éxito fijados de antemano.

## Módulo 2 · Modelos tabulares y clasificación de eventos

Construye y ajusta los modelos más transparentes y robustos para datos de estaciones antes de recurrir a redes profundas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-18-011](clase-011.md) | Ingeniería de características meteorológicas | rezagos y tendencias; codificación seno-coseno del tiempo; componentes del viento; variables derivadas físicas | intermedio | 75 |
| [MET-18-012](clase-012.md) | Rasgos geográficos para generalizar entre sitios | altitud y distancia al mar; orientación y pendiente; índices topográficos; riesgo de memorizar la estación | intermedio | 60 |
| [MET-18-013](clase-013.md) | Regresión regularizada para variables continuas | mínimos cuadrados; penalizaciones ridge y lasso; estandarización de predictores; interpretación de coeficientes | inicial | 90 |
| [MET-18-014](clase-014.md) | Clasificación de eventos meteorológicos | regresión logística; umbral de decisión; probabilidad de salida; matriz de contingencia | intermedio | 75 |
| [MET-18-015](clase-015.md) | Desbalance de clases en fenómenos infrecuentes | ponderación y remuestreo; pérdida focal; efecto sobre la calibración; prevalencia real en la prueba | intermedio | 75 |
| [MET-18-016](clase-016.md) | Métricas para eventos raros en modelos de IA | curva precisión-exhaustividad; CSI y SEDI; engaño de la exactitud global; costo de cada error | intermedio | 60 |
| [MET-18-017](clase-017.md) | Árboles de decisión y ensamblados | particiones recursivas; bagging y boosting; sobreajuste y profundidad; extrapolación nula fuera del rango | intermedio | 75 |
| [MET-18-018](clase-018.md) | Bosques aleatorios para ocurrencia e intensidad de lluvia | modelo en dos etapas; error fuera de bolsa; importancia por permutación; suavizado de extremos | intermedio | 90 |
| [MET-18-019](clase-019.md) | Gradient boosting para corregir temperatura | XGBoost y LightGBM; predecir el residuo del modelo numérico; parada temprana; comparación con MOS | intermedio | 90 |
| [MET-18-020](clase-020.md) | Ajuste de hiperparámetros sin contaminar la prueba | validación anidada temporal; búsqueda aleatoria y bayesiana; registro de intentos; semillas múltiples | avanzado | 75 |
| [MET-18-021](clase-021.md) | Máquinas de vectores, vecinos cercanos y procesos gaussianos | núcleos y márgenes; búsqueda de análogos; incertidumbre de un proceso gaussiano; escalado con muchos datos | intermedio | 60 |
| [MET-18-022](clase-022.md) | Caso integrador: clasificar lluvia intensa diaria en una cuenca del Biobío | predictores de ERA5 y estaciones; comparación de modelos; puntajes por temporada; análisis de fallos | intermedio | 90 |

**Producto integrador del módulo:** Comparación reproducible de modelos lineales y de árboles para temperatura y lluvia frente a sus líneas base.

## Módulo 3 · Redes neuronales para series y campos

Introduce el aprendizaje profundo desde la red básica hasta arquitecturas espaciales y de grafos, justificando cada complejidad añadida.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-18-023](clase-023.md) | Redes neuronales básicas y entrenamiento | perceptrón multicapa; retropropagación del error; función de pérdida y optimizador Adam; regularización y parada temprana | intermedio | 90 |
| [MET-18-024](clase-024.md) | Embeddings de variables y estaciones | representaciones densas; identificador de estación; variables categóricas de calendario; generalización a sitios nuevos | avanzado | 60 |
| [MET-18-025](clase-025.md) | Modelos de series temporales: del autorregresivo al aprendizaje profundo | AR y ARIMA como referencia; ventanas supervisadas; horizonte múltiple; manejo de la estacionalidad | intermedio | 75 |
| [MET-18-026](clase-026.md) | Redes LSTM para series de estaciones | compuertas de memoria; secuencias de entrada; desvanecimiento del gradiente; pronóstico a varios pasos | avanzado | 90 |
| [MET-18-027](clase-027.md) | Redes convolucionales temporales | convoluciones causales; dilatación y campo receptivo; paralelismo frente a LSTM; fuga por relleno | avanzado | 75 |
| [MET-18-028](clase-028.md) | Aprendizaje profundo espacial y convoluciones | campos como imágenes; filtros y campo receptivo; aumentos físicamente inválidos; bordes del dominio | avanzado | 75 |
| [MET-18-029](clase-029.md) | Redes convolucionales y U-Net para precipitación | arquitectura codificador-decodificador; conexiones de salto; pérdidas ponderadas; problema del campo borroso | avanzado | 120 |
| [MET-18-030](clase-030.md) | Transformers para variables atmosféricas | mecanismo de atención; parches y codificación posicional; atención espacio-temporal; costo de memoria | avanzado | 90 |
| [MET-18-031](clase-031.md) | Redes de grafos para sensores irregulares | nodos y aristas geográficas; paso de mensajes; estaciones que entran y salen; mallas icosaédricas | avanzado | 90 |
| [MET-18-032](clase-032.md) | Caso integrador: estimar precipitación en la zona central desde campos | entradas de ERA5 y objetivo CR2MET; entrenamiento reproducible; evaluación por estrato de intensidad; comparación con bosque aleatorio | avanzado | 90 |

**Producto integrador del módulo:** Red entrenada para una tarea espacial o temporal, con curvas, costo y comparación contra el mejor modelo tabular.

## Módulo 4 · Nowcasting y modelos globales de IA

Revisa las aplicaciones de mayor impacto reciente, comparándolas siempre con extrapolación clásica y con modelos dinámicos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-18-033](clase-033.md) | Nowcasting con flujo óptico | campo de desplazamiento; Lucas-Kanade y semilagrangiano; pysteps como línea base; límite de crecimiento de celdas | intermedio | 90 |
| [MET-18-034](clase-034.md) | Nowcasting de precipitación con aprendizaje profundo | ConvLSTM y modelos generativos; DGMR y NowcastNet; nitidez frente a acierto; evaluación por antelación y umbral | avanzado | 90 |
| [MET-18-035](clase-035.md) | Trayectorias e intensidad de tormentas | seguimiento de celdas y ciclones; predicción de desplazamiento; incertidumbre de la trayectoria; mapas sin falsa precisión | avanzado | 75 |
| [MET-18-036](clase-036.md) | Modelos fundacionales: GraphCast, Pangu, FourCastNet y AIFS | entrenamiento sobre ERA5; autorregresión en pasos de seis horas; preentrenamiento y ajuste fino; pesos abiertos y licencias | avanzado | 90 |
| [MET-18-037](clase-037.md) | Diferencias entre modelos de IA y modelos dinámicos | conservación y coherencia física; dependencia del análisis inicial; costo de inferencia; suavizado y extremos récord | avanzado | 75 |
| [MET-18-038](clase-038.md) | Modelos híbridos físico-estadísticos | corrección de residuos; parametrizaciones aprendidas; modelo híbrido NeuralGCM; restricciones físicas en la pérdida | avanzado | 90 |
| [MET-18-039](clase-039.md) | Emulación de parametrizaciones y componentes de modelos | emular radiación o convección; estabilidad al acoplar; leyes de conservación; aceleración obtenida | avanzado | 60 |
| [MET-18-040](clase-040.md) | Reducción de escala con aprendizaje profundo | superresolución de campos; consistencia con la grilla gruesa; relieve como entrada; extremos mal reproducidos | avanzado | 75 |
| [MET-18-041](clase-041.md) | Caso integrador: IA global frente a un río atmosférico en Chile | evento de junio de 2023; intensidad de lluvia y viento; contraste con IFS y estaciones; qué no se puede concluir de un caso | avanzado | 120 |

**Producto integrador del módulo:** Informe comparativo de un modelo fundacional abierto frente a un modelo numérico sobre un caso chileno.

## Módulo 5 · Probabilidad, explicabilidad y robustez

Exige a los modelos decir cuánto no saben, explicar su comportamiento y resistir condiciones distintas de las de entrenamiento.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-18-042](clase-042.md) | Predicción probabilística y ensambles de modelos de IA | salida como distribución; pérdida CRPS; ensambles profundos; modelos de difusión como GenCast | intermedio | 75 |
| [MET-18-043](clase-043.md) | Cuantiles condicionales con árboles | pérdida pinball; bosques de regresión cuantílica; cruce de cuantiles; colas poco muestreadas | avanzado | 75 |
| [MET-18-044](clase-044.md) | Calibración de probabilidades en modelos entrenados | diagrama de confiabilidad; Platt e isotónica; conjunto de calibración separado; recalibración tras remuestreo | intermedio | 75 |
| [MET-18-045](clase-045.md) | Predicción conformal en datos temporales | cobertura marginal; método split conformal; violación de intercambiabilidad; versiones adaptativas | avanzado | 90 |
| [MET-18-046](clase-046.md) | Evaluación de intervalos predictivos | cobertura y ancho; puntaje de intervalo de Winkler; cobertura condicional por estrato; estaciones con peor desempeño | avanzado | 60 |
| [MET-18-047](clase-047.md) | Incertidumbre epistémica y aleatoria | ruido irreducible frente a falta de datos; dropout de Monte Carlo; desacuerdo entre modelos; señal de abstención | avanzado | 60 |
| [MET-18-048](clase-048.md) | Explicabilidad y análisis de sensibilidad | dependencia parcial; perturbación de entradas; mapas de saliencia; predictores correlacionados | intermedio | 75 |
| [MET-18-049](clase-049.md) | SHAP y los límites de la interpretabilidad | valores de Shapley; explicación local y global; asociación no es causalidad; inestabilidad de las atribuciones | avanzado | 75 |
| [MET-18-050](clase-050.md) | Cambio de distribución entre climas y épocas | desplazamiento de covariables y de concepto; megasequía como régimen distinto; cambio de instrumentos; versiones del modelo numérico | avanzado | 75 |
| [MET-18-051](clase-051.md) | Evaluación fuera de distribución | dejar fuera años extremos; transferencia a otra región; récords no vistos; degradación medida | avanzado | 75 |
| [MET-18-052](clase-052.md) | Datos sintéticos para escenarios raros | simulación física y generadores; rotulado obligatorio; prueba solo con datos reales; riesgo de amplificar artefactos | avanzado | 75 |
| [MET-18-053](clase-053.md) | Caso integrador: auditar un modelo de lluvia en el desierto de Atacama | evento de marzo de 2015 fuera de muestra; intervalos y alertas de incertidumbre; atribuciones bajo cambio de régimen; criterio de abstención | avanzado | 90 |

**Producto integrador del módulo:** Ficha de incertidumbre, interpretación y robustez de un modelo con sus límites de uso declarados.

## Módulo 6 · Operación responsable y gobernanza

Lleva el modelo a un entorno de uso con monitoreo, seguridad, equidad territorial y una persona que decide y responde.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-18-054](clase-054.md) | MLOps de modelos meteorológicos | versionado de datos, código y modelo; pipeline de inferencia programado; entornos en contenedores; reversión a una versión previa | avanzado | 90 |
| [MET-18-055](clase-055.md) | Detección de deriva y reentrenamiento controlado | monitoreo de entradas y errores; umbrales de aviso; modelo retador en sombra; aprobación antes de reemplazar | avanzado | 75 |
| [MET-18-056](clase-056.md) | Seguridad de los modelos de predicción | envenenamiento y manipulación de sensores; validación de entradas; cadena de suministro de pesos; modo degradado | avanzado | 60 |
| [MET-18-057](clase-057.md) | Auditoría de sesgos territoriales | error por región y altitud; comunas rurales con pocas estaciones; pueblos originarios y zonas aisladas; mitigación y declaración de vacíos | avanzado | 75 |
| [MET-18-058](clase-058.md) | Gobernanza, trazabilidad y auditoría del modelo | ficha de modelo y de datos; responsables definidos; NIST AI RMF y política nacional de IA; registro de decisiones | avanzado | 75 |
| [MET-18-059](clase-059.md) | Asistente de IA con aprobación humana | borradores verificables con fuentes; alucinaciones del modelo; persona que aprueba y firma; prohibición de emitir alertas automáticas | avanzado | 75 |
| [MET-18-060](clase-060.md) | Explicaciones para usuarios no técnicos | mensaje sobre qué se predijo y con qué confianza; evitar antropomorfismo; frecuencias naturales; canal para reportar errores | intermedio | 60 |
| [MET-18-061](clase-061.md) | Comparación justa entre IA y predicción numérica | mismas verificaciones y análisis inicial; observaciones independientes; costo total de entrenamiento e inferencia; informe de ventajas y fallas | avanzado | 120 |
| [MET-18-062](clase-062.md) | Proyecto integrador: pronóstico experimental reproducible | caso chileno con protocolo previo; líneas base, modelo e intervalos; monitoreo y ficha del modelo; rótulo de producto no oficial | avanzado | 180 |

**Producto integrador del módulo:** Sistema experimental con registro, monitoreo, ficha del modelo y aprobación humana antes de difundir salidas.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

