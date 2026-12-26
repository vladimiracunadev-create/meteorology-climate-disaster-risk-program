# Bloque 16 · Predicción numérica del tiempo

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 15](../bloque-15/README.md) · [Bloque 17 →](../bloque-17/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟠 Predecir y aplicar | 6 | 66 | 88 | [02](../bloque-02/README.md), [05](../bloque-05/README.md), [08](../bloque-08/README.md) |

## 🎯 Resultado de aprendizaje

Comprender cómo se construye, se inicializa y se ejecuta un modelo numérico y cuáles son sus límites.

**Fuera de alcance aquí:** verificación y postproceso (bloque 17); modelos de IA (bloque 18).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Fundamentos dinámicos de un modelo"]
    M2["2 · Métodos numéricos, mallas y coordenadas"]
    M3["3 · Condiciones iniciales y asimilación de datos"]
    M4["4 · Parametrizaciones físicas y bordes"]
    M5["5 · Predictibilidad, ensambles y modelos operativos"]
    M6["6 · Ejecución reproducible, reanálisis y costos"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Fundamentos dinámicos de un modelo

Presenta qué es un modelo numérico y cuáles ecuaciones resuelve, antes de discutir cómo se discretizan en un computador.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-16-001](clase-001.md) | De Richardson a la predicción numérica moderna | intento de Richardson de 1922; cálculos en ENIAC en 1950; mejora de la habilidad por década; centros operativos actuales | inicial | 60 |
| [MET-16-002](clase-002.md) | Estructura interna de un modelo de circulación | núcleo dinámico y física; ciclo de asimilación y pronóstico; acoplador de componentes; archivos de entrada y salida | inicial | 75 |
| [MET-16-003](clase-003.md) | Ecuaciones primitivas de la atmósfera | momento, continuidad y termodinámica; ecuación de estado y humedad; aproximación hidrostática; variables pronósticas y diagnósticas | inicial | 90 |
| [MET-16-004](clase-004.md) | Modelos hidrostáticos frente a no hidrostáticos | razón de aspecto del movimiento; aceleración vertical en convección y ondas de montaña; filtrado de ondas acústicas; costo asociado | intermedio | 75 |
| [MET-16-005](clase-005.md) | Ondas rápidas, ondas lentas y filtrado de las ecuaciones | ondas acústicas y de gravedad; ondas de Rossby; modelo barotrópico; aproximaciones anelástica y de Boussinesq | intermedio | 75 |
| [MET-16-006](clase-006.md) | Balance geostrófico e hidrostático dentro de las ecuaciones del modelo | análisis de escala; términos dominantes; ajuste geostrófico; por qué un desbalance inicial genera ondas | inicial | 75 |
| [MET-16-007](clase-007.md) | Caso integrador: un modelo barotrópico sobre el Pacífico Sur | campo inicial de 500 hPa; integración en Python; conservación de vorticidad; diferencias con la evolución observada | intermedio | 120 |

**Producto integrador del módulo:** Diagrama documentado de los componentes de un modelo y un modelo barotrópico simplificado ejecutado.

## Módulo 2 · Métodos numéricos, mallas y coordenadas

Convierte las ecuaciones continuas en operaciones discretas y muestra cómo cada decisión numérica introduce errores propios.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-16-008](clase-008.md) | Discretización de la atmósfera en diferencias finitas | puntos de malla y paso de tiempo; aproximaciones centradas y adelantadas; error de truncamiento; mallas de Arakawa | inicial | 90 |
| [MET-16-009](clase-009.md) | Esquemas de advección y estabilidad de Courant | condición CFL; esquema upwind y leapfrog; errores de fase; métodos semilagrangianos | intermedio | 90 |
| [MET-16-010](clase-010.md) | Difusión numérica artificial y control de ruido | amortiguamiento implícito; filtros e hiperdifusión; inestabilidad no lineal; pérdida de gradientes intensos | intermedio | 75 |
| [MET-16-011](clase-011.md) | Conservación de masa en la discretización | forma de flujo; volúmenes de control; fijadores de masa; deriva en integraciones largas | intermedio | 60 |
| [MET-16-012](clase-012.md) | Conservación de energía en esquemas numéricos | presupuesto energético discreto; cascada espuria a escalas pequeñas; conservación de enstrofía de Arakawa; verificación del cierre | avanzado | 60 |
| [MET-16-013](clase-013.md) | Núcleos dinámicos espectrales y de volúmenes finitos | armónicos esféricos y truncamiento; transformadas a la malla; formulación de volúmenes finitos; escalabilidad en paralelo | avanzado | 90 |
| [MET-16-014](clase-014.md) | Mallas globales y regionales | polos en la malla latitud-longitud; malla gaussiana reducida; icosaédrica y cubo-esfera; proyecciones y anidamiento | intermedio | 75 |
| [MET-16-015](clase-015.md) | Coordenadas verticales sigma que siguen el terreno | definición de sigma; niveles cercanos a la superficie; error del gradiente de presión; pendientes andinas | intermedio | 75 |
| [MET-16-016](clase-016.md) | Coordenadas híbridas de presión | transición sigma a presión; coeficientes a y b; distribución de niveles; lectura de niveles de modelo | avanzado | 60 |
| [MET-16-017](clase-017.md) | Representación del relieve en la malla | orografía suavizada; altura efectiva de los Andes; arrastre orográfico subgrilla; sesgo en valles chilenos | intermedio | 75 |
| [MET-16-018](clase-018.md) | Esquemas de integración temporal y filtros | Runge-Kutta; métodos semi-implícitos; pasos partidos para ondas rápidas; filtro de Robert-Asselin | intermedio | 75 |
| [MET-16-019](clase-019.md) | Condiciones de estabilidad y experimentos de convergencia | refinamiento de malla; orden de precisión observado; soluciones analíticas de referencia; pruebas idealizadas estándar | intermedio | 90 |
| [MET-16-020](clase-020.md) | Caso integrador: advectar una pluma sobre el relieve del valle de Santiago | experimento unidimensional y bidimensional; comparación de dos esquemas; balance de masa; datos sintéticos rotulados | avanzado | 120 |

**Producto integrador del módulo:** Cuaderno que compara esquemas de advección con medidas de estabilidad, difusión y conservación.

## Módulo 3 · Condiciones iniciales y asimilación de datos

Un buen modelo exige un buen estado inicial, construido combinando observaciones y pronóstico previo según sus errores respectivos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-16-021](clase-021.md) | Condiciones iniciales y sistema de observación global | problema de valor inicial; tipos y densidad de observaciones; vacíos en el Pacífico suroriental; inicialización y spin-up | intermedio | 75 |
| [MET-16-022](clase-022.md) | Análisis objetivo e interpolación óptima | correcciones sucesivas de Cressman; campo de fondo; covarianzas de error; incremento de análisis | intermedio | 90 |
| [MET-16-023](clase-023.md) | Asimilación de datos como estimación estadística | combinación ponderada de dos estimaciones; teorema de Bayes; operador de observación; control de calidad de entrada | intermedio | 75 |
| [MET-16-024](clase-024.md) | Asimilación variacional 3D-Var | función de costo; matriz B y matriz R; minimización iterativa; balance entre masa y viento | avanzado | 90 |
| [MET-16-025](clase-025.md) | Asimilación variacional 4D-Var | ventana de asimilación; modelo adjunto y tangente lineal; formulación incremental; uso en el IFS | avanzado | 90 |
| [MET-16-026](clase-026.md) | Filtro de Kalman por conjuntos | covarianzas dependientes del flujo; localización e inflación; implementación en Lorenz 96; métodos híbridos | avanzado | 120 |
| [MET-16-027](clase-027.md) | Asimilación de radiancias satelitales | modelo de transferencia radiativa RTTOV; corrección de sesgo variacional; canales afectados por nubes; impacto en el hemisferio sur | avanzado | 75 |
| [MET-16-028](clase-028.md) | Observaciones de radar en la asimilación | velocidad radial; reflectividad y latent heat nudging; resolución convectiva; escasez de radares en Chile | avanzado | 75 |
| [MET-16-029](clase-029.md) | Errores de observación, de representatividad y monitoreo | matriz de covarianza de observaciones; innovaciones y residuos; listas de rechazo; diagnósticos de Desroziers | intermedio | 60 |
| [MET-16-030](clase-030.md) | Inicialización, balance y puesta en marcha del modelo | filtro digital; incrementos analíticos IAU; spin-up de precipitación; arranque en frío y en caliente | avanzado | 60 |
| [MET-16-031](clase-031.md) | Caso integrador: el valor de las radiosondas chilenas en un sistema reducido | experimento de negación de datos; comparación de análisis y pronóstico; relevancia de radiosondas chilenas; informe de resultados | avanzado | 90 |

**Producto integrador del módulo:** Ejercicio de análisis objetivo y filtro por conjuntos sobre un sistema reducido con métricas de ajuste.

## Módulo 4 · Parametrizaciones físicas y bordes

Trata los procesos que la malla no resuelve y las condiciones en superficie y contorno que gobiernan el resultado.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-16-032](clase-032.md) | Qué es una parametrización y el problema del cierre | escalas subgrilla; columna física independiente; parámetros ajustables; consciencia de escala | intermedio | 60 |
| [MET-16-033](clase-033.md) | Parametrización de radiación | esquema RRTMG; bandas de onda corta y larga; interacción con nubes y aerosoles; frecuencia de llamada | avanzado | 75 |
| [MET-16-034](clase-034.md) | Parametrización de la superficie terrestre | modelo Noah-MP; rugosidad y albedo; uso de suelo; flujos de calor y humedad | intermedio | 75 |
| [MET-16-035](clase-035.md) | Interacción suelo-atmósfera y memoria de la humedad | humedad del suelo inicial; acoplamiento con la temperatura máxima; nieve en el suelo; spin-up hidrológico | avanzado | 75 |
| [MET-16-036](clase-036.md) | Capa límite turbulenta parametrizada | esquemas locales y no locales; energía cinética turbulenta; YSU y MYNN; sesgo en capa estable de valles | avanzado | 75 |
| [MET-16-037](clase-037.md) | Parametrización de nubes y precipitación | fracción nubosa; condensación a gran escala; autoconversión de gotas a lluvia; acoplamiento con radiación | intermedio | 75 |
| [MET-16-038](clase-038.md) | Esquemas de microfísica comparados | momento simple y doble; especies de hidrometeoros; esquemas Thompson y Morrison; efecto en la cota de nieve | avanzado | 90 |
| [MET-16-039](clase-039.md) | Convección parametrizada frente a explícita | esquemas de flujo de masa; zona gris entre 1 y 10 kilómetros; modelos que permiten convección; doble conteo | avanzado | 90 |
| [MET-16-040](clase-040.md) | Condiciones de contorno laterales y anidamiento | zona de relajación; frecuencia de actualización; dominio y entrada de sistemas desde el Pacífico; error heredado del modelo global | avanzado | 75 |
| [MET-16-041](clase-041.md) | Superficie marina variable como condición de borde | temperatura del mar fija o actualizada; corriente de Humboldt y surgencia; rugosidad por oleaje; efecto en la niebla costera | avanzado | 60 |
| [MET-16-042](clase-042.md) | Lagos, ciudades, glaciares y aerosoles en los modelos | esquema de dosel urbano; modelo de lago; superficies de hielo; aerosoles prescritos e interactivos | avanzado | 75 |
| [MET-16-043](clase-043.md) | Caso integrador: sensibilidad de una lluvia orográfica a la física | dos esquemas de microfísica; comparación de acumulados; cota de nieve en la cordillera central; cautela al generalizar un caso | avanzado | 90 |

**Producto integrador del módulo:** Tabla de sensibilidad que documenta cómo cambia un pronóstico al modificar un esquema físico o un borde.

## Módulo 5 · Predictibilidad, ensambles y modelos operativos

Explica por qué el pronóstico tiene un horizonte, cómo se cuantifica su dispersión y qué sistemas reales se utilizan.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-16-044](clase-044.md) | Caos atmosférico y el sistema de Lorenz | sensibilidad a condiciones iniciales; atractor de Lorenz; exponente de Lyapunov; experimento numérico reproducible | intermedio | 90 |
| [MET-16-045](clase-045.md) | Horizonte de predictibilidad según la escala | cascada de error desde escalas pequeñas; límite cercano a dos semanas; dependencia del régimen; resolución frente a predictibilidad | intermedio | 75 |
| [MET-16-046](clase-046.md) | Resolución espacial y sus rendimientos | resolución efectiva frente a nominal; costo al duplicar la malla; detalle no equivale a exactitud; fenómenos resolubles | intermedio | 60 |
| [MET-16-047](clase-047.md) | Modelos globales IFS, GFS e ICON | resolución y ciclos diarios; datos abiertos disponibles; diferencias de núcleo y asimilación; cambios de versión | intermedio | 75 |
| [MET-16-048](clase-048.md) | Modelos regionales y el modelo WRF | núcleo ARW; reducción dinámica de escala; sistemas usados en Chile; valor agregado y límites | intermedio | 75 |
| [MET-16-049](clase-049.md) | Pronóstico por conjuntos | media y dispersión; relación dispersión-error; sistemas ENS y GEFS; diagramas de espagueti | intermedio | 75 |
| [MET-16-050](clase-050.md) | Perturbación de las condiciones iniciales | vectores singulares; métodos breeding; ensamble de asimilaciones; muestreo de la incertidumbre del análisis | avanzado | 75 |
| [MET-16-051](clase-051.md) | Perturbación de la física en ensambles | tendencias perturbadas estocásticamente; ensambles multifísica; parámetros perturbados; dispersión insuficiente | avanzado | 60 |
| [MET-16-052](clase-052.md) | Incertidumbre estructural y paramétrica | elección de ecuaciones y esquemas; calibración de parámetros; ensambles multimodelo; límites del consenso | avanzado | 75 |
| [MET-16-053](clase-053.md) | Modelos acoplados océano-atmósfera | intercambio de flujos; oleaje y hielo marino; deriva del acoplado; uso desde el medio plazo al estacional | avanzado | 75 |
| [MET-16-054](clase-054.md) | Regímenes de predictibilidad sobre Chile | situaciones de baja segregada; bloqueos y transiciones; corridas inconsistentes; indicadores de confianza | avanzado | 60 |
| [MET-16-055](clase-055.md) | Caso integrador: ensambles ante un sistema frontal en Chile | meteogramas para tres ciudades; corridas sucesivas; escenarios y probabilidades; qué decisión admite la dispersión | avanzado | 90 |

**Producto integrador del módulo:** Meteograma de ensamble interpretado con comparación documentada entre modelos globales y regionales.

## Módulo 6 · Ejecución reproducible, reanálisis y costos

Lleva lo aprendido a la práctica computacional con datos abiertos, configuración trazable y conciencia del gasto de recursos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-16-056](clase-056.md) | Reanálisis atmosféricos y ERA5 | sistema de asimilación congelado; variables de distinta confiabilidad; discontinuidades por cambios de observación; diferencia con una observación | intermedio | 75 |
| [MET-16-057](clase-057.md) | Descarga programática de ERA5 y formatos GRIB | Climate Data Store y su API; selección de dominio y niveles; lectura con cfgrib y xarray; credenciales fuera del repositorio | intermedio | 90 |
| [MET-16-058](clase-058.md) | Preparar un dominio de WRF con WPS | geogrid, ungrib y metgrid; elección de dominios y anidados; niveles verticales; datos estáticos de terreno | avanzado | 120 |
| [MET-16-059](clase-059.md) | Configuración reproducible de WRF | archivo namelist versionado; contenedor y versiones de compilación; suma de verificación de entradas; bitácora de corridas | avanzado | 120 |
| [MET-16-060](clase-060.md) | Comparar salidas del modelo con observaciones | extracción en puntos de estación; corrección por altitud; series y mapas de diferencia; error de representatividad | avanzado | 90 |
| [MET-16-061](clase-061.md) | Costo computacional y huella energética | escalamiento paralelo; núcleos hora y almacenamiento; consumo eléctrico y emisiones; elegir la resolución suficiente | avanzado | 75 |
| [MET-16-062](clase-062.md) | Fundamentos de computación paralela para modelos | descomposición de dominio; MPI y OpenMP; aceleración con GPU; cuellos de botella de entrada y salida | avanzado | 75 |
| [MET-16-063](clase-063.md) | Recursos de cómputo para modelar en Chile: el NLHPC | Laboratorio Nacional de Computación de Alto Rendimiento; cómo dimensionar una solicitud; nube frente a clúster; alternativas de bajo costo | avanzado | 45 |
| [MET-16-064](clase-064.md) | Leer campos en niveles nativos e interpolar a presión y altura | conversión de coordenadas híbridas; librería wrf-python; cálculo de altura geopotencial; errores bajo el suelo | intermedio | 75 |
| [MET-16-065](clase-065.md) | Documentar y compartir una corrida reproducible | metadatos CF; licencias de datos de entrada; repositorio de scripts; ficha de experimento | intermedio | 60 |
| [MET-16-066](clase-066.md) | Proyecto integrador de hindcast regional documentado | evento chileno seleccionado y justificado; configuración de control y sensibilidad; contraste con estaciones; informe de límites y reproducibilidad | avanzado | 180 |

**Producto integrador del módulo:** Hindcast regional documentado con configuración versionada, comparación con estaciones y estimación de costo.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

