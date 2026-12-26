# Bloque 10 · Circulación general y variabilidad climática

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 09](../bloque-09/README.md) · [Bloque 11 →](../bloque-11/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟢 La atmósfera física | 6 | 57 | 71 | [04](../bloque-04/README.md), [08](../bloque-08/README.md) |

## 🎯 Resultado de aprendizaje

Explicar la circulación planetaria y los modos de variabilidad que modulan el tiempo y el clima de Chile.

**Fuera de alcance aquí:** cambio climático antropogénico (bloque 19); océano físico (bloque 15).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Balance de energía y circulación media"]
    M2["2 · Chorros, ondas y tormentas extratropicales"]
    M3["3 · Circulaciones tropicales y monzón sudamericano"]
    M4["4 · El Niño-Oscilación del Sur"]
    M5["5 · Modos extratropicales y decadales"]
    M6["6 · Predictibilidad y pronóstico estacional"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Balance de energía y circulación media

Parte del desequilibrio radiativo entre latitudes y reconstruye las celdas, los anticiclones y la convergencia que definen el clima medio.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-10-001](clase-001.md) | Desequilibrio radiativo entre el ecuador y los polos | radiación neta por latitud; exceso tropical y déficit polar; curvas de onda corta absorbida y onda larga emitida CERES | inicial | 60 |
| [MET-10-002](clase-002.md) | Transporte meridional de calor en atmósfera y océano | flujo de energía en petawatts; reparto atmósfera-océano por latitud; calor sensible, latente y geopotencial; cálculo del transporte implícito desde la radiación neta | inicial | 75 |
| [MET-10-003](clase-003.md) | Efecto de Coriolis y conservación del momento angular en la circulación | momento angular absoluto; aceleración zonal del aire que se desplaza al polo; límite de una celda única hasta el polo; experimentos de tanque rotatorio | inicial | 75 |
| [MET-10-004](clase-004.md) | La circulación general como sistema tricelular | modelo de Hadley, Ferrel y polar; vientos alisios, oestes y estes polares; medias zonales de viento y presión; limitaciones del esquema clásico | inicial | 60 |
| [MET-10-005](clase-005.md) | Celda de Hadley y subsidencia subtropical | rama ascendente ecuatorial; inversión de subsidencia frente a Chile; migración estacional de la celda; función de corriente de masa | inicial | 75 |
| [MET-10-006](clase-006.md) | Celdas de Ferrel y polar como circulaciones indirectas y débiles | circulación indirecta térmicamente; media euleriana frente a flujos de remolinos; celda polar antártica; contraste Hadley-Ferrel en reanálisis ERA5 | intermedio | 60 |
| [MET-10-007](clase-007.md) | Zona de convergencia intertropical y sus desplazamientos | convergencia de alisios; migración estacional y asimetría norte-sur; radiación de onda larga saliente como indicador; zona de convergencia del Pacífico Sur | inicial | 60 |
| [MET-10-008](clase-008.md) | Anticiclones subtropicales y su origen dinámico | cinturón de altas presiones; contraste océano-continente; giro anticiclónico en el hemisferio sur; posición media en verano e invierno | inicial | 60 |
| [MET-10-009](clase-009.md) | El anticiclón del Pacífico Sur y el régimen de Chile | desierto de Atacama y aridez; viento sur costero y surgencia; desplazamiento invernal y lluvias en la zona central; índice de intensidad y latitud del centro | intermedio | 75 |
| [MET-10-010](clase-010.md) | Diagnosticar la circulación media con reanálisis ERA5 | promedios zonales y climatologías mensuales; mapas de viento y presión con Python xarray; sección latitud-presión de viento meridional; comparación verano-invierno | intermedio | 90 |
| [MET-10-011](clase-011.md) | Circulación de Brewer-Dobson y acoplamiento con la estratosfera | ascenso tropical y descenso polar; transporte de ozono; vórtice polar antártico; calentamiento estratosférico súbito de 2019 | intermedio | 60 |
| [MET-10-012](clase-012.md) | Caso integrador: la circulación media detrás de los climas de Chile | perfil latitudinal de precipitación anual; posición del anticiclón y de los oestes; datos DMC de Antofagasta, Santiago y Puerto Montt; explicación causal frente a mera descripción | inicial | 90 |

**Producto integrador del módulo:** Lámina explicativa de la circulación media que sitúa a Chile de Arica a la Antártica.

## Módulo 2 · Chorros, ondas y tormentas extratropicales

Con la circulación media clara, incorpora el viento térmico, las ondas planetarias y las tormentas que mueven calor y humedad hacia Chile.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-10-013](clase-013.md) | Viento térmico y formación de las corrientes en chorro | gradiente meridional de temperatura; ecuación del viento térmico; máximo de viento bajo la tropopausa; cálculo con sondeos de Antofagasta y Punta Arenas | intermedio | 75 |
| [MET-10-014](clase-014.md) | Chorro subtropical y chorro polar sobre Sudamérica | altitud y latitud típicas; entradas y salidas de jet streak; ciclo estacional sobre Chile; carta de 250 hPa | intermedio | 75 |
| [MET-10-015](clase-015.md) | Ondas de Rossby planetarias y número de onda | efecto beta y conservación de vorticidad potencial; velocidad de fase de Rossby; diagramas de Hovmöller; trenes de ondas desde el Pacífico tropical | intermedio | 75 |
| [MET-10-016](clase-016.md) | Tormentas de latitudes medias como transporte de calor y humedad | inestabilidad baroclínica como mecanismo; flujos de remolinos transientes; cintas transportadoras cálida y fría; contribución de los ríos atmosféricos al transporte | intermedio | 75 |
| [MET-10-017](clase-017.md) | Trayectorias de tormentas del hemisferio sur | densidad de ciclones extratropicales; storm track y su estacionalidad; desplazamiento hacia el polo en verano; efecto sobre Magallanes y Aysén | intermedio | 60 |
| [MET-10-018](clase-018.md) | Jets de bajo nivel en Sudamérica | jet al este de los Andes y transporte amazónico; jet costero frente a Chile central; jet barrera cordillerano; perfil vertical y ciclo diurno | intermedio | 75 |
| [MET-10-019](clase-019.md) | Bloqueos atmosféricos: diagnóstico y tipos | índices de bloqueo de Tibaldi-Molteni; configuraciones omega y dipolo; región de máxima frecuencia cerca del mar de Bellingshausen; diferencias con una dorsal transitoria | avanzado | 75 |
| [MET-10-020](clase-020.md) | Persistencia de bloqueos y sus impactos en Chile | duración y mantenimiento por remolinos; déficit de lluvia en la zona central; desvío de tormentas y bajas segregadas; olas de calor asociadas a dorsales persistentes | avanzado | 75 |
| [MET-10-021](clase-021.md) | Acumulación de energía, activación y ruptura de ondas de Rossby | flujo de actividad de ondas; velocidad de grupo corriente abajo; ruptura anticiclónica y ciclónica; origen de bajas segregadas | avanzado | 75 |
| [MET-10-022](clase-022.md) | Interacción entre chorro, ondas y cordillera de los Andes | ondas estacionarias forzadas por el relieve; deformación de sistemas al cruzar la cordillera; ciclogénesis a sotavento en Argentina; bloqueo orográfico del flujo del oeste | avanzado | 60 |
| [MET-10-023](clase-023.md) | Caso integrador: un invierno de chorro desplazado sobre Chile | sistemas frontales de junio de 2023; secuencia de cartas de 250 y 500 hPa; ondas de Rossby y aporte subtropical de humedad; bitácora de evidencias y supuestos | intermedio | 90 |

**Producto integrador del módulo:** Análisis de una semana invernal con chorro, ondas, bloqueo y trayectorias de tormentas sobre el Pacífico suroriental.

## Módulo 3 · Circulaciones tropicales y monzón sudamericano

Traslada la mirada al eje zonal y estacional de los trópicos, base indispensable antes de abordar El Niño y sus teleconexiones.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-10-024](clase-024.md) | Circulación de Walker y gradiente zonal del Pacífico | ascenso en Indonesia y subsidencia en el Pacífico oriental; gradiente de temperatura superficial y alisios; retroalimentación de Bjerknes; diagrama longitud-altura | intermedio | 75 |
| [MET-10-025](clase-025.md) | Monzón sudamericano: ciclo estacional de la lluvia | inicio y retiro de la estación lluviosa; calentamiento continental y flujo amazónico; zona de convergencia del Atlántico Sur; régimen de precipitación boliviano | intermedio | 75 |
| [MET-10-026](clase-026.md) | Alta de Bolivia y ventilación en altura | anticiclón a 200 hPa; baja del Nordeste de Brasil; calor latente amazónico como forzante; vientos del este sobre el altiplano | intermedio | 60 |
| [MET-10-027](clase-027.md) | Invierno altiplánico como fase húmeda del norte de Chile | lluvias de verano en Arica y Parinacota y Tarapacá; advección de humedad desde el este; quebradas activadas y aluviones; variabilidad entre fases húmedas y secas | intermedio | 75 |
| [MET-10-028](clase-028.md) | Oscilación Madden-Julian: estructura y propagación | período de 30 a 90 días; dipolo de convección que viaja al este; diagrama de Hovmöller de radiación saliente; ondas ecuatoriales acopladas | intermedio | 75 |
| [MET-10-029](clase-029.md) | Fases RMM de la Oscilación Madden-Julian y su señal en Chile | índice de Wheeler-Hendon; diagrama de fases y amplitud; teleconexión extratropical por ondas de Rossby; señal sobre lluvia en Chile central y sus límites | avanzado | 75 |
| [MET-10-030](clase-030.md) | Ondas tropicales y modos ecuatoriales atrapados | solución de Matsuno en el plano beta ecuatorial; ondas Kelvin atmosféricas; ondas Rossby ecuatoriales; diagrama de Wheeler-Kiladis | avanzado | 75 |
| [MET-10-031](clase-031.md) | Cambios intraestacionales de fase en el invierno altiplánico | fases activas e inactivas; desplazamiento meridional de la alta de Bolivia; rachas secas del verano; series diarias de estaciones del altiplano | intermedio | 60 |
| [MET-10-032](clase-032.md) | Caso integrador: pulsos húmedos en el altiplano chileno | episodio de febrero de 2019 en el norte grande; posición de la alta de Bolivia; fase de la MJO durante el episodio; registros de la DGA y la DMC | intermedio | 90 |

**Producto integrador del módulo:** Informe de un episodio de invierno altiplánico que relaciona monzón, alta de Bolivia y actividad intraestacional.

## Módulo 4 · El Niño-Oscilación del Sur

Dedica un módulo completo al principal modo interanual, desde su mecanismo acoplado hasta sus índices y efectos observados en Chile.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-10-033](clase-033.md) | El Niño y La Niña: anomalías y estado neutral | condiciones neutrales, cálidas y frías; cambios en termoclina y alisios; regiones Niño 1+2, 3, 3.4 y 4; ciclo de vida típico de un evento | inicial | 60 |
| [MET-10-034](clase-034.md) | Oscilación del Sur y el índice SOI | presión en Tahití y Darwin; estandarización del SOI; acoplamiento con la temperatura del mar; ruido diario frente a media mensual | intermedio | 60 |
| [MET-10-035](clase-035.md) | Mecanismos acoplados de ENSO: recarga y oscilador retardado | retroalimentación de Bjerknes; ondas Kelvin y Rossby como memoria; oscilador de recarga de Jin; asimetría entre El Niño y La Niña | avanzado | 90 |
| [MET-10-036](clase-036.md) | ONI, ONI relativo y clasificación de episodios | media trimestral en Niño 3.4; umbral de 0,5 °C y persistencia; período base móvil y ONI relativo; cálculo con datos NOAA CPC | intermedio | 75 |
| [MET-10-037](clase-037.md) | Limitaciones de los índices ENSO y diversidad de eventos | El Niño del Pacífico central y del oriental; Niño costero frente a Perú; índice multivariado MEI; desacople entre océano y atmósfera | avanzado | 75 |
| [MET-10-038](clase-038.md) | Teleconexiones atmosféricas de ENSO hacia el Pacífico Sur | tren de ondas Pacífico-Sudamericano; bloqueo en Amundsen-Bellingshausen; desplazamiento del chorro subtropical; mapas de regresión sobre Niño 3.4 | intermedio | 75 |
| [MET-10-039](clase-039.md) | ENSO y precipitación en las regiones de Chile | zona central en invierno y primavera; señal en el altiplano de signo contrario; nieve andina y caudales; contraejemplos de 1997 y 2015 a 2019 | intermedio | 90 |
| [MET-10-040](clase-040.md) | Monitoreo operacional de ENSO: boyas, altimetría y probabilidades | red TAO/TRITON de boyas; contenido de calor ecuatorial; discusión mensual de NOAA CPC; sistema de alerta ENSO y sus categorías | intermedio | 75 |
| [MET-10-041](clase-041.md) | Pluma de modelos ENSO y habilidad según el mes de inicio | pluma de pronósticos IRI; modelos dinámicos frente a estadísticos; habilidad antes y después del otoño; casos de falsas alarmas de 2014 y 2017 | avanzado | 75 |
| [MET-10-042](clase-042.md) | Caso integrador: El Niño de 1997 y La Niña de 1998 en Chile | lluvias de 1997 en la zona central; sequía de 1998 y restricción hídrica; reconstrucción de índices de ambos años; qué podía anticiparse y qué no | intermedio | 90 |

**Producto integrador del módulo:** Ficha de diagnóstico ENSO con índices calculados, fase clasificada y lectura prudente de sus efectos regionales.

## Módulo 5 · Modos extratropicales y decadales

Añade los modos que compiten o se combinan con ENSO, desde el Modo Anular del Sur hasta la variabilidad multidecadal.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-10-043](clase-043.md) | Oscilación antártica: el Modo Anular del Sur | diferencia de presión entre 40° y 65° sur; fase positiva y negativa; índice de Marshall e índice por EOF; desplazamiento de los vientos del oeste | intermedio | 75 |
| [MET-10-044](clase-044.md) | Modo Anular del Sur y lluvias en el sur y centro de Chile | déficit en la zona centro-sur en fase positiva; relación con el agujero de ozono; estacionalidad de la señal; interacción con ENSO | intermedio | 75 |
| [MET-10-045](clase-045.md) | Dipolo del océano Índico y sus señales remotas | índice DMI; fases positiva y negativa; propagación de ondas hacia Sudamérica; evidencia limitada para Chile | intermedio | 60 |
| [MET-10-046](clase-046.md) | Oscilación Decadal del Pacífico | patrón espacial y su índice; diferencias con ENSO; cambio de régimen de 1976-1977; modulación de teleconexiones en Chile | intermedio | 75 |
| [MET-10-047](clase-047.md) | Variabilidad interanual del clima chileno | coeficiente de variación de la lluvia anual; gradiente norte-sur de variabilidad; contribución relativa de los modos; series de Quinta Normal | intermedio | 75 |
| [MET-10-048](clase-048.md) | Variabilidad multidecadal y el riesgo de registros cortos | oscilación multidecadal atlántica; reconstrucciones con anillos de árboles; artefactos por filtrado de series cortas; períodos base y percepción de normalidad | avanzado | 75 |
| [MET-10-049](clase-049.md) | Interacciones entre ENSO, SAM, PDO e IOD | composites condicionados por dos modos; correlación parcial; interferencia constructiva y destructiva; riesgo de muestras pequeñas | avanzado | 75 |
| [MET-10-050](clase-050.md) | Composites y regresiones para atribuir señales a un modo | selección de años por umbral; anomalías compuestas y significancia; rezagos temporales; comparaciones múltiples y falsos hallazgos | avanzado | 90 |
| [MET-10-051](clase-051.md) | Caso integrador: la megasequía de Chile central desde 2010 | déficit persistente documentado por el CR2; aporte de PDO, ENSO y SAM; separación con la señal antropogénica que se aborda en el bloque 19; embalses y agua potable rural | avanzado | 90 |

**Producto integrador del módulo:** Matriz comparativa de modos con índice, escala temporal, región afectada y nivel de evidencia para Chile.

## Módulo 6 · Predictibilidad y pronóstico estacional

Cierra el bloque convirtiendo los modos de variabilidad en perspectivas probabilísticas y en mensajes que no prometan certezas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-10-052](clase-052.md) | Fuentes y límites de la predictibilidad estacional | condiciones de borde frente a condiciones iniciales; señal y ruido interno; barrera de predictibilidad de primavera; diferencia entre tiempo y clima estacional | avanzado | 75 |
| [MET-10-053](clase-053.md) | Métodos estadísticos y dinámicos de pronóstico estacional | regresión y análisis canónico con CPT; ensambles acoplados de Copernicus C3S; multimodelo NMME; hindcasts y corrección de sesgo | avanzado | 90 |
| [MET-10-054](clase-054.md) | Lectura de pronósticos por terciles y su habilidad | categorías bajo, normal y sobre lo normal; probabilidad climatológica de 33 por ciento; puntaje de habilidad RPSS; boletines de la DMC y del CEAZA | avanzado | 75 |
| [MET-10-055](clase-055.md) | Comunicación de perspectivas estacionales a usuarios | lenguaje probabilístico y no determinista; errores de titular sobre El Niño; decisiones de riego, embalses e incendios; registro y revisión posterior de lo anunciado | avanzado | 75 |
| [MET-10-056](clase-056.md) | Pronóstico subestacional de dos a seis semanas | vacío entre medio plazo y estacional; base de datos S2S de la OMM; fuentes en MJO y estratosfera; productos semanales de anomalías | avanzado | 75 |
| [MET-10-057](clase-057.md) | Caso integrador: perspectiva estacional para la zona central de Chile | estado de ENSO y SAM; consenso de modelos internacionales; habilidad por estación del año; boletín educativo rotulado como no oficial | avanzado | 120 |

**Producto integrador del módulo:** Boletín estacional experimental con probabilidades por tercil, habilidad histórica y advertencias explícitas.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

