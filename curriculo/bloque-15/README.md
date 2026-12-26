# Bloque 15 · Océano, criosfera y climas de Chile

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 14](../bloque-14/README.md) · [Bloque 16 →](../bloque-16/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟣 Observar y analizar | 6 | 61 | 75 | [04](../bloque-04/README.md), [10](../bloque-10/README.md) |

## 🎯 Resultado de aprendizaje

Explicar el acoplamiento océano-atmósfera, la criosfera andina y la diversidad climática de Chile.

**Fuera de alcance aquí:** ENSO y oscilaciones (bloque 10); marejadas y tsunamis como amenaza (bloque 24).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Océano físico y circulación"]
    M2["2 · Interacción océano-atmósfera"]
    M3["3 · Criosfera andina y polar"]
    M4["4 · Climas de Chile"]
    M5["5 · Climas locales y agua atmosférica"]
    M6["6 · Archivos paleoclimáticos y síntesis"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Océano físico y circulación

Describe las propiedades y movimientos del océano que condicionan el clima, partiendo de la masa de agua hasta las ondas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-15-001](clase-001.md) | Propiedades del agua de mar y masas de agua | temperatura, salinidad y densidad; diagrama T-S; agua subantártica y subsuperficial ecuatorial; perfiles de boyas Argo | inicial | 60 |
| [MET-15-002](clase-002.md) | Circulación oceánica superficial y giros subtropicales | forzamiento por el viento; transporte de Ekman; giro del Pacífico Sur; corrientes de borde oriental y occidental | inicial | 75 |
| [MET-15-003](clase-003.md) | Circulación termohalina y agua profunda | formación de agua densa; cinta transportadora global; agua intermedia antártica; escalas de siglos | inicial | 60 |
| [MET-15-004](clase-004.md) | Temperatura superficial del mar y su medición | sensores infrarrojos y de microondas; boyas y estaciones costeras del SHOA; productos OISST; gradiente latitudinal frente a Chile | inicial | 75 |
| [MET-15-005](clase-005.md) | Sistema de la corriente de Humboldt | ramas costera y oceánica; corriente subsuperficial Perú-Chile; zona de mínimo oxígeno; importancia pesquera | inicial | 75 |
| [MET-15-006](clase-006.md) | Surgencia costera y surgencia ecuatorial | viento paralelo a la costa; divergencia de Ekman; focos de Coquimbo, Valparaíso y Concepción; índice de surgencia | intermedio | 75 |
| [MET-15-007](clase-007.md) | Mezcla vertical, capa de mezcla y termoclina | estratificación y flotabilidad; mezcla por viento y enfriamiento; profundidad de la capa de mezcla; barrera para nutrientes | intermedio | 75 |
| [MET-15-008](clase-008.md) | Ondas Kelvin oceánicas | trampa ecuatorial y costera; propagación hacia el este y hacia el polo; señal en nivel del mar; llegada a la costa chilena | avanzado | 75 |
| [MET-15-009](clase-009.md) | Ondas Rossby oceánicas | propagación hacia el oeste; velocidad según latitud; altimetría satelital; ajuste lento de la cuenca | avanzado | 60 |
| [MET-15-010](clase-010.md) | Mareas: fundamentos astronómicos y observación | atracción lunisolar; sicigia y cuadratura; tablas de marea del SHOA; mareógrafos y nivel medio | inicial | 60 |
| [MET-15-011](clase-011.md) | Oleaje: generación y propagación | viento, fetch y duración; altura significativa y período; mar de viento y marejada de fondo; refracción costera | intermedio | 75 |
| [MET-15-012](clase-012.md) | Nivel del mar: componentes y mediciones | expansión térmica y masa; marea y barómetro invertido; altimetría satelital; movimiento vertical tectónico en la costa chilena | intermedio | 60 |
| [MET-15-013](clase-013.md) | Oceanografía del extremo sur: fiordos y Corriente Circumpolar Antártica | frentes polar y subantártico; paso Drake; circulación estuarina en fiordos; aporte de agua dulce glaciar | intermedio | 75 |
| [MET-15-014](clase-014.md) | Datos oceánicos abiertos para Chile | red mareográfica y boyas del SHOA; Copernicus Marine; perfiles Argo; lectura y mapeo en Python | intermedio | 90 |
| [MET-15-015](clase-015.md) | Caso integrador: el mar frente a la zona central de Chile | sección de temperatura sintética y observada; episodio de surgencia; relación con el viento costero; límites de la interpretación | intermedio | 90 |

**Producto integrador del módulo:** Caracterización oceanográfica de una sección frente a Chile con datos públicos de temperatura y salinidad.

## Módulo 2 · Interacción océano-atmósfera

Con el océano descrito, cuantifica los intercambios de calor, agua y momento que acoplan ambos fluidos en la costa y mar abierto.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-15-016](clase-016.md) | Intercambio de momento, calor y agua en la superficie | tensión del viento; fórmulas aerodinámicas bulk; coeficientes de transferencia; intercambio de dióxido de carbono | intermedio | 75 |
| [MET-15-017](clase-017.md) | Balance de calor oceánico superficial | radiación neta de onda corta y larga; flujos sensible y latente; advección y mezcla; cálculo con ERA5 | intermedio | 90 |
| [MET-15-018](clase-018.md) | Calor latente oceánico como combustible de ciclones | flujo de evaporación sobre aguas templadas; contenido de calor; intensificación de ciclones extratropicales; aporte de humedad a ríos atmosféricos | avanzado | 75 |
| [MET-15-019](clase-019.md) | Capa límite marina e inversión del Pacífico suroriental | mar frío bajo aire subsidente; cubierta de estratocúmulos; experimento VOCALS; retroalimentación radiativa | intermedio | 75 |
| [MET-15-020](clase-020.md) | Intercambio de carbono y acidificación del océano | presión parcial de dióxido de carbono; surgencia como fuente; descenso del pH; efectos en cultivo de mariscos | avanzado | 60 |
| [MET-15-021](clase-021.md) | Fitoplancton, desoxigenación y señales climáticas del mar | clorofila desde satélite; zonas de mínimo oxígeno; floraciones algales nocivas en Chiloé; relación con la estratificación | avanzado | 60 |
| [MET-15-022](clase-022.md) | Brisas marinas y circulación costera acoplada | contraste térmico mar-tierra; ciclo diurno del viento; interacción con la surgencia; ventilación de valles costeros | intermedio | 75 |
| [MET-15-023](clase-023.md) | Variabilidad del intercambio océano-atmósfera en la costa chilena | ciclos diurno, sinóptico y estacional; eventos de calma y calentamiento; boyas costeras de centros de investigación; Centro COPAS y CEAZA | avanzado | 75 |
| [MET-15-024](clase-024.md) | Caso integrador: la ola de calor marina y la costa chilena | definición por percentil 90; anomalías en el Pacífico Sur; impactos en ecosistemas y acuicultura; separación de causas y consecuencias | avanzado | 90 |

**Producto integrador del módulo:** Balance de calor superficial estimado para un punto costero, con incertidumbre y efectos sobre la atmósfera.

## Módulo 3 · Criosfera andina y polar

Recorre nieve, hielo marino, glaciares y suelos congelados como reservas de agua y sensores del clima de Chile.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-15-025](clase-025.md) | Componentes de la criosfera y su papel climático | nieve, hielo y suelo congelado; albedo de nieve y hielo; calor latente de fusión; inventario de la DGA | inicial | 60 |
| [MET-15-026](clase-026.md) | Nieve estacional en los Andes | acumulación y fusión; densidad y equivalente en agua; sublimación en el norte; caudales de deshielo | intermedio | 75 |
| [MET-15-027](clase-027.md) | Glaciares de Chile: tipos y distribución | glaciares de valle, montaña y rocosos; Andes secos y húmedos; inventario público de glaciares; cambios de área observados | inicial | 60 |
| [MET-15-028](clase-028.md) | Balance de masa glaciar | método glaciológico y geodésico; acumulación y ablación; línea de equilibrio; glaciar Echaurren Norte | intermedio | 90 |
| [MET-15-029](clase-029.md) | Campos de Hielo Patagónicos | Campo de Hielo Norte y Sur; glaciares que terminan en lagos y fiordos; desprendimiento de témpanos; medición por altimetría y gravimetría GRACE | intermedio | 75 |
| [MET-15-030](clase-030.md) | Permafrost y ambientes periglaciales andinos | definición térmica; glaciares rocosos como indicador; estabilidad de laderas; vacíos de monitoreo | intermedio | 60 |
| [MET-15-031](clase-031.md) | Hielo marino antártico | ciclo estacional de extensión; polinias y rechazo de salmuera; mínimos recientes desde 2023; observación por microondas | intermedio | 60 |
| [MET-15-032](clase-032.md) | Acoplamiento entre hielo, mar y atmósfera | retroalimentación hielo-albedo; flujos sobre hielo y agua abierta; vientos catabáticos; influencia en ciclones australes | avanzado | 75 |
| [MET-15-033](clase-033.md) | Precipitación sobre nieve y línea de nieve | altura de la isoterma cero; fusión acelerada; crecidas invernales; detección con cámaras y satélite | intermedio | 60 |
| [MET-15-034](clase-034.md) | Glaciares y peligros asociados a lagos glaciares | vaciamiento de lagos glaciares; lago Cachet 2 en Aysén; detritos sobre hielo; monitoreo y alerta local | avanzado | 60 |
| [MET-15-035](clase-035.md) | Caso integrador: aporte glaciar y nival al río Maipo | reparto entre nieve y hielo en años secos; registros de caudal de la DGA; abastecimiento de Santiago; incertidumbre de las estimaciones | avanzado | 90 |

**Producto integrador del módulo:** Balance hídrico nival y glaciar de una cuenca andina con fuentes, supuestos e incertidumbre explícitos.

## Módulo 4 · Climas de Chile

Sintetiza océano, relieve y circulación para clasificar y explicar la diversidad climática desde Arica hasta la Antártica y las islas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-15-036](clase-036.md) | Factores del clima y elaboración de climogramas | latitud, altitud y continentalidad; influencia oceánica y cordillera; climograma ombrotérmico; normales de la DMC | inicial | 60 |
| [MET-15-037](clase-037.md) | Clasificación climática de Köppen-Geiger | criterios de temperatura y precipitación; grupos y subtipos; aplicación a estaciones chilenas; límites de una clasificación por umbrales | inicial | 75 |
| [MET-15-038](clase-038.md) | Clima desértico costero del norte de Chile | aridez de Atacama; subsidencia y agua fría; amplitud térmica reducida en la costa; lluvias excepcionales | inicial | 75 |
| [MET-15-039](clase-039.md) | Clima altiplánico y de altura | lluvias de verano; amplitud térmica diaria; radiación intensa; salares y evaporación | inicial | 60 |
| [MET-15-040](clase-040.md) | Clima mediterráneo de Chile central | estación seca prolongada; contraste costa, valle y cordillera; variabilidad interanual; agricultura y agua | inicial | 75 |
| [MET-15-041](clase-041.md) | Clima templado lluvioso del sur | lluvias todo el año; realce orográfico; vientos del oeste; bosque valdiviano | inicial | 60 |
| [MET-15-042](clase-042.md) | Climatología regional de la Patagonia | gradiente extremo oeste-este; viento persistente; clima estepario trasandino; escasez de estaciones | intermedio | 75 |
| [MET-15-043](clase-043.md) | Climas austral y polar | Magallanes y península Antártica; clima de tundra y hielo; base Frei; amplitud estacional de la luz | intermedio | 60 |
| [MET-15-044](clase-044.md) | Climas insulares: Rapa Nui y Juan Fernández | influencia oceánica dominante; posición respecto del anticiclón; lluvia y recursos de agua; variabilidad en archipiélagos | intermedio | 60 |
| [MET-15-045](clase-045.md) | Gradientes altitudinales y climas de montaña en los Andes | gradiente térmico vertical; precipitación según altura; sotavento argentino; estaciones de alta cordillera | intermedio | 60 |
| [MET-15-046](clase-046.md) | Zonas climáticas y uso del territorio en Chile | zonificación térmica para edificación; aptitud agrícola y heladas; ecorregiones de Chile; cambios de clasificación según período | intermedio | 60 |
| [MET-15-047](clase-047.md) | Productos grillados para caracterizar climas regionales | CR2MET y ERA5-Land; corrección por altitud; mapas de temperatura y lluvia; evaluación contra estaciones | avanzado | 90 |
| [MET-15-048](clase-048.md) | Caso integrador: transecto climático de la costa a la cordillera | perfil en la región de Coquimbo; estaciones de CEAZA; gradientes de temperatura y lluvia; clasificación justificada | intermedio | 90 |

**Producto integrador del módulo:** Atlas climático comentado de diez localidades chilenas con climogramas, clasificación y factores explicativos.

## Módulo 5 · Climas locales y agua atmosférica

Baja la escala a ciudades, nieblas y demanda evaporativa, donde la superficie transforma de manera decisiva el clima regional.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-15-049](clase-049.md) | Climatología urbana e isla de calor | balance de energía urbano; intensidad de la isla de calor; zonas climáticas locales; desigualdad de áreas verdes en Santiago | intermedio | 75 |
| [MET-15-050](clase-050.md) | Climatología de la niebla costera | camanchaca y estratocúmulo; frecuencia diaria y estacional; colectores estándar de niebla; Alto Patache y Fray Jorge | intermedio | 75 |
| [MET-15-051](clase-051.md) | Estimación de la evaporación potencial | evaporímetro de bandeja; método de Thornthwaite; Penman-Monteith FAO 56; evapotranspiración de referencia en Agromet | intermedio | 90 |
| [MET-15-052](clase-052.md) | Índices de aridez y balance hídrico climático | precipitación menos evapotranspiración; índice de aridez UNEP; balance mensual del suelo; desplazamiento de la frontera árida | intermedio | 75 |
| [MET-15-053](clase-053.md) | Humedales, bofedales y clima local | salares y lagunas altoandinas; efecto oasis; turberas de Magallanes; sensibilidad al balance hídrico | intermedio | 60 |
| [MET-15-054](clase-054.md) | Contaminación, inversión térmica y clima local de los valles | inversión de radiación invernal; ventilación en Santiago, Temuco y Coyhaique; material particulado fino; episodios críticos | intermedio | 75 |
| [MET-15-055](clase-055.md) | Caso integrador: isla de calor en una ciudad intermedia chilena | transecto de sensores móviles; datos sintéticos rotulados; factores de superficie; medidas evaluables de mitigación local | avanzado | 90 |

**Producto integrador del módulo:** Estudio de clima local sobre niebla, ciudad o demanda evaporativa con mediciones rotuladas y método reproducible.

## Módulo 6 · Archivos paleoclimáticos y síntesis

Extiende el registro más allá de los instrumentos y cierra integrando océano, hielo y climas en una comparación de teleconexiones.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-15-056](clase-056.md) | Paleoclimatología y registros indirectos | concepto de proxy; datación y calibración; sedimentos de lagos y fiordos; polen y paleomadrigueras | intermedio | 60 |
| [MET-15-057](clase-057.md) | Anillos de árboles en Chile y los Andes | alerce y ciprés de la cordillera; cofechado de series de anillos; reconstrucción de lluvia y caudales; divergencia e incertidumbre | avanzado | 75 |
| [MET-15-058](clase-058.md) | Núcleos de hielo y reconstrucciones antárticas | isótopos estables; burbujas de aire; señales volcánicas; testigos andinos y antárticos | avanzado | 75 |
| [MET-15-059](clase-059.md) | Síntesis regional del acoplamiento océano-cordillera-clima | cadena causal desde el mar a la cuenca; mapa conceptual por zona; fuentes de evidencia; preguntas sin resolver | avanzado | 90 |
| [MET-15-060](clase-060.md) | Fuentes y calibración de reconstrucciones climáticas chilenas | calibración contra registro instrumental; estadísticos de verificación; repositorio de paleodatos de NOAA; incertidumbre de la reconstrucción | avanzado | 75 |
| [MET-15-061](clase-061.md) | Proyecto integrador: comparación de teleconexiones en océano, hielo y climas | respuesta regional de temperatura del mar, nieve y lluvia; índices del bloque 10 como insumo; composites con significancia; informe con evidencia y límites | avanzado | 180 |

**Producto integrador del módulo:** Informe comparativo de la respuesta regional de océano, criosfera y clima frente a modos de variabilidad.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

