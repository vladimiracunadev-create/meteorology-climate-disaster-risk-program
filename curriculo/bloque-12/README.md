# Bloque 12 · Teledetección: satélites y radar

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 11](../bloque-11/README.md) · [Bloque 13 →](../bloque-13/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟣 Observar y analizar | 6 | 62 | 82 | [04](../bloque-04/README.md), [07](../bloque-07/README.md), [11](../bloque-11/README.md) |

## 🎯 Resultado de aprendizaje

Interpretar críticamente imágenes satelitales y radar sin confundir una imagen con una alerta validada.

**Fuera de alcance aquí:** asimilación de datos (bloque 16).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Plataformas satelitales y física de la señal"]
    M2["2 · Lectura de canales e imágenes"]
    M3["3 · Productos satelitales derivados"]
    M4["4 · Radar meteorológico: principios y señal"]
    M5["5 · Polarización dual y control de calidad del radar"]
    M6["6 · Integración multisensor y nowcasting"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Plataformas satelitales y física de la señal

Explica desde dónde y cómo mide un satélite, requisito para interpretar cualquier canal sin confundir radiancia con fenómeno.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-12-001](clase-001.md) | Teledetección activa y pasiva del sistema atmosférico | medición de radiancia frente a eco emitido; ventanas y bandas de absorción; cadena desde sensor hasta producto; diferencia entre imagen, estimación y alerta | inicial | 60 |
| [MET-12-002](clase-002.md) | Órbitas geoestacionarias y disco completo | altitud de 35 786 kilómetros; barrido de disco completo; ventaja temporal y distorsión en latitudes altas; posición a 75° oeste | inicial | 60 |
| [MET-12-003](clase-003.md) | Órbitas polares y heliosincrónicas | altitud baja y franja de barrido; hora local de paso; constelaciones JPSS, MetOp y Sentinel; cobertura de Magallanes y Antártica | inicial | 60 |
| [MET-12-004](clase-004.md) | Geometría del barrido y del ángulo de observación | píxel en nadir y en el borde; ángulo cenital satelital; oscurecimiento hacia el limbo; reproyección a mapas | intermedio | 75 |
| [MET-12-005](clase-005.md) | Cuatro resoluciones de un sensor satelital | resolución espacial y temporal; resolución espectral; resolución radiométrica en bits; compromisos de diseño | inicial | 75 |
| [MET-12-006](clase-006.md) | Funciones de respuesta espectral de los sensores | ancho y forma de banda; funciones de ponderación vertical; comparación entre satélites; efecto en productos derivados | avanzado | 60 |
| [MET-12-007](clase-007.md) | Calibración radiométrica y georreferenciación de imágenes | cuentas a radiancia física; cuerpo negro y disco solar de referencia; navegación y corregistro; sistema GSICS | avanzado | 90 |
| [MET-12-008](clase-008.md) | Satélites GOES-16, GOES-19 y la cobertura GOES-East | sensor ABI de 16 canales; reemplazo de GOES-16 por GOES-19 como GOES-East; sectores y cadencias; descarga desde repositorios abiertos de NOAA | inicial | 75 |
| [MET-12-009](clase-009.md) | Acceso y lectura de archivos satelitales en formato NetCDF | estructura de archivos ABI L1b y L2; descarga por hora y canal; conversión con factores de escala; recorte de Chile con xarray y cartopy | intermedio | 90 |
| [MET-12-010](clase-010.md) | Caso integrador: elegir la plataforma para una pregunta sobre Chile | incendio, nevada y ceniza como escenarios; resolución requerida; latencia tolerable; matriz de selección justificada | intermedio | 90 |

**Producto integrador del módulo:** Ficha técnica comparada de tres sensores que cubren Chile, con sus resoluciones, latencias y usos apropiados.

## Módulo 2 · Lectura de canales e imágenes

Enseña a interpretar visible, infrarrojo, vapor de agua y composiciones RGB antes de aceptar productos automáticos derivados.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-12-011](clase-011.md) | Canal visible: reflectancia y textura de las nubes | albedo de nubes, nieve y salares; ángulo solar y sombras; reflejo especular del océano; corrección de Rayleigh | inicial | 75 |
| [MET-12-012](clase-012.md) | Infrarrojo térmico y topes de nubes | ventana de 10,3 micrómetros; paletas de realce; nubes altas frente a bajas; limitación nocturna con estratos | inicial | 75 |
| [MET-12-013](clase-013.md) | Temperatura de brillo y emisividad de superficies | función de Planck invertida; emisividad de nubes delgadas y suelos áridos; diferencia de canales; cálculo de altura de tope con un sondeo | intermedio | 90 |
| [MET-12-014](clase-014.md) | Canales de vapor de agua en la tropósfera media y alta | bandas de 6,2 a 7,3 micrómetros; oscurecimiento como subsidencia; intrusiones secas; bajas segregadas frente a Chile | inicial | 75 |
| [MET-12-015](clase-015.md) | Clasificación visual de nubosidad desde el espacio | estratocúmulos del Pacífico suroriental; cirros y yunques; nubes orográficas andinas; distinción entre nieve y nube | inicial | 75 |
| [MET-12-016](clase-016.md) | Composición RGB de masas de aire | receta de canales de vapor y ozono; aire polar y subtropical; anomalías de vorticidad potencial; interpretación de colores | intermedio | 75 |
| [MET-12-017](clase-017.md) | Composiciones RGB de ceniza, polvo y niebla | diferencias de 8,4, 10,3 y 12,3 micrómetros; cenizas volcánicas y aviso VAAC Buenos Aires; polvo en el desierto; niebla nocturna y estratos costeros | intermedio | 75 |
| [MET-12-018](clase-018.md) | Animaciones y diagnóstico multitemporal de imágenes | desarrollo y disipación de sistemas; tasa de enfriamiento de topes; bucles de 10 minutos; errores por huecos temporales | intermedio | 75 |
| [MET-12-019](clase-019.md) | Paralaje en nubes elevadas y sobre la cordillera | desplazamiento aparente según altura; corrección geométrica; colocalización con rayos y radar; error sobre comunas andinas | avanzado | 60 |
| [MET-12-020](clase-020.md) | Combinación de canales y diseño de realces propios | recetas RGB de la OMM y CIRA; corrección gamma; paletas accesibles para daltonismo; sesgos visuales de una mala paleta | intermedio | 90 |
| [MET-12-021](clase-021.md) | Caso integrador: lectura de una baja segregada sobre el norte de Chile | aluvión de Atacama de marzo de 2015; secuencia de infrarrojo y vapor de agua; máscara de afirmaciones observadas e inferidas; límites para estimar lluvia | intermedio | 90 |

**Producto integrador del módulo:** Análisis anotado de una secuencia de imágenes GOES con identificación de nubes, masas de aire y falsos indicios.

## Módulo 3 · Productos satelitales derivados

Pasa de la imagen a las variables estimadas por algoritmos y a sus incertidumbres frente a la observación en superficie.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-12-022](clase-022.md) | Detección de convección y topes nubosos fríos | topes sobrepasantes; umbrales de temperatura de brillo; iniciación convectiva; confusión con cirros gruesos | intermedio | 75 |
| [MET-12-023](clase-023.md) | Composición RGB de convección severa | microfísica de tope nuboso diurna; partículas pequeñas e intensidad de corrientes; yunques y firmas en V; validación con rayos | avanzado | 75 |
| [MET-12-024](clase-024.md) | Sensores de microondas pasivas | emisión y dispersión por hidrometeoros; sensores GMI y AMSR2; contraste océano-continente; muestreo orbital intermitente | avanzado | 75 |
| [MET-12-025](clase-025.md) | Estimación satelital de precipitación y sus sesgos | técnicas infrarrojas y de microondas; GPM IMERG y sus versiones; PERSIANN y CHIRPS; subestimación orográfica en los Andes | intermedio | 90 |
| [MET-12-026](clase-026.md) | Vapor integrado estimado desde satélite | recuperación por microondas sobre océano; producto MIMIC-TPW; detección de ríos atmosféricos; vacíos sobre tierra | intermedio | 60 |
| [MET-12-027](clase-027.md) | Vientos atmosféricos derivados del movimiento de trazadores | seguimiento de nubes y vapor; asignación de altura; índice de calidad del vector; escasez de datos en el Pacífico Sur | avanzado | 60 |
| [MET-12-028](clase-028.md) | Detección de humo, aerosoles y focos de incendio | anomalía térmica en 3,9 micrómetros; MODIS, VIIRS y FIRMS; espesor óptico de aerosoles; puntos calientes no forestales | intermedio | 90 |
| [MET-12-029](clase-029.md) | Radar de apertura sintética y sus aplicaciones | retrodispersión y bandas C y L; inundaciones y deslizamientos; interferometría de fase; Sentinel-1 y SAOCOM | avanzado | 90 |
| [MET-12-030](clase-030.md) | Segmentación de nubosidad con procesamiento de imágenes | umbrales y agrupamiento; máscara de nubes en Python con satpy; matriz de errores contra etiquetas manuales; casos sobre nieve y salar | avanzado | 90 |
| [MET-12-031](clase-031.md) | Nubes bajas, niebla y estratos costeros con productos de fase y altura | algoritmos de fase de tope; altura de la capa estratiforme; estratocúmulos sobre océano frío; apoyo de ceilómetros costeros | intermedio | 75 |
| [MET-12-032](clase-032.md) | Índices de superficie desde satélite: vegetación, nieve y temperatura | NDVI y humedad de combustible; NDSI para cobertura nival; temperatura de superficie terrestre; compuestos sin nubes | intermedio | 90 |
| [MET-12-033](clase-033.md) | Validar un producto satelital contra observaciones en tierra | diseño de la muestra de colocalización; detección y falsas alarmas de lluvia; estratificación por región y estación; decisión de uso según propósito | avanzado | 90 |
| [MET-12-034](clase-034.md) | Caso integrador: humo y focos en los incendios de Valparaíso 2024 | imágenes del 2 y 3 de febrero; focos VIIRS y GOES; dirección de la pluma; lo que el satélite no permite afirmar sobre daños | intermedio | 90 |

**Producto integrador del módulo:** Evaluación de un producto satelital de precipitación contra estaciones chilenas con métricas y advertencias de uso.

## Módulo 4 · Radar meteorológico: principios y señal

Introduce el instrumento activo desde la ecuación del radar hasta la velocidad Doppler, con sus geometrías de muestreo.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-12-035](clase-035.md) | Principios del radar y estrategias de barrido | pulso, frecuencia de repetición y alcance; bandas S, C y X; PPI, RHI y volumen; radares meteorológicos instalados en Chile | inicial | 75 |
| [MET-12-036](clase-036.md) | Geometría del haz y propagación en la atmósfera | altura del haz por curvatura terrestre; refracción normal y propagación anómala; ensanchamiento del volumen muestreado; máximo alcance útil | intermedio | 75 |
| [MET-12-037](clase-037.md) | Ecuación del radar y potencia recibida | constante del radar; dispersión de Rayleigh; factor de reflectividad Z; unidades dBZ | avanzado | 90 |
| [MET-12-038](clase-038.md) | Reflectividad radar y su interpretación | dependencia de la sexta potencia del diámetro; escala de colores; banda brillante; firmas de lluvia, nieve y granizo | intermedio | 75 |
| [MET-12-039](clase-039.md) | Relación Z-R y estimación de lluvia por radar | relación de Marshall-Palmer; variación según tipo de precipitación; calibración con pluviómetros; acumulados y perfil vertical | avanzado | 90 |
| [MET-12-040](clase-040.md) | Velocidad Doppler radial y plegamiento | cambio de fase entre pulsos; velocidad de Nyquist; dealiasing de velocidades; convergencia y rotación en la imagen | avanzado | 90 |
| [MET-12-041](clase-041.md) | Radares meteorológicos en Chile y la región: cobertura y vacíos | despliegue de radares de la DMC; radares argentinos cercanos a la cordillera; mapa de alcance efectivo; decisiones en zonas sin radar | intermedio | 60 |
| [MET-12-042](clase-042.md) | Leer un volumen de radar con código abierto | formatos ODIM HDF5 y NEXRAD; librería Py-ART; coordenadas polares a cartesianas; PPI y CAPPI | avanzado | 120 |
| [MET-12-043](clase-043.md) | Caso integrador: diagnóstico de lluvia orográfica con datos de radar | volumen sintético rotulado sobre la zona central; altura de la isoterma cero; acumulado frente a estaciones; zonas sin cobertura | avanzado | 90 |

**Producto integrador del módulo:** Cuaderno de cálculo de alcance, altura del haz, reflectividad y velocidad radial con datos rotulados.

## Módulo 5 · Polarización dual y control de calidad del radar

Añade las variables polarimétricas y enfrenta los artefactos que producen falsas lecturas, especialmente en terreno montañoso.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-12-044](clase-044.md) | Radar de polarización dual | transmisión horizontal y vertical; fase diferencial específica KDP; clasificación de hidrometeoros; capa de fusión | avanzado | 75 |
| [MET-12-045](clase-045.md) | Reflectividad diferencial ZDR | forma achatada de las gotas; valores en granizo y nieve; arcos de ZDR; calibración del sesgo | avanzado | 60 |
| [MET-12-046](clase-046.md) | Correlación copolar en granizo y mezclas | coeficiente rho-hv; mezcla de fases; firma de escombros; distinción de ecos no meteorológicos | avanzado | 60 |
| [MET-12-047](clase-047.md) | Ecos no meteorológicos y ecos de terreno | aves, insectos y polvo; clutter fijo en cerros; parques eólicos; filtros Doppler y polarimétricos | intermedio | 75 |
| [MET-12-048](clase-048.md) | Bloqueo del haz y sombra orográfica en los Andes | fracción de bloqueo con modelo de elevación; elevación mínima utilizable; corrección parcial; planificación de emplazamientos | avanzado | 75 |
| [MET-12-049](clase-049.md) | Atenuación y su corrección en bandas C y X | extinción por lluvia intensa; corrección con fase diferencial; atenuación del radomo mojado; sombra tras celdas intensas | avanzado | 75 |
| [MET-12-050](clase-050.md) | Sesgos de radar y calibración operativa | descalibración de reflectividad; evaporación bajo el haz; comparación con radares satelitales; bitácora de correcciones | avanzado | 75 |
| [MET-12-051](clase-051.md) | Clasificación de hidrometeoros por lógica difusa | funciones de pertenencia polarimétricas; capa de fusión como restricción; validación con reportes de granizo; errores de clasificación | avanzado | 75 |
| [MET-12-052](clase-052.md) | Caso integrador: depurar ecos en un entorno cordillerano | datos sintéticos con clutter y bloqueo; aplicación de la librería wradlib; mapa de calidad por píxel; decisión sobre zonas no informables | avanzado | 90 |

**Producto integrador del módulo:** Protocolo de depuración de un volumen de radar con cada corrección documentada y su efecto medido.

## Módulo 6 · Integración multisensor y nowcasting

Combina satélite, radar, rayos y estaciones para seguir sistemas a muy corto plazo, haciendo explícitas latencias y falsos positivos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-12-053](clase-053.md) | Detección de rayos desde tierra y desde el espacio | redes WWLLN y GLD360; sensor GLM de GOES; eficiencia de detección; aumento súbito de actividad | intermedio | 60 |
| [MET-12-054](clase-054.md) | Mosaicos y composiciones multifuente | reglas de fusión radar-satélite; pesos por calidad; sincronización temporal; costuras y discontinuidades | intermedio | 75 |
| [MET-12-055](clase-055.md) | Seguimiento de celdas convectivas | identificación por umbrales; algoritmos TITAN y tobac; fusiones y divisiones; atributos de la trayectoria | avanzado | 90 |
| [MET-12-056](clase-056.md) | Nowcasting por extrapolación de ecos y nubes | advección por correlación cruzada y flujo óptico; librería pysteps; pérdida de habilidad con la antelación; crecimiento y decaimiento no capturados | avanzado | 90 |
| [MET-12-057](clase-057.md) | Latencia de productos y ventanas de decisión | cadena desde medición a usuario; hora de validez frente a hora de publicación; datos atrasados presentados como actuales; presupuesto de tiempo para actuar | intermedio | 60 |
| [MET-12-058](clase-058.md) | Limitaciones y falsos positivos de la teledetección | tasa base y falsas detecciones; nube fría sin lluvia; foco térmico industrial; diferencia entre detección y alerta oficial de SENAPRED | intermedio | 75 |
| [MET-12-059](clase-059.md) | Comparación cuantitativa entre sensores y estaciones | colocalización espacio-temporal; sesgo y correlación; representatividad de punto frente a píxel; informe de concordancia | avanzado | 120 |
| [MET-12-060](clase-060.md) | Productos de incendios y ceniza para mesas de monitoreo | alertas de focos frente a perímetros; altura de la columna de ceniza; erupciones de Calbuco 2015 y Chaitén 2008; mensajes que requieren confirmación de CONAF o SERNAGEOMIN | avanzado | 75 |
| [MET-12-061](clase-061.md) | Catálogo de fuentes, licencias y trazabilidad de imágenes | condiciones de uso de NOAA y Copernicus; cita de imagen con hora UTC; conservación del archivo original; registro del procesamiento | intermedio | 60 |
| [MET-12-062](clase-062.md) | Proyecto integrador: reconstrucción de un evento histórico chileno | sistema frontal de junio de 2023; cronología con GOES, rayos y estaciones; afirmaciones con nivel de evidencia; informe sin formato de alerta | avanzado | 180 |

**Producto integrador del módulo:** Análisis de un evento histórico con comparación de sensores, cronología de latencias y declaración de incertidumbre.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

