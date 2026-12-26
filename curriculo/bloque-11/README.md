# Bloque 11 · Instrumentos y redes de observación

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 10](../bloque-10/README.md) · [Bloque 12 →](../bloque-12/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟣 Observar y analizar | 6 | 63 | 84 | [03](../bloque-03/README.md), [05](../bloque-05/README.md) |

## 🎯 Resultado de aprendizaje

Diseñar, operar y auditar observaciones de superficie y altura con trazabilidad metrológica y metadatos.

**Fuera de alcance aquí:** teledetección (bloque 12).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Metrología y emplazamiento de estaciones"]
    M2["2 · Sensores de superficie: aire, viento y precipitación"]
    M3["3 · Radiación, suelo, nieve y errores instrumentales"]
    M4["4 · Observación en altura y marina"]
    M5["5 · Automatización, adquisición y telemetría"]
    M6["6 · Calidad, códigos, metadatos y redes"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Metrología y emplazamiento de estaciones

Antes de tocar un sensor se define qué se quiere medir, con qué incertidumbre aceptable y en qué lugar la medición representa algo.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-11-001](clase-001.md) | Observar la atmósfera: variables, escalas y usos del dato | variables de superficie y altura; observación in situ frente a remota; usuarios aeronáuticos, agrícolas e hidrológicos; requisitos de la base OSCAR de la OMM | inicial | 60 |
| [MET-11-002](clase-002.md) | Vocabulario metrológico: exactitud, precisión y resolución | Vocabulario Internacional de Metrología; error sistemático y aleatorio; repetibilidad y reproducibilidad; rango de medición y sensibilidad | inicial | 60 |
| [MET-11-003](clase-003.md) | Diseño de una estación meteorológica según su propósito | matriz de requisitos y variables; selección de sensores; disposición del recinto y del mástil; presupuesto y plan de operación | inicial | 75 |
| [MET-11-004](clase-004.md) | Exposición adecuada de instrumentos en terreno | alturas normalizadas de 2 y 10 metros; distancia a obstáculos; superficie de césped o suelo natural; orientación respecto del sol en el hemisferio sur | inicial | 75 |
| [MET-11-005](clase-005.md) | Guía OMM-N° 8, clases de emplazamiento y representatividad | clasificación de sitios de clase 1 a 5; representatividad horizontal; estaciones urbanas y de montaña; documentación de desviaciones a la norma | intermedio | 75 |
| [MET-11-006](clase-006.md) | Trazabilidad metrológica y cadena de calibración | patrón nacional y patrón de trabajo; laboratorios acreditados por el INN; certificado de calibración; instrumento viajero de comparación | intermedio | 75 |
| [MET-11-007](clase-007.md) | Incertidumbre de medición y presupuesto de componentes | evaluación tipo A y tipo B según GUM; incertidumbre combinada y expandida; factor de cobertura; ejemplo con un sensor de temperatura | intermedio | 90 |
| [MET-11-008](clase-008.md) | Muestreo, promedios y resolución temporal | constante de tiempo del sensor; frecuencia de Nyquist y aliasing; promedios de 1 y 10 minutos; registro de máximos y mínimos | intermedio | 75 |
| [MET-11-009](clase-009.md) | Especificaciones técnicas y ensayo de aceptación de un sensor | lectura de hoja de datos; condiciones de operación declaradas; prueba de recepción contra patrón; criterio de aceptación o rechazo | intermedio | 60 |
| [MET-11-010](clase-010.md) | Caso integrador: emplazar una estación en un valle del Maule | sitio agrícola con riego y relieve; evaluación de tres ubicaciones candidatas; clase de sitio resultante; justificación del compromiso elegido | intermedio | 90 |

**Producto integrador del módulo:** Ficha de diseño de una estación con propósito, croquis de emplazamiento, clasificación del sitio y presupuesto de incertidumbre.

## Módulo 2 · Sensores de superficie: aire, viento y precipitación

Recorre instrumento por instrumento el principio físico, sus sesgos y su verificación, comenzando por las variables más usadas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-11-011](clase-011.md) | Termómetros, termistores y abrigos meteorológicos | termómetros de resistencia Pt100; termistores NTC; caseta Stevenson y abrigos multiplato; ventilación natural y forzada | inicial | 75 |
| [MET-11-012](clase-012.md) | Sesgo por radiación y respuesta térmica del sensor | calentamiento de la carcasa; balance de calor del elemento sensible; comparación aspirado frente a no aspirado; condiciones de viento débil en el desierto | intermedio | 75 |
| [MET-11-013](clase-013.md) | Calibración multipunto de termómetros en baño térmico | puntos de calibración y punto de hielo; ajuste polinomial y residuos; ecuación de Steinhart-Hart; certificado interno con incertidumbre | avanzado | 90 |
| [MET-11-014](clase-014.md) | Barómetros y correcciones de la medición de presión | barómetro de mercurio y su retiro por Minamata; sensores capacitivos y piezorresistivos; corrección por temperatura y altura; efecto dinámico del viento | inicial | 75 |
| [MET-11-015](clase-015.md) | Higrómetros y psicrometría de campo | sensores capacitivos de humedad; psicrómetro y ecuación psicrométrica; espejo de punto de rocío; contaminación salina y saturación | intermedio | 75 |
| [MET-11-016](clase-016.md) | Anemómetros de copas, hélice y ultrasónicos con veletas | umbral de arranque y constante de distancia; anemometría sónica; alineación de la veleta al norte verdadero; cálculo de ráfagas y media vectorial | intermedio | 75 |
| [MET-11-017](clase-017.md) | Calibración de anemómetros en túnel de viento | tubo de Pitot como referencia; recta de calibración; normas de ensayo anemométrico; verificación de rodamientos en terreno | avanzado | 75 |
| [MET-11-018](clase-018.md) | Pluviómetros: tipos, captación y pérdidas por viento | pluviómetro manual de la DMC; boca y altura de instalación; déficit de captura por viento; mojado y evaporación | inicial | 75 |
| [MET-11-019](clase-019.md) | Pluviómetros de balancín y de pesada | volumen de la cubeta y pérdidas en lluvia intensa; corrección dinámica; celda de carga y filtrado de vibración; prueba de campo con volumen conocido | intermedio | 90 |
| [MET-11-020](clase-020.md) | Medición de precipitación sólida y nieve | cortavientos Alter y DFIR; funciones de transferencia de SPICE; pluviómetros calefaccionados; almohadas de nieve de la DGA en los Andes | avanzado | 75 |
| [MET-11-021](clase-021.md) | Verificación en terreno con instrumentos patrón portátiles | comparación simultánea en el sitio; estabilización antes de leer; planilla de diferencias y tolerancias; decisión de ajuste o reemplazo | intermedio | 90 |
| [MET-11-022](clase-022.md) | Caso integrador: comparar dos estaciones cercanas que discrepan | series sintéticas rotuladas de temperatura y lluvia; hipótesis de exposición y sensor; pruebas en terreno para discriminarlas; informe de hallazgos | intermedio | 90 |

**Producto integrador del módulo:** Protocolo de verificación en terreno de temperatura, presión, humedad, viento y lluvia con sus tolerancias.

## Módulo 3 · Radiación, suelo, nieve y errores instrumentales

Completa el instrumental de superficie con los balances de energía y agua y sistematiza cómo fallan los sensores con el tiempo.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-11-023](clase-023.md) | Radiómetros: piranómetros, pirheliómetros y radiación neta | termopila y sensor de silicio; clases de la norma ISO 9060; limpieza y nivelación; radiación solar extrema en Atacama | intermedio | 75 |
| [MET-11-024](clase-024.md) | Sensores de suelo: temperatura, humedad y flujo de calor | profundidades normalizadas; sondas TDR y capacitivas; calibración gravimétrica; placas de flujo de calor | intermedio | 75 |
| [MET-11-025](clase-025.md) | Sensores de altura de nieve y equivalente en agua | sensor ultrasónico y láser; equivalente en agua de nieve; sensores de radiación gamma pasiva; rutas nivométricas de la DGA | intermedio | 60 |
| [MET-11-026](clase-026.md) | Errores y sesgos instrumentales: diagnóstico sistemático | sesgo aditivo y multiplicativo; histéresis y no linealidad; fallas de cableado y alimentación; firmas típicas en la serie | intermedio | 75 |
| [MET-11-027](clase-027.md) | Auditoría de deriva instrumental | comparación con patrón móvil; series de diferencias entre estaciones vecinas; criterio de tolerancia y recalibración; registro del cambio sin borrar el dato original | avanzado | 90 |
| [MET-11-028](clase-028.md) | Cambios de sensor y de sitio: observaciones paralelas | período de traslape; rupturas en la serie climática; transición de lectura manual a automática; insumo para homogeneización estadística | avanzado | 60 |
| [MET-11-029](clase-029.md) | Visibilidad, tiempo presente y sensores de fenómenos | visibilímetro de dispersión frontal; disdrómetro óptico; códigos de tiempo presente; visibilidad en aeródromos con niebla | intermedio | 60 |
| [MET-11-030](clase-030.md) | Caso integrador: auditoría de una serie de radiación del norte | datos sintéticos rotulados con suciedad acumulada; envolvente de cielo despejado; detección de la deriva; informe de correcciones | avanzado | 90 |

**Producto integrador del módulo:** Auditoría de una serie instrumental con diagnóstico de sesgos, deriva y correcciones propuestas y justificadas.

## Módulo 4 · Observación en altura y marina

Sube desde la superficie con globos y perfiladores activos, y se extiende al océano donde las observaciones escasean.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-11-031](clase-031.md) | Radiosondas y radiosondeo operativo | globo, sonda y receptor; cálculo de viento por GNSS; horarios 00 y 12 UTC; estaciones de Antofagasta, Santo Domingo y Punta Arenas | intermedio | 90 |
| [MET-11-032](clase-032.md) | Lidar de aerosoles y nubes | ecuación del lidar; retrodispersión y extinción; despolarización para polvo y ceniza; redes de monitoreo regional | avanzado | 75 |
| [MET-11-033](clase-033.md) | Ceilómetros y altura de la base de nube | pulso láser y tiempo de vuelo; detección de capas múltiples; uso aeronáutico; altura de la capa de mezcla | intermedio | 60 |
| [MET-11-034](clase-034.md) | Perfiladores de viento | retrodispersión por turbulencia Bragg; haces inclinados y consenso temporal; sodar y RASS; alcance vertical según frecuencia | avanzado | 75 |
| [MET-11-035](clase-035.md) | Radares de viento en altura y lidar Doppler | bandas VHF y UHF; lidar Doppler de viento; parques eólicos y aeródromos; comparación con radiosondeo | avanzado | 75 |
| [MET-11-036](clase-036.md) | GNSS terrestre y vapor de agua precipitable | retardo troposférico cenital; separación hidrostática y húmeda; temperatura media ponderada; estaciones del Centro Sismológico Nacional | avanzado | 75 |
| [MET-11-037](clase-037.md) | Boyas oceanográficas y observación marina | boyas fondeadas y derivadoras; flotadores Argo; mareógrafos del SHOA; reportes de barcos voluntarios | intermedio | 75 |
| [MET-11-038](clase-038.md) | Procesamiento de un radiosondeo y sus errores | niveles significativos y mandatorios; error de radiación diurna; deriva horizontal del globo; archivo de la Universidad de Wyoming | intermedio | 90 |
| [MET-11-039](clase-039.md) | Observación desde aeronaves y otras plataformas móviles | reportes AMDAR; drones meteorológicos y normativa DGAC; sondeos en quebradas y valles; sensores en vehículos | avanzado | 60 |
| [MET-11-040](clase-040.md) | Caso integrador: perfilar la vaguada costera con varios instrumentos | inversión térmica en el litoral central; radiosonda de Santo Domingo; ceilómetro y GNSS como apoyo; coherencia entre fuentes | avanzado | 90 |

**Producto integrador del módulo:** Comparación documentada de un perfil vertical obtenido por radiosonda y por sistemas remotos de superficie.

## Módulo 5 · Automatización, adquisición y telemetría

Con los sensores entendidos, los integra en un sistema electrónico que registra, transmite y se alimenta de forma autónoma y protegida.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-11-041](clase-041.md) | Estaciones meteorológicas automáticas y su datalogger | arquitectura sensor, registrador y enlace; señales analógicas, pulsos y SDI-12; hora UTC sincronizada; red automática de la DMC | inicial | 75 |
| [MET-11-042](clase-042.md) | Microcontroladores para adquisición de datos | conversión analógica-digital y resolución; interrupciones para contar pulsos; bus I2C y RS-485; registro local ante pérdida de enlace | intermedio | 120 |
| [MET-11-043](clase-043.md) | Alimentación solar y arquitectura energética de una estación | balance diario de consumo y generación; baterías y autonomía en invierno austral; controlador de carga; modos de bajo consumo | intermedio | 90 |
| [MET-11-044](clase-044.md) | Telemetría de estaciones y presupuesto de enlace | radio, celular y satélite; disponibilidad en cordillera; costo por volumen de datos; presupuesto de potencia | intermedio | 75 |
| [MET-11-045](clase-045.md) | Comunicación LoRaWAN de sensores | factor de dispersión y alcance; banda de frecuencias autorizada por SUBTEL; clases de dispositivo; pasarela y servidor de red | intermedio | 90 |
| [MET-11-046](clase-046.md) | Protocolos MQTT de telemetría | publicación y suscripción; tópicos y calidad de servicio; autenticación y cifrado TLS; mensajes JSON con marca de tiempo | intermedio | 90 |
| [MET-11-047](clase-047.md) | Protección contra sobretensiones y descargas | puesta a tierra y equipotencialidad; descargadores de gas y varistores; apantallado de cables; normas eléctricas de la SEC | intermedio | 75 |
| [MET-11-048](clase-048.md) | Redundancia y tolerancia a fallos | sensores duplicados y votación; almacenamiento y envío diferido; puntos únicos de falla; disponibilidad medida de la red | avanzado | 75 |
| [MET-11-049](clase-049.md) | Programar la adquisición: firmware robusto de una estación | ciclo de muestreo y agregación; temporizador de vigilancia; reloj de tiempo real y deriva; actualización remota segura | avanzado | 120 |
| [MET-11-050](clase-050.md) | Ciberseguridad e integridad del flujo de datos | credenciales y certificados por nodo; firma o suma de verificación; actualización de equipos expuestos; registro de accesos | avanzado | 60 |
| [MET-11-051](clase-051.md) | Caso integrador: despliegue instrumentado seguro en quebrada andina | análisis de riesgo para el personal; montaje de mástil y anclajes; pruebas previas en banco; plan de retiro y contingencia | avanzado | 120 |

**Producto integrador del módulo:** Prototipo documentado de nodo de adquisición con esquema eléctrico, presupuesto energético y mensajes publicados.

## Módulo 6 · Calidad, códigos, metadatos y redes

Convierte las mediciones en datos confiables e intercambiables y sostiene la red en el tiempo mediante mantenimiento y gobernanza.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-11-052](clase-052.md) | Control de calidad automático de observaciones | pruebas de rango y de salto; persistencia anómala; consistencia interna y espacial; banderas sin eliminar el dato crudo | intermedio | 90 |
| [MET-11-053](clase-053.md) | Claves aeronáuticas y sinópticas SYNOP y METAR | grupos de una clave SYNOP FM-12; METAR y SPECI; lectura de viento, visibilidad y nubes; reportes de aeródromos chilenos | inicial | 75 |
| [MET-11-054](clase-054.md) | Decodificación de SYNOP con código abierto y formato BUFR | analizador en Python; tablas BUFR y ecCodes; migración de claves alfanuméricas; pruebas con mensajes malformados | avanzado | 90 |
| [MET-11-055](clase-055.md) | Metadatos de estación y su historial | coordenadas, altitud y datum; bitácora de cambios de instrumentos; fotografías de horizonte; responsable y horario de observación | intermedio | 60 |
| [MET-11-056](clase-056.md) | Identificadores de estación en WIGOS | estructura del identificador WSI; registro en OSCAR Surface; relación con el antiguo número OMM; política unificada de datos de la OMM | intermedio | 60 |
| [MET-11-057](clase-057.md) | Metadatos observacionales y trazabilidad del dato | estándar WMDS; linaje desde el dato crudo al publicado; versiones y correcciones; licencia de uso | avanzado | 75 |
| [MET-11-058](clase-058.md) | Mantenimiento correctivo y continuidad de series | inspección, limpieza y repuestos; orden de trabajo; relleno de vacíos claramente marcado; priorización ante fallas | intermedio | 75 |
| [MET-11-059](clase-059.md) | Programa anual de mantenimiento preventivo | calendario según estación del año; frecuencia de calibración por sensor; inventario crítico; indicadores de disponibilidad | intermedio | 75 |
| [MET-11-060](clase-060.md) | Redes chilenas de observación y ciencia ciudadana | red de la DMC y red hidrometeorológica de la DGA; Agromet del INIA; CEAZA y Explorador Climático del CR2; redes ciudadanas y control de su calidad | intermedio | 75 |
| [MET-11-061](clase-061.md) | Base de datos de series temporales y API de observaciones | esquema de almacenamiento con unidades; separación entre crudo y corregido; consulta por estación y período; estándar de difusión WIS 2.0 | avanzado | 90 |
| [MET-11-062](clase-062.md) | Gestión de inventario, costos y sostenibilidad de una red | costo de ciclo de vida; acuerdos con propietarios del sitio; reemplazo por obsolescencia; causas frecuentes de abandono de estaciones | intermedio | 60 |
| [MET-11-063](clase-063.md) | Proyecto integrador: red de sensores didáctica de una comuna | objetivo y diseño de tres nodos; flujo de datos con control de calidad; metadatos y privacidad de anfitriones; informe de operación de prueba | avanzado | 180 |

**Producto integrador del módulo:** Proyecto de red didáctica con control de calidad, metadatos WIGOS, plan anual de mantenimiento y publicación abierta.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

