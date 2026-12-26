# Bloque 13 · Estadística y análisis de datos meteorológicos

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 12](../bloque-12/README.md) · [Bloque 14 →](../bloque-14/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟣 Observar y analizar | 6 | 62 | 86 | [02](../bloque-02/README.md), [05](../bloque-05/README.md) |

## 🎯 Resultado de aprendizaje

Analizar series y campos meteorológicos con estadística apropiada, cuantificando incertidumbre y extremos.

**Fuera de alcance aquí:** verificación de pronósticos (bloque 17).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Describir y preparar datos meteorológicos"]
    M2["2 · Probabilidad e inferencia"]
    M3["3 · Relaciones y series temporales"]
    M4["4 · Climatologías, cambios y homogeneidad"]
    M5["5 · Valores extremos y períodos de retorno"]
    M6["6 · Campos espaciales y validación"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Describir y preparar datos meteorológicos

Todo análisis comienza conociendo el origen, la calidad y la forma de los datos antes de calcular cualquier estadístico.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-13-001](clase-001.md) | Anatomía de una serie meteorológica y sus metadatos | variables instantáneas y acumuladas; hora UTC y día pluviométrico; códigos de dato faltante; lectura de CSV con biblioteca estándar y pandas | inicial | 60 |
| [MET-13-002](clase-002.md) | Entorno reproducible de análisis en Python | cuaderno frente a script; entornos virtuales y versiones; manejo de fechas y zonas horarias; semillas y rutas relativas | inicial | 75 |
| [MET-13-003](clase-003.md) | Procedencia y licencias de datos climáticos | Dirección Meteorológica de Chile y DGA; Explorador Climático del CR2; licencias Creative Commons; cita de datos con fecha de descarga | inicial | 60 |
| [MET-13-004](clase-004.md) | Estadística descriptiva de variables meteorológicas | media, mediana y moda; desviación estándar y rango intercuartílico; asimetría de la precipitación diaria; media circular del viento | inicial | 75 |
| [MET-13-005](clase-005.md) | Estadística robusta frente a datos contaminados | media recortada y winsorizada; desviación absoluta mediana; punto de quiebre; comparación con un error de digitación | inicial | 75 |
| [MET-13-006](clase-006.md) | Valores atípicos y reglas de calidad antes del análisis | extremo real frente a error; pruebas de rango e interquartiles; verificación con estaciones vecinas; bitácora de decisiones | intermedio | 75 |
| [MET-13-007](clase-007.md) | Cuantiles, percentiles y distribución empírica | función de distribución acumulada empírica; posiciones de graficación; percentiles 90, 95 y 99; definiciones alternativas de cuantil | inicial | 75 |
| [MET-13-008](clase-008.md) | Visualización responsable de series y campos | histogramas y diagramas de caja; ejes truncados engañosos; paletas perceptualmente uniformes; mapa con incertidumbre visible | inicial | 75 |
| [MET-13-009](clase-009.md) | Muestreo, representatividad y sesgos de selección | población y muestra climática; sesgo de supervivencia de estaciones; datos faltantes no aleatorios; cobertura desigual entre valle y cordillera | intermedio | 75 |
| [MET-13-010](clase-010.md) | Agregación temporal y completitud de los datos | de horario a diario y mensual; sumas frente a promedios; umbral mínimo de datos; día pluviométrico de 08 a 08 horas | inicial | 60 |
| [MET-13-011](clase-011.md) | Caso integrador: perfil descriptivo de la lluvia en Quinta Normal | totales anuales y días con lluvia; mediana frente a promedio; períodos con vacíos; informe con limitaciones explícitas | intermedio | 90 |

**Producto integrador del módulo:** Cuaderno exploratorio reproducible de una serie diaria con procedencia, calidad y descripción robusta documentadas.

## Módulo 2 · Probabilidad e inferencia

Introduce modelos de probabilidad y el razonamiento inferencial necesario para afirmar algo más allá de la muestra observada.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-13-012](clase-012.md) | Probabilidad y frecuencia en fenómenos meteorológicos | probabilidad condicional; independencia y persistencia de días lluviosos; teorema de Bayes y tasa base; cadenas de Markov de dos estados | inicial | 60 |
| [MET-13-013](clase-013.md) | Distribuciones normal y log-normal | parámetros y estandarización; transformación logarítmica; temperatura y concentraciones; gráfico cuantil-cuantil | inicial | 75 |
| [MET-13-014](clase-014.md) | Distribución gamma para precipitación acumulada | forma y escala; tratamiento de los ceros; método de momentos y máxima verosimilitud; índice de precipitación estandarizado | intermedio | 75 |
| [MET-13-015](clase-015.md) | Distribución de Weibull para la velocidad del viento | parámetros de forma y escala; distribución de Rayleigh como caso; densidad de potencia eólica; ajuste en sitios costeros | intermedio | 60 |
| [MET-13-016](clase-016.md) | Pruebas de bondad de ajuste y selección de distribución | Kolmogorov-Smirnov y Anderson-Darling; criterios AIC y BIC; parámetros estimados de la misma muestra; inspección de colas | intermedio | 75 |
| [MET-13-017](clase-017.md) | Intervalos de confianza para estadísticos climáticos | error estándar de la media; teorema central del límite; interpretación correcta de la cobertura; tamaño efectivo de muestra | intermedio | 75 |
| [MET-13-018](clase-018.md) | Pruebas de hipótesis y significancia en clima | hipótesis nula y valor p; errores de tipo I y II; pruebas no paramétricas de Mann-Whitney; significancia de campo y comparaciones múltiples | intermedio | 90 |
| [MET-13-019](clase-019.md) | Bootstrap para estimar incertidumbre | remuestreo con reemplazo; intervalo percentil; semilla y reproducibilidad; fallas con extremos y muestras cortas | intermedio | 75 |
| [MET-13-020](clase-020.md) | Distribuciones discretas para conteo de eventos | distribución binomial; distribución de Poisson; binomial negativa y sobredispersión; heladas y días de lluvia intensa | intermedio | 75 |
| [MET-13-021](clase-021.md) | Estadística circular para dirección del viento y fechas | media vectorial; distribución de von Mises; rosa de vientos; fecha media de la primera helada | intermedio | 60 |
| [MET-13-022](clase-022.md) | Caso integrador: ¿cambió la temperatura máxima en Santiago? | comparación de dos períodos; tamaño del efecto e intervalo; autocorrelación y urbanización como confusores; conclusión sin sobreafirmar | intermedio | 90 |

**Producto integrador del módulo:** Informe de ajuste de distribuciones e intervalos de confianza para dos variables de una estación chilena.

## Módulo 3 · Relaciones y series temporales

Pasa de una variable a las relaciones entre varias y a la dependencia en el tiempo que invalida muchos supuestos simples.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-13-023](clase-023.md) | Correlación de Pearson, Spearman y Kendall | covarianza estandarizada; relaciones monótonas; sensibilidad a extremos; correlación espuria por estacionalidad | intermedio | 60 |
| [MET-13-024](clase-024.md) | Correlación versus causalidad en variables atmosféricas | variables confusoras; causa común de ENSO; mecanismo físico como evidencia; causalidad de Granger y sus límites | intermedio | 75 |
| [MET-13-025](clase-025.md) | Regresión lineal simple y diagnóstico de residuos | mínimos cuadrados; coeficiente de determinación; heterocedasticidad y normalidad de residuos; extrapolación fuera del rango | intermedio | 90 |
| [MET-13-026](clase-026.md) | Regresión múltiple y colinealidad | selección de predictores; factor de inflación de varianza; R cuadrado ajustado; gradiente de temperatura con altitud y latitud | intermedio | 90 |
| [MET-13-027](clase-027.md) | Ciclo estacional, anomalías y remoción de la estacionalidad | climatología diaria suavizada; armónicos de Fourier; anomalía estandarizada; descomposición STL | intermedio | 75 |
| [MET-13-028](clase-028.md) | Autocorrelación y memoria de las series | función de autocorrelación y parcial; ruido rojo AR1; tamaño muestral efectivo; persistencia de temperatura frente a lluvia | intermedio | 75 |
| [MET-13-029](clase-029.md) | Modelos ARIMA y estacionales para series climáticas | estacionariedad y diferenciación; identificación de órdenes; prueba de Ljung-Box; predicción con intervalos | avanzado | 120 |
| [MET-13-030](clase-030.md) | Detección y estimación de tendencias | pendiente de Theil-Sen; prueba de Mann-Kendall; corrección por autocorrelación; sensibilidad al año inicial y final | intermedio | 90 |
| [MET-13-031](clase-031.md) | Análisis espectral y periodicidades | periodograma y transformada de Fourier; espectro de ruido rojo; análisis por ondículas; señales de 2 a 7 años | avanzado | 90 |
| [MET-13-032](clase-032.md) | Tablas de contingencia y asociación entre categorías | prueba chi cuadrado; razón de probabilidades; terciles de lluvia según fase ENSO; muestras pequeñas | intermedio | 60 |
| [MET-13-033](clase-033.md) | Modelos lineales generalizados para lluvia y eventos | regresión logística de ocurrencia; regresión gamma de intensidad; funciones de enlace; interpretación de coeficientes | avanzado | 90 |
| [MET-13-034](clase-034.md) | Caso integrador: tendencia del caudal y la lluvia en una cuenca central | series de la DGA y DMC; regresión con anomalías; efecto de la megasequía en la pendiente; informe de supuestos | avanzado | 90 |

**Producto integrador del módulo:** Modelo de regresión y de serie temporal con diagnóstico de residuos y explicación de lo que no demuestra.

## Módulo 4 · Climatologías, cambios y homogeneidad

Antes de interpretar tendencias o extremos se construyen referencias climatológicas confiables y se depuran los cambios artificiales de la serie.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-13-035](clase-035.md) | Normales climatológicas según la OMM | período de referencia 1991-2020; normales estándar y móviles; exigencia de completitud; efecto del período elegido sobre las anomalías | intermedio | 75 |
| [MET-13-036](clase-036.md) | Índices climáticos de temperatura y precipitación | índices del equipo ETCCDI; noches cálidas y días consecutivos secos; índice estandarizado de precipitación y evapotranspiración; cálculo reproducible | intermedio | 75 |
| [MET-13-037](clase-037.md) | Detección de cambios estructurales y puntos de quiebre | prueba de Pettitt; SNHT de Alexandersson; suma acumulada CUSUM; múltiples rupturas con penalización | avanzado | 90 |
| [MET-13-038](clase-038.md) | Homogeneización de series climáticas | series de referencia vecinas; ajustes relativos y absolutos; herramientas RHtests y Climatol; conservación del dato original | avanzado | 120 |
| [MET-13-039](clase-039.md) | Relleno de datos faltantes y su incertidumbre | razón normal y regresión con vecinas; imputación múltiple; marcado de valores estimados; efecto sobre los extremos | intermedio | 75 |
| [MET-13-040](clase-040.md) | Anomalías espaciales y climatologías en malla | productos CR2MET; reanálisis ERA5 como referencia; interpolar anomalías en vez de valores; discrepancias en cordillera | intermedio | 90 |
| [MET-13-041](clase-041.md) | Incertidumbre estructural en una tendencia climática | elección de período y base de datos; distintos métodos de homogeneización; análisis de sensibilidad; presentar rangos en vez de un número | avanzado | 75 |
| [MET-13-042](clase-042.md) | Caso integrador: homogeneizar una serie con traslado de estación | serie sintética rotulada con salto conocido; detección y ajuste; contraste con los metadatos; cambio en la tendencia resultante | avanzado | 90 |

**Producto integrador del módulo:** Serie homogeneizada y sus normales e índices, con informe de rupturas detectadas y su justificación en metadatos.

## Módulo 5 · Valores extremos y períodos de retorno

Con la inferencia asentada, modela las colas de la distribución donde los datos escasean y las consecuencias pesan más.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-13-043](clase-043.md) | Análisis exploratorio de extremos | máximos anuales y excedencias; gráficos de vida media residual; declusterización de eventos; longitud de registro necesaria | intermedio | 75 |
| [MET-13-044](clase-044.md) | Teoría de valores extremos y distribución GEV | teorema de Fisher-Tippett-Gnedenko; parámetros de ubicación, escala y forma; colas Gumbel, Fréchet y Weibull; máxima verosimilitud y momentos L | avanzado | 90 |
| [MET-13-045](clase-045.md) | Excedencias sobre umbral y distribución de Pareto generalizada | selección del umbral; parámetro de forma; tasa de excedencia; comparación con máximos anuales | avanzado | 90 |
| [MET-13-046](clase-046.md) | Períodos de retorno y su comunicación responsable | probabilidad anual de excedencia; riesgo en la vida útil de una obra; error de lectura del evento centenario; intervalos de confianza amplios | avanzado | 75 |
| [MET-13-047](clase-047.md) | Curvas intensidad-duración-frecuencia: método estadístico | máximos por duración; coeficientes de duración; ajuste de Bernard y Sherman; Manual de Carreteras del MOP | avanzado | 120 |
| [MET-13-048](clase-048.md) | Extremos no estacionarios | parámetros con covariables temporales; ENSO como covariable; períodos de retorno cambiantes; parsimonia del modelo | avanzado | 90 |
| [MET-13-049](clase-049.md) | Bootstrap por bloques para series dependientes | bloques móviles y circulares; largo de bloque; remuestreo por años completos; intervalos de cuantiles extremos | avanzado | 90 |
| [MET-13-050](clase-050.md) | Análisis regional de frecuencia de extremos | regiones homogéneas; método del índice de avenida; momentos L regionales; transferencia a sitios sin registro | avanzado | 90 |
| [MET-13-051](clase-051.md) | Eventos compuestos y dependencia entre extremos | sequía con ola de calor; lluvia cálida sobre nieve; introducción a cópulas; probabilidad conjunta frente a producto | avanzado | 90 |
| [MET-13-052](clase-052.md) | Sensibilidad de los períodos de retorno al método elegido | estacionario frente a no estacionario; GEV frente a Gumbel; efecto de la longitud de registro; criterio de diseño prudente | avanzado | 75 |
| [MET-13-053](clase-053.md) | Caso integrador: lluvias extremas del sistema frontal de junio de 2023 | registros de 24 y 72 horas; retorno estimado con y sin el evento; incertidumbre de la cola; comunicado sin falsa precisión | avanzado | 120 |

**Producto integrador del módulo:** Curvas de retorno e intensidad-duración-frecuencia de una estación con intervalos y mensaje para no especialistas.

## Módulo 6 · Campos espaciales y validación

Extiende los métodos a redes y mallas, donde la dependencia espacial condiciona el muestreo, la interpolación y la validación.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-13-054](clase-054.md) | Autocorrelación espacial y variograma | índice de Moran; semivariograma empírico; meseta, rango y efecto pepita; anisotropía impuesta por los Andes | avanzado | 90 |
| [MET-13-055](clase-055.md) | Interpolación y kriging de variables meteorológicas | distancia inversa ponderada; kriging ordinario; kriging con deriva por altitud; varianza de estimación | avanzado | 120 |
| [MET-13-056](clase-056.md) | Componentes principales y funciones empíricas ortogonales | matriz de covarianza espacial; ponderación por coseno de la latitud; varianza explicada y regla de North; modos estadísticos frente a físicos | avanzado | 120 |
| [MET-13-057](clase-057.md) | Muestreo espacial estratificado y diseño de redes | estratos por zona climática y altitud; asignación proporcional y óptima; vacíos de cobertura; error de la media areal | avanzado | 75 |
| [MET-13-058](clase-058.md) | Validación cruzada temporal para datos dependientes | origen móvil; brecha entre entrenamiento y prueba; dejar un año fuera; optimismo de la partición aleatoria | avanzado | 75 |
| [MET-13-059](clase-059.md) | Validación cruzada espacial | dejar una estación fuera; bloques geográficos; zona de exclusión; generalización a lugares sin observación | avanzado | 75 |
| [MET-13-060](clase-060.md) | Agrupamiento de estaciones y regímenes climáticos | k-medias y agrupamiento jerárquico; número de grupos; estandarización previa; regiones de régimen pluviométrico | avanzado | 90 |
| [MET-13-061](clase-061.md) | Informe estadístico reproducible y revisión entre pares | registro de decisiones analíticas; lista de supuestos verificados; reejecución independiente; preregistro para evitar pesca de resultados | intermedio | 60 |
| [MET-13-062](clase-062.md) | Proyecto integrador: tablero reproducible del clima de una región chilena | datos versionados y licencias; anomalías, tendencias y extremos; mapa con incertidumbre; script que regenera todo desde cero | avanzado | 180 |

**Producto integrador del módulo:** Tablero reproducible con un campo interpolado, sus modos principales y una validación cruzada honesta.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

