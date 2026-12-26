# Bloque 08 · Dinámica atmosférica

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 07](../bloque-07/README.md) · [Bloque 09 →](../bloque-09/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟢 La atmósfera física | 7 | 71 | 75 | [02](../bloque-02/README.md), [03](../bloque-03/README.md) |

## 🎯 Resultado de aprendizaje

Derivar y aplicar las ecuaciones del movimiento para explicar vientos, vorticidad, ondas y desarrollo de sistemas.

**Fuera de alcance aquí:** circulación general y oscilaciones (bloque 10); análisis sinóptico operativo (bloque 14).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Referencia rotante y fuerzas"]
    M2["2 · Ecuaciones del movimiento y de continuidad"]
    M3["3 · Vientos de equilibrio y fricción"]
    M4["4 · Cinemática, movimiento vertical y viento térmico"]
    M5["5 · Vorticidad, circulación y vorticidad potencial"]
    M6["6 · Teoría cuasigeostrófica y ondas"]
    M7["7 · Inestabilidades y desarrollo de sistemas"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
    M6 --> M7
```

## Módulo 1 · Referencia rotante y fuerzas

Parte del análisis de las fuerzas reales y aparentes, base de toda la dinámica en un planeta que gira.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-001](clase-001.md) | La atmósfera como fluido continuo | Hipótesis del continuo; Campos de velocidad y presión; Descripción euleriana; Esfuerzos normales y tangenciales | intermedio | 60 |
| [MET-08-002](clase-002.md) | Fuerzas reales sobre una parcela | Atracción gravitacional terrestre; Fuerza de presión; Fuerza de viscosidad; Fuerzas de volumen y de superficie | intermedio | 60 |
| [MET-08-003](clase-003.md) | Marcos de referencia en rotación | Derivada en sistema inercial y rotante; Vector angular terrestre; Aceleración absoluta y relativa; Deducción vectorial | intermedio | 60 |
| [MET-08-004](clase-004.md) | Fuerza centrífuga y gravedad efectiva | Aceleración centrípeta; Gravedad aparente; Achatamiento terrestre; Superficies geopotenciales | intermedio | 60 |
| [MET-08-005](clase-005.md) | Fuerza de Coriolis | Componentes horizontales y verticales; Parámetro f y latitud; Desvío a la izquierda en el hemisferio sur; Mito del desagüe | intermedio | 60 |
| [MET-08-006](clase-006.md) | Gradiente horizontal de presión | Deducción por unidad de masa; Espaciamiento de isobaras; Gradiente en coordenadas de presión; Magnitudes típicas | intermedio | 60 |
| [MET-08-007](clase-007.md) | Balance de fuerzas en coordenadas rotantes | Suma vectorial de aceleraciones; Aproximación tangente al planeta; Parámetro beta; Plano f y plano beta | intermedio | 60 |
| [MET-08-008](clase-008.md) | Movimiento inercial en un disco rotante | Experimento de la pelota en un carrusel; Trayectorias en ambos marcos; Simulación numérica de la desviación; Lectura de la latitud | intermedio | 60 |
| [MET-08-009](clase-009.md) | Caso integrador: fuerzas sobre el aire entre Arica y Punta Arenas | Parámetro de Coriolis por latitud; Gradientes sintéticos; Comparación de aceleraciones; Diagramas vectoriales | intermedio | 90 |

**Producto integrador del módulo:** Diagrama cuantitativo de fuerzas sobre parcelas a distintas latitudes chilenas.

## Módulo 2 · Ecuaciones del movimiento y de continuidad

Formula las ecuaciones primitivas y las simplifica con análisis de escala antes de buscar balances.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-010](clase-010.md) | Derivación de las ecuaciones del movimiento | Segunda ley en sistema rotante; Forma vectorial; Componentes en coordenadas esféricas; Términos métricos | intermedio | 60 |
| [MET-08-011](clase-011.md) | Análisis de escala sinóptico y número de Rossby | Escalas horizontales y verticales; Términos dominantes; Aproximación hidrostática; Régimen geostrófico y ageostrófico | intermedio | 60 |
| [MET-08-012](clase-012.md) | Ecuación de continuidad del aire | Conservación de masa; Forma de flujo y lagrangiana; Versión en presión; Incompresibilidad aparente | intermedio | 60 |
| [MET-08-013](clase-013.md) | Ecuación termodinámica en la dinámica | Primera ley con temperatura potencial; Calentamiento diabático; Parámetro de estabilidad; Sistema cerrado de ecuaciones | intermedio | 60 |
| [MET-08-014](clase-014.md) | Ecuaciones primitivas en coordenadas de presión | Geopotencial e hipsometría; Velocidad omega; Condiciones de borde; Ventajas frente a altura | intermedio | 60 |
| [MET-08-015](clase-015.md) | Aproximación de Boussinesq | Densidad constante salvo en flotabilidad; Rango de validez; Circulaciones someras; Conjunto de ecuaciones resultante | intermedio | 60 |
| [MET-08-016](clase-016.md) | Aproximación anelástica | Estado de referencia estratificado; Filtrado de ondas acústicas; Convección profunda; Diferencias con Boussinesq | intermedio | 60 |
| [MET-08-017](clase-017.md) | Condiciones de borde cinemáticas y dinámicas | Borde inferior sobre terreno; Superficie libre; Tendencia de la presión en superficie; Ecuación de tendencia de Bjerknes | intermedio | 60 |
| [MET-08-018](clase-018.md) | Ecuaciones de aguas someras | Capa homogénea con superficie libre; Conservación de masa y momento; Ondas rápidas y lentas; Modelo de prueba numérico | intermedio | 60 |
| [MET-08-019](clase-019.md) | Caso integrador: estimar términos para un sistema sobre el Pacífico sur | Lectura de escalas en un mapa sintético; Cálculo de cada término; Verificación de balances dominantes; Discusión de errores | intermedio | 90 |

**Producto integrador del módulo:** Derivación comentada de las ecuaciones de movimiento y su análisis de escala sinóptico.

## Módulo 3 · Vientos de equilibrio y fricción

Construye los modelos de viento que aproximan el flujo observado y sus desviaciones.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-020](clase-020.md) | Viento geostrófico | Equilibrio presión-Coriolis; Regla de Buys Ballot austral; Cálculo desde geopotencial; Límites cerca del ecuador | intermedio | 60 |
| [MET-08-021](clase-021.md) | Viento de gradiente | Flujo curvo y aceleración centrípeta; Casos ciclónico y anticiclónico; Subgeostrófico y supergeostrófico; Límite de anticiclones | intermedio | 60 |
| [MET-08-022](clase-022.md) | Flujos ciclostrófico e inercial | Remolinos de pequeña escala; Trombas y tornados; Círculos de inercia; Periodo inercial por latitud | intermedio | 60 |
| [MET-08-023](clase-023.md) | Coordenadas naturales y trayectorias | Sistema tangente y normal; Radio de curvatura; Líneas de corriente frente a trayectorias; Fórmula de Blaton | intermedio | 60 |
| [MET-08-024](clase-024.md) | Fricción superficial y espiral de Ekman | Balance de tres fuerzas; Ángulo de cruce de isobaras; Solución de Ekman; Bombeo de Ekman | intermedio | 60 |
| [MET-08-025](clase-025.md) | Viento ageostrófico | Definición y magnitud; Aceleraciones de parcela; Efectos isalobárico y de curvatura; Circulación en entradas y salidas de chorro | intermedio | 60 |
| [MET-08-026](clase-026.md) | Rachas y ráfagas | Definición OMM de racha; Transferencia de momento desde altura; Factor de racha; Caso de viento sobre el sur de Chile | intermedio | 60 |
| [MET-08-027](clase-027.md) | Cálculo del viento geostrófico desde cartas y grillas | Separación de isobaras o isohipsas; Diferencias centradas; Errores del gradiente; Comparación con radiosondeo | intermedio | 60 |
| [MET-08-028](clase-028.md) | Balance flujo curvo en sistemas chilenos idealizados | Baja costera sintética; Borde del anticiclón subtropical; Resolución de la ecuación cuadrática; Raíces físicamente válidas | intermedio | 60 |
| [MET-08-029](clase-029.md) | Caso integrador: rosas de viento y balance de fuerzas | Construcción de rosas estacionales; Comparación con viento geostrófico; Efecto de fricción y relieve; Datos sintéticos rotulados | intermedio | 90 |

**Producto integrador del módulo:** Comparación de vientos teóricos calculados con datos sintéticos de estación y altura.

## Módulo 4 · Cinemática, movimiento vertical y viento térmico

Relaciona la forma del flujo con ascensos y con la estructura de temperatura, eslabón hacia la vorticidad.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-030](clase-030.md) | Convergencia y divergencia | Divergencia horizontal; Dificultad del cálculo con viento observado; Difluencia frente a divergencia; Patrones en superficie y altura | intermedio | 60 |
| [MET-08-031](clase-031.md) | Movimiento vertical por continuidad | Método cinemático; Teorema de compensación de Dines; Nivel de no divergencia; Método adiabático | intermedio | 60 |
| [MET-08-032](clase-032.md) | Advección de temperatura | Forma vectorial; Advección cálida y fría; Cálculo gráfico con isotermas; Giro del viento con la altura | intermedio | 60 |
| [MET-08-033](clase-033.md) | Viento térmico y baroclinicidad | Deducción desde hidrostática; Cizalladura geostrófica; Atmósfera barotrópica y baroclínica; Origen de la corriente en chorro | intermedio | 60 |
| [MET-08-034](clase-034.md) | Balance térmico del viento aplicado | Hodograma geostrófico; Gradiente meridional medio; Estimación con dos niveles; Desviaciones observadas | intermedio | 60 |
| [MET-08-035](clase-035.md) | Transporte de humedad | Flujo de vapor; Convergencia de humedad; Balance evaporación menos precipitación; Ríos atmosféricos como ejemplo dinámico | intermedio | 60 |
| [MET-08-036](clase-036.md) | Momento y flujo sobre montañas | Arrastre orográfico; Presión a ambos lados de la cordillera; Torque de montaña; Ruptura de ondas | intermedio | 60 |
| [MET-08-037](clase-037.md) | Deformación del flujo y concentración de gradientes | Ejes de dilatación y contracción; Puntos de silla; Efecto sobre isotermas; Cálculo en grilla | intermedio | 60 |
| [MET-08-038](clase-038.md) | Caso integrador: diagnóstico cinemático de un frente sobre Chile | Divergencia y advección en 850 hPa; Signo del movimiento vertical; Viento térmico observado; Síntesis con datos sintéticos | intermedio | 90 |

**Producto integrador del módulo:** Diagnóstico de divergencia, velocidad vertical, advección y viento térmico en una grilla sintética.

## Módulo 5 · Vorticidad, circulación y vorticidad potencial

Presenta las cantidades rotacionales y conservadas que explican la evolución de los sistemas atmosféricos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-039](clase-039.md) | Vorticidad relativa, planetaria y absoluta | Componente vertical; Cizalle y curvatura; Signo ciclónico en el sur; Vorticidad absoluta | avanzado | 60 |
| [MET-08-040](clase-040.md) | Circulación y teorema de Kelvin | Integral de línea; Fluido barotrópico; Teorema de Bjerknes; Circulación de brisa | avanzado | 60 |
| [MET-08-041](clase-041.md) | Ecuación de vorticidad | Estiramiento y contracción; Inclinación de tubos; Término solenoidal; Análisis de escala | avanzado | 60 |
| [MET-08-042](clase-042.md) | Advección de vorticidad | Mapas de 500 hPa; Advección ciclónica corriente arriba; Relación con divergencia; Errores de interpretación | avanzado | 60 |
| [MET-08-043](clase-043.md) | Conservación de la vorticidad absoluta y potencial barotrópica | Modelo de aguas someras; Columna que se estira; Desvío del flujo al cruzar montañas; Vaguada de sotavento andina | avanzado | 60 |
| [MET-08-044](clase-044.md) | Vorticidad potencial de Ertel | Definición en coordenadas isentrópicas; Unidades PVU; Tropopausa dinámica; Anomalías y su inversión | avanzado | 60 |
| [MET-08-045](clase-045.md) | Transporte isentrópico | Coordenada de temperatura potencial; Ascenso deslizante; Trayectorias isentrópicas; Límites por calentamiento diabático | avanzado | 60 |
| [MET-08-046](clase-046.md) | Intercambio estratosfera-troposfera | Pliegues de tropopausa; Intrusiones de aire seco; Ozono que desciende; Bajas segregadas | avanzado | 60 |
| [MET-08-047](clase-047.md) | Inversión de vorticidad potencial por partes | Anomalía y flujo inducido; Condición de balance; Superposición aproximada; Interacción entre niveles | avanzado | 60 |
| [MET-08-048](clase-048.md) | Caso integrador: flujo del oeste que cruza la cordillera | Conservación de vorticidad potencial; Curvatura resultante; Efecto a sotavento en Argentina y Chile; Supuestos del modelo idealizado | avanzado | 90 |

**Producto integrador del módulo:** Análisis de conservación de vorticidad potencial para un flujo que cruza los Andes.

## Módulo 6 · Teoría cuasigeostrófica y ondas

Simplifica las ecuaciones para explicar el movimiento vertical sinóptico y la propagación de ondas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-049](clase-049.md) | Teoría cuasigeostrófica | Hipótesis de escala; Ecuación de vorticidad cuasigeostrófica; Ecuación de tendencia del geopotencial; Vorticidad potencial cuasigeostrófica | avanzado | 60 |
| [MET-08-050](clase-050.md) | Ecuación omega y movimiento vertical | Deducción de la ecuación; Forzamiento por vorticidad y temperatura; Vectores Q; Interpretación sinóptica | avanzado | 60 |
| [MET-08-051](clase-051.md) | Ondas atmosféricas y método de perturbaciones | Linealización por perturbaciones; Número de onda y frecuencia; Relación de dispersión; Filtrado de soluciones | avanzado | 60 |
| [MET-08-052](clase-052.md) | Ondas de Rossby | Gradiente de vorticidad planetaria; Velocidad de fase hacia el oeste relativa; Ondas estacionarias; Trenes de onda hacia Sudamérica | avanzado | 60 |
| [MET-08-053](clase-053.md) | Ondas de gravedad internas | Restauración por flotabilidad; Propagación vertical; Ondas de montaña andinas; Deposición de momento | avanzado | 60 |
| [MET-08-054](clase-054.md) | Ondas inercio-gravedad y ajuste geostrófico | Efecto de la rotación; Radio de deformación de Rossby; Ajuste de masa y viento; Señales en la estratosfera | avanzado | 60 |
| [MET-08-055](clase-055.md) | Ondas acústicas, de Lamb y de Kelvin | Ondas rápidas que se filtran; Onda de Lamb tras erupciones; Ondas ecuatoriales; Ondas costeras atrapadas | avanzado | 60 |
| [MET-08-056](clase-056.md) | Energética y velocidad de grupo de ondas planetarias | Flujo de actividad de onda; Guías de onda del chorro; Desarrollo corriente abajo; Rutas hacia Sudamérica | avanzado | 60 |
| [MET-08-057](clase-057.md) | Flujo de Eliassen-Palm y circulación media | Promedio zonal transformado; Flujos de calor y momento; Convergencia del flujo; Frenado del chorro | avanzado | 60 |
| [MET-08-058](clase-058.md) | Ondas topográficas y forzadas por calentamiento | Respuesta estacionaria a montañas; Respuesta de Gill tropical; Longitud crítica de Charney-Drazin; Influencia sobre el invierno austral | avanzado | 60 |
| [MET-08-059](clase-059.md) | Ondas costeras atrapadas y perturbaciones de bajo nivel | Onda de Kelvin costera atmosférica; Barrera andina como guía; Propagación hacia el sur; Relación con vaguadas costeras | avanzado | 60 |
| [MET-08-060](clase-060.md) | Caso integrador: propagación de una onda hacia Chile | Longitud y velocidad de fase; Diagrama Hovmöller sintético; Desarrollo corriente abajo; Límites de la teoría lineal | avanzado | 90 |

**Producto integrador del módulo:** Solución y visualización de ondas y diagnóstico omega con campos idealizados.

## Módulo 7 · Inestabilidades y desarrollo de sistemas

Culmina explicando por qué crecen ciclones, frentes y sistemas intensos, con herramientas de reanálisis.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-08-061](clase-061.md) | Inestabilidad barotrópica e inercial | Energía del cizalle horizontal; Criterio de Rayleigh-Kuo; Inestabilidad inercial; Inestabilidad simétrica | avanzado | 60 |
| [MET-08-062](clase-062.md) | Inestabilidad baroclínica | Modelo de Eady; Modelo de dos capas; Longitud de onda más inestable; Conversión de energía potencial disponible | avanzado | 60 |
| [MET-08-063](clase-063.md) | Mecanismos de ciclogénesis | Interacción de anomalías de vorticidad potencial; Forzamiento en altura; Calor latente; Ciclogénesis a sotavento de los Andes | avanzado | 60 |
| [MET-08-064](clase-064.md) | Frentes como zonas de deformación | Función de frontogénesis; Campo de deformación; Circulación transversal de Sawyer-Eliassen; Procesos de frontólisis | avanzado | 60 |
| [MET-08-065](clase-065.md) | Corrientes en chorro y circulaciones de racha | Máximos de viento en altura; Cuadrantes de ascenso; Acoplamiento con bajo nivel; Signos en el hemisferio sur | avanzado | 60 |
| [MET-08-066](clase-066.md) | Cizalladura vertical y convección | Cizalle unidireccional y curvado; Helicidad relativa; Organización de tormentas; Tormentas rotatorias | avanzado | 60 |
| [MET-08-067](clase-067.md) | Dinámica de sistemas intensos | Balance de vientos en ciclones tropicales; Ciclones extratropicales explosivos; Criterio de Sanders y Gyakum; Bajas costeras intensas | avanzado | 60 |
| [MET-08-068](clase-068.md) | Energética del ciclo de vida de un ciclón | Ciclo de Lorenz de energía; Conversión baroclínica y barotrópica; Oclusión y decaimiento; Cálculo en un volumen | avanzado | 60 |
| [MET-08-069](clase-069.md) | Desarrollo de bajas segregadas | Estrangulamiento de la vaguada; Núcleo frío en altura; Vorticidad potencial aislada; Persistencia sobre el norte y centro de Chile | avanzado | 60 |
| [MET-08-070](clase-070.md) | Ciclones tropicales y por qué rara vez afectan Chile | Requisitos dinámicos de formación; Aguas frías del Pacífico suroriental; Cizalladura y Coriolis; Casos subtropicales observados cerca de Rapa Nui | avanzado | 60 |
| [MET-08-071](clase-071.md) | Caso integrador: diagnóstico dinámico de un sistema con reanálisis | Descarga de campos ERA5; Vorticidad, omega y frontogénesis; Secuencia temporal de mecanismos; Informe con límites del análisis | avanzado | 120 |

**Producto integrador del módulo:** Proyecto de diagnóstico dinámico de un sistema con reanálisis y discusión de mecanismos.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

