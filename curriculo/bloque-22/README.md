# Bloque 22 · Hidrometeorología: crecidas, aluviones y remociones en masa

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 21](../bloque-21/README.md) · [Bloque 23 →](../bloque-23/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟡 Riesgo y protección | 6 | 67 | 92 | [07](../bloque-07/README.md), [13](../bloque-13/README.md), [21](../bloque-21/README.md) |

## 🎯 Resultado de aprendizaje

Relacionar precipitación, suelo y cuenca para entender crecidas, inundaciones, aluviones y deslizamientos.

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Cuenca, balance hídrico y terreno"]
    M2["2 · De la lluvia al hidrograma"]
    M3["3 · Medición, modelación y pronóstico"]
    M4["4 · Inundaciones, ciudad e infraestructura"]
    M5["5 · Aluviones, remociones en masa y sedimentos"]
    M6["6 · Mapas, incertidumbre, respuesta e historia"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Cuenca, balance hídrico y terreno

Presenta la cuenca como unidad de análisis y sus datos de terreno, sin los cuales no se puede modelar ninguna crecida.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-22-001](clase-001.md) | Ciclo hidrológico a escala de cuenca | Entradas y salidas de agua; Régimen nival, pluvial y mixto; Ríos cortos de fuerte pendiente; Tiempos de residencia | inicial | 60 |
| [MET-22-002](clase-002.md) | Balance hídrico y sus términos | Ecuación de continuidad; Cambio de almacenamiento; Coeficiente de escorrentía anual; Balance Hídrico Nacional de la DGA | inicial | 75 |
| [MET-22-003](clase-003.md) | Cuencas, subcuencas y quebradas | Divisoria de aguas; Cuencas exorreicas y endorreicas; Inventario de cuencas BNA; Quebradas secas activas | inicial | 60 |
| [MET-22-004](clase-004.md) | Parámetros morfométricos | Área y pendiente media; Curva hipsométrica; Densidad de drenaje; Tiempo de concentración de Kirpich y California | inicial | 75 |
| [MET-22-005](clase-005.md) | Modelos de elevación y sus errores | SRTM, ALOS y Copernicus; LiDAR y resolución; Sumideros y puentes falsos; Error vertical y datum | inicial | 90 |
| [MET-22-006](clase-006.md) | Delimitación automática de cuencas en SIG | Relleno de depresiones; Dirección de flujo D8; Acumulación y punto de salida; Herramientas de QGIS y GRASS | inicial | 90 |
| [MET-22-007](clase-007.md) | Red de drenaje y conectividad | Órdenes de Strahler; Confluencias y propagación; Desconexión por obras; Cauces intermitentes | inicial | 75 |
| [MET-22-008](clase-008.md) | Caso integrador: la cuenca del río Maipo en datos | Delimitación con modelo de elevación; Régimen de caudales; Zonas nivales y urbanas; Ficha morfométrica | inicial | 120 |

**Producto integrador del módulo:** Delimitación de una cuenca chilena con sus parámetros morfométricos y balance hídrico anual.

## Módulo 2 · De la lluvia al hidrograma

Explica cómo la lluvia se infiltra o escurre y cómo se calcula la respuesta de la cuenca, paso central de la hidrología.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-22-009](clase-009.md) | Lluvia media areal y hietograma | Polígonos de Thiessen; Isoyetas y gradiente altitudinal; Hietograma de diseño; Bloques alternos | intermedio | 75 |
| [MET-22-010](clase-010.md) | Curvas intensidad-duración-frecuencia para diseño hidrológico | Ajuste de Gumbel; Coeficientes de duración de Varas y Sánchez; Manual de Carreteras; No estacionariedad | intermedio | 90 |
| [MET-22-011](clase-011.md) | Infiltración y generación de escorrentía | Modelo de Horton; Modelo de Green-Ampt; Exceso de infiltración y de saturación; Impermeabilización urbana | intermedio | 90 |
| [MET-22-012](clase-012.md) | Humedad antecedente del suelo | Índice de precipitación antecedente; Condiciones AMC I a III; Primera lluvia frente a sucesivas; Humedad satelital SMAP | intermedio | 75 |
| [MET-22-013](clase-013.md) | Método del número de curva | Grupos hidrológicos de suelo; Retención potencial; Abstracción inicial; Sensibilidad al valor elegido | intermedio | 75 |
| [MET-22-014](clase-014.md) | Respuesta hidrológica de una cuenca | Tiempo al peak y retardo; Forma de la cuenca; Flujo superficial y subsuperficial; Cuencas rápidas y lentas | intermedio | 75 |
| [MET-22-015](clase-015.md) | Flujo base y escorrentía directa | Curva de recesión; Separación por línea recta; Filtro digital de Lyne-Hollick; Aporte subterráneo | intermedio | 75 |
| [MET-22-016](clase-016.md) | Hidrograma unitario | Principios de linealidad y superposición; Convolución discreta; Hidrograma sintético SCS; Fórmulas de Linsley para Chile | intermedio | 90 |
| [MET-22-017](clase-017.md) | Método racional y sus límites | Ecuación Q igual CIA; Intensidad al tiempo de concentración; Áreas máximas aceptables; Supuesto de lluvia uniforme | intermedio | 75 |
| [MET-22-018](clase-018.md) | Análisis de frecuencia de crecidas | Serie de máximos anuales; Log-Pearson III y Gumbel; Períodos de retorno de diseño; Riesgo en la vida útil | intermedio | 90 |
| [MET-22-019](clase-019.md) | Caso integrador: crecida de diseño para una quebrada sin aforo | Comparación de métodos; Sensibilidad a parámetros; Rango de caudales; Declaración de supuestos | intermedio | 120 |

**Producto integrador del módulo:** Cálculo de hietograma efectivo e hidrograma de diseño para una cuenca pequeña.

## Módulo 3 · Medición, modelación y pronóstico

Con la teoría establecida, introduce aforos, modelos de simulación, tránsito de crecidas y pronóstico con incertidumbre.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-22-020](clase-020.md) | Aforos y medición de caudales | Molinete hidrométrico; Perfilador acústico ADCP; Aforo químico por dilución; Riesgos al medir en crecida | intermedio | 75 |
| [MET-22-021](clase-021.md) | Curvas de descarga y cambios de sección | Relación altura-caudal; Extrapolación en crecidas; Lechos móviles; Histéresis de la curva | intermedio | 75 |
| [MET-22-022](clase-022.md) | Red hidrométrica de la DGA | Estaciones fluviométricas y meteorológicas; Banco Nacional de Aguas; Transmisión satelital; Umbrales de estación | intermedio | 60 |
| [MET-22-023](clase-023.md) | Sensores de nivel y sus sesgos | Radar, ultrasonido y presión; Sedimentación del sensor; Deriva y datos congelados; Control de calidad | intermedio | 60 |
| [MET-22-024](clase-024.md) | Estructura y calibración de modelos hidrológicos | Modelos agregados y distribuidos; Eficiencia de Nash-Sutcliffe; Índice KGE; Problema de equifinalidad | intermedio | 90 |
| [MET-22-025](clase-025.md) | Simulación lluvia-escorrentía con HEC-HMS | Componentes de cuenca; Métodos de pérdida y transformación; Calibración de un evento; Lectura de resultados | intermedio | 120 |
| [MET-22-026](clase-026.md) | Forzantes meteorológicas para modelos hidrológicos | Precipitación de modelos numéricos; Temperatura y cota de nieve; Productos CR2MET; Propagación del error de lluvia | intermedio | 90 |
| [MET-22-027](clase-027.md) | Del caudal al impacto | Modelos encadenados amenaza-daño; Curvas profundidad-daño; Exposición de edificaciones; Salidas útiles para decidir | intermedio | 75 |
| [MET-22-028](clase-028.md) | Tránsito de crecidas por Muskingum | Almacenamiento en cuña y prisma; Parámetros K y X; Estabilidad numérica; Atenuación y retardo | intermedio | 90 |
| [MET-22-029](clase-029.md) | Hidráulica de cauces abiertos | Ecuación de Manning; Número de Froude; Ecuaciones de Saint-Venant; Curva de remanso | intermedio | 90 |
| [MET-22-030](clase-030.md) | Modelación hidráulica con HEC-RAS a nivel conceptual | Secciones transversales; Régimen permanente y no permanente; Modelos bidimensionales; Condiciones de borde | intermedio | 90 |
| [MET-22-031](clase-031.md) | Pronóstico de crecidas por conjuntos | Ensambles meteorológicos; Probabilidad de superar umbral; Sistema GloFAS; Actualización con observaciones | intermedio | 90 |
| [MET-22-032](clase-032.md) | Caso integrador: modelar una crecida en una cuenca de Chile central | Calibración con un evento; Validación independiente; Forzantes por conjuntos; Incertidumbre del caudal máximo | intermedio | 150 |

**Producto integrador del módulo:** Modelo lluvia-escorrentía calibrado y validado con datos sintéticos rotulados.

## Módulo 4 · Inundaciones, ciudad e infraestructura

Clasifica las inundaciones y analiza cómo obras, drenaje y embalses modifican el riesgo, incluidas sus fallas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-22-033](clase-033.md) | Crecidas repentinas | Tiempos de respuesta de horas; Lluvia intensa en cuencas áridas; Guía de crecidas repentinas FFGS; Ventana de anticipación | avanzado | 75 |
| [MET-22-034](clase-034.md) | Quebradas que se activan de golpe | Cauces secos urbanizados; Señales de agua turbia y ruido; Ocupación del lecho; Quebradas de Taltal y Chañaral | avanzado | 60 |
| [MET-22-035](clase-035.md) | Inundación pluvial | Lluvia superior al drenaje; Depresiones topográficas; Anegamiento sin río; Mapas de acumulación | avanzado | 60 |
| [MET-22-036](clase-036.md) | Inundación fluvial | Llanura de inundación; Desborde y ruptura; Avulsión del río Mataquito; Temporales de 2023 en el Maule | avanzado | 75 |
| [MET-22-037](clase-037.md) | Desbordes urbanos | Canales y acequias; Zanjón de la Aguada; Río Mapocho en abril 2016; Escorrentía en calles | avanzado | 60 |
| [MET-22-038](clase-038.md) | Fallas del drenaje de aguas lluvias | Planes maestros de aguas lluvias; Sumideros obstruidos; Capacidad superada; Ley 19.525 | avanzado | 75 |
| [MET-22-039](clase-039.md) | Drenaje urbano sostenible | Zanjas de infiltración; Pavimentos permeables; Guía técnica del MINVU; Retención en origen | avanzado | 75 |
| [MET-22-040](clase-040.md) | Soluciones basadas en la naturaleza para crecidas | Parques inundables; Parque La Aguada; Restauración de riberas y humedales; Límites ante eventos extremos | avanzado | 60 |
| [MET-22-041](clase-041.md) | Embalses y vertederos | Volumen de control de crecidas; Curvas de operación; Laminación del peak; Coordinación de descargas | avanzado | 90 |
| [MET-22-042](clase-042.md) | Diques y defensas fluviales | Sobrepaso y erosión interna; Socavación del pie; Mantención de enrocados; Falsa sensación de seguridad | avanzado | 75 |
| [MET-22-043](clase-043.md) | Fallas hidráulicas y efectos aguas abajo | Rotura de presa; Onda de crecida súbita; Mapas de afectación; Vaciamiento de lagos glaciares | avanzado | 75 |
| [MET-22-044](clase-044.md) | Puentes, alcantarillas y su vulnerabilidad | Socavación de pilas; Capacidad hidráulica insuficiente; Colapso de terraplenes; Puentes dañados en 2023 | avanzado | 75 |
| [MET-22-045](clase-045.md) | Obstrucción de cauces por material flotante | Madera y residuos; Remanso repentino; Efecto presa y rotura; Gestión preventiva | avanzado | 60 |
| [MET-22-046](clase-046.md) | Contaminación del agua en inundaciones | Aguas servidas rebalsadas; Turbiedad y cortes de agua potable; Relaves y químicos; Enfermedades de transmisión hídrica | avanzado | 60 |
| [MET-22-047](clase-047.md) | Caso integrador: inundación urbana de una ciudad chilena | Santiago en abril de 2016; Cadena lluvia, cauce y corte de agua; Puntos críticos; Medidas estructurales y no estructurales | avanzado | 120 |

**Producto integrador del módulo:** Diagnóstico de inundabilidad de un barrio con puntos críticos y propuesta de drenaje sostenible.

## Módulo 5 · Aluviones, remociones en masa y sedimentos

Trata los flujos con sólidos y las laderas, donde la lluvia se combina con geología, sedimento y altura de la isoterma cero.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-22-048](clase-048.md) | Isoterma cero y área aportante | Cota de nieve y fracción líquida; Curva hipsométrica; Isoterma cero alta en tormentas cálidas; Aumento del área que escurre | avanzado | 90 |
| [MET-22-049](clase-049.md) | Lluvia sobre nieve y crecidas | Deshielo por calor latente; Método grado-día; Régimen mixto andino; Error al pronosticar el caudal | avanzado | 75 |
| [MET-22-050](clase-050.md) | Aluviones y flujos de detritos | Mecanismos de inicio; Frente de bloques; Velocidad e impacto; Quebrada de Macul 1993 | avanzado | 90 |
| [MET-22-051](clase-051.md) | Flujos hiperconcentrados | Concentración volumétrica de sedimentos; Reología no newtoniana; Diferencias con crecida de agua; Huellas en depósitos | avanzado | 75 |
| [MET-22-052](clase-052.md) | Sedimentos y granulometría | Curva granulométrica; Transporte de fondo y suspensión; Diagrama de Hjulström; Aporte de laderas quemadas | avanzado | 75 |
| [MET-22-053](clase-053.md) | Abanicos aluviales | Ápice y canales distributarios; Avulsión de canales; Depósitos antiguos como evidencia; Ciudades sobre abanicos | avanzado | 75 |
| [MET-22-054](clase-054.md) | Remociones en masa y pendientes | Clasificación de Varnes; Factor de seguridad de la ladera; Presión de poros; Rol del SERNAGEOMIN | avanzado | 75 |
| [MET-22-055](clase-055.md) | Deslizamientos gatillados por lluvia | Intensidad y duración críticas; Saturación progresiva; Suelos volcánicos del sur; Villa Santa Lucía 2017 | avanzado | 75 |
| [MET-22-056](clase-056.md) | Caída de rocas después de lluvias | Meteorización y fracturas; Ciclos de hielo y deshielo; Cajón del Maipo y rutas costeras; Mallas y barreras | avanzado | 60 |
| [MET-22-057](clase-057.md) | Umbrales de lluvia y sus límites | Curvas de Caine; Calibración con inventarios; Aciertos y falsas alarmas; Variabilidad entre norte y centro | avanzado | 75 |
| [MET-22-058](clase-058.md) | Umbrales académicos frente a criterios oficiales | Estudio publicado y protocolo; Minutas técnicas del SERNAGEOMIN; Riesgo de difundir umbrales propios; Cita responsable | avanzado | 60 |
| [MET-22-059](clase-059.md) | Caso integrador: susceptibilidad de una quebrada cordillerana | Área aportante según isoterma; Depósitos de eventos previos; Exposición aguas abajo; Informe con fuentes oficiales | avanzado | 120 |

**Producto integrador del módulo:** Análisis de susceptibilidad de una quebrada con área aportante, depósitos y umbrales citados.

## Módulo 6 · Mapas, incertidumbre, respuesta e historia

Reúne todo en mapas, conductas seguras, revisión de desastres pasados y ejercicios integradores de cuenca.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-22-060](clase-060.md) | Mapas de inundabilidad | Profundidad, velocidad y período de retorno; Zonas de riesgo en planes reguladores; Visor de SENAPRED; Lectura de límites | avanzado | 90 |
| [MET-22-061](clase-061.md) | Modelación de inundación con incertidumbre | Rugosidad y topografía; Método GLUE; Mapas probabilísticos; Validación con huellas de crecida | avanzado | 90 |
| [MET-22-062](clase-062.md) | Evacuación según la autoridad | Orden de SENAPRED; Vías y zonas seguras hacia altura; No cruzar agua en movimiento; Autoevacuación ante señales | avanzado | 60 |
| [MET-22-063](clase-063.md) | Retorno seguro tras una inundación | Electricidad y gas; Agua y alimentos contaminados; Estabilidad de la vivienda; Autorización de regreso | avanzado | 60 |
| [MET-22-064](clase-064.md) | Desastres hidrometeorológicos del norte de Chile | Aluviones de Antofagasta 1991; Atacama marzo de 2015; Río Copiapó y Chañaral; Factores comunes | avanzado | 90 |
| [MET-22-065](clase-065.md) | Desastres hidrometeorológicos de Chile central | Temporales de 1982 y 1986; Crecidas de 2006; Junio y agosto de 2023; Cambios en exposición | avanzado | 90 |
| [MET-22-066](clase-066.md) | Cuenca sintética de principio a fin | Lluvia y pérdidas simuladas; Hidrograma y tránsito; Análisis de sensibilidad; Rótulo de datos sintéticos | avanzado | 150 |
| [MET-22-067](clase-067.md) | Caso integrador: simulacro de inundación y aluvión | Guion con inyecciones de información; Roles institucionales; Decisiones con datos incompletos; Evaluación del ejercicio | avanzado | 150 |

**Producto integrador del módulo:** Simulación de cuenca sintética con mapa de inundación, incertidumbre y ejercicio de evacuación.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

