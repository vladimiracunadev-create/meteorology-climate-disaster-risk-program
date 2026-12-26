# Bloque 07 · Humedad, nubes y precipitación

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 06](../bloque-06/README.md) · [Bloque 08 →](../bloque-08/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟢 La atmósfera física | 7 | 71 | 76 | [03](../bloque-03/README.md) |

## 🎯 Resultado de aprendizaje

Interpretar cómo se forman nubes, nieblas y precipitación y distinguir acumulados de intensidades peligrosas.

**Fuera de alcance aquí:** radar y satélite (bloque 12); tormentas severas (bloque 21).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Medidas de humedad y saturación"]
    M2["2 · Evaporación, condensación y nucleación"]
    M3["3 · Crecimiento de gotas y cristales"]
    M4["4 · Nubes y su clasificación"]
    M5["5 · Nieblas, camanchaca y formas de precipitación"]
    M6["6 · Organización de la precipitación y relieve"]
    M7["7 · Medición e intensidades peligrosas"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
    M6 --> M7
```

## Módulo 1 · Medidas de humedad y saturación

Define las variables que cuantifican el vapor y cómo se calculan y miden, punto de partida de toda la microfísica.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-001](clase-001.md) | El agua en el aire: vapor, gota y hielo | Tres fases presentes en la atmósfera; Vapor invisible frente a nube; Intercambios de calor latente; Ideas erróneas sobre aire que retiene agua | inicial | 60 |
| [MET-07-002](clase-002.md) | Presión de vapor y curva de saturación | Presión parcial del vapor; Equilibrio dinámico sobre superficie plana; Dependencia con la temperatura; Saturación sobre hielo y agua | inicial | 60 |
| [MET-07-003](clase-003.md) | Humedad absoluta, específica y razón de mezcla | Densidad de vapor; Masa de vapor por masa de aire; Conservación en ascenso sin condensación; Conversiones entre medidas | inicial | 60 |
| [MET-07-004](clase-004.md) | Humedad relativa y su ciclo diario | Definición respecto de la saturación; Variación con la temperatura; Valores del desierto y la costa; Errores de interpretación | inicial | 60 |
| [MET-07-005](clase-005.md) | Punto de rocío y punto de escarcha | Enfriamiento isobárico; Fórmula de Magnus inversa; Déficit de temperatura; Pronóstico de rocío y heladas | inicial | 60 |
| [MET-07-006](clase-006.md) | Psicrometría e higrómetros de superficie | Termómetros seco y húmedo; Sensores capacitivos; Espejo enfriado; Errores cerca de la saturación | inicial | 60 |
| [MET-07-007](clase-007.md) | Déficit de presión de vapor y demanda evaporativa | Cálculo del déficit; Efecto sobre vegetación; Secado de combustibles; Uso agrícola | inicial | 60 |
| [MET-07-008](clase-008.md) | Agua precipitable y flujo de vapor en la columna | Integración de la humedad específica; Transporte integrado de vapor; Estimación desde GNSS y sondeos; Valores en Chile central | inicial | 60 |
| [MET-07-009](clase-009.md) | Caso integrador: humedad de la costa a la cordillera | Datos sintéticos de un transecto; Cálculo de todas las variables; Comparación de humedad relativa y específica; Interpretación física | inicial | 90 |

**Producto integrador del módulo:** Calculadora verificada de variables de humedad con tabla de conversiones y rangos de validez.

## Módulo 2 · Evaporación, condensación y nucleación

Explica cómo el agua pasa a la atmósfera y cómo nacen gotas y cristales a partir de partículas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-010](clase-010.md) | Evaporación, transpiración y condensación | Balance de moléculas en la interfaz; Control por viento y energía; Transpiración vegetal; Embalses y salares chilenos | intermedio | 60 |
| [MET-07-011](clase-011.md) | Sublimación de nieve y hielo | Paso directo a vapor; Calor latente requerido; Pérdidas en la cordillera árida; Penitentes andinos | intermedio | 60 |
| [MET-07-012](clase-012.md) | Formas de alcanzar la saturación | Enfriamiento por ascenso; Enfriamiento radiativo; Mezcla de masas; Aporte de vapor | intermedio | 60 |
| [MET-07-013](clase-013.md) | Saturación y nucleación | Barrera energética; Nucleación homogénea y heterogénea; Efecto de curvatura de Kelvin; Sobresaturación necesaria | intermedio | 60 |
| [MET-07-014](clase-014.md) | Núcleos de condensación y curvas de Köhler | Efecto de soluto de Raoult; Radio y sobresaturación críticos; Higroscopicidad del aerosol; Sales marinas y sulfatos | intermedio | 60 |
| [MET-07-015](clase-015.md) | Activación de núcleos en una nube naciente | Espectro de activación; Velocidad de ascenso; Concentración de gotas; Contraste entre aire marino y continental | intermedio | 60 |
| [MET-07-016](clase-016.md) | Núcleos de hielo y congelamiento | Gotas sobreenfriadas; Modos de inmersión y contacto; Polvo mineral y bacterias; Multiplicación de hielo | intermedio | 60 |
| [MET-07-017](clase-017.md) | Cámara de nubes y experimentos de condensación seguros | Expansión en una botella; Papel de las partículas añadidas; Control de variables; Registro de resultados | intermedio | 60 |
| [MET-07-018](clase-018.md) | Caso integrador: nacimiento de una nube costera | Aerosoles marinos disponibles; Ascenso y sobresaturación; Número de gotas activadas; Cálculo con supuestos declarados | intermedio | 90 |

**Producto integrador del módulo:** Diagrama cuantitativo de activación de gotas con curvas de Köhler calculadas.

## Módulo 3 · Crecimiento de gotas y cristales

Describe los mecanismos que convierten partículas microscópicas en hidrometeoros capaces de precipitar.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-019](clase-019.md) | Formación de gotas y sus velocidades de caída | Tamaños de nube, llovizna y lluvia; Velocidad terminal; Deformación y ruptura; Por qué una nube no cae de golpe | intermedio | 60 |
| [MET-07-020](clase-020.md) | Supersaturación y crecimiento difusivo | Flujo de vapor hacia la gota; Calor latente liberado; Crecimiento del radio con raíz del tiempo; Estrechamiento del espectro | intermedio | 60 |
| [MET-07-021](clase-021.md) | Colisión y coalescencia de hidrometeoros | Eficiencia de colisión y recolección; Crecimiento continuo; Procesos estocásticos; Lluvia cálida | intermedio | 60 |
| [MET-07-022](clase-022.md) | Microfísica de hielo en nubes mixtas | Coexistencia de hielo y agua; Perfil de fases según temperatura; Agregación y escarchado; Glaciación de la nube | intermedio | 60 |
| [MET-07-023](clase-023.md) | Proceso Bergeron-Findeisen | Diferencia de saturación agua-hielo; Transferencia de vapor; Temperatura de máxima eficiencia; Siembra natural desde cirros | intermedio | 60 |
| [MET-07-024](clase-024.md) | Cristales de hielo y sus hábitos | Placas, columnas y dendritas; Diagrama de Nakaya; Sobresaturación y temperatura; Registro en copos | intermedio | 60 |
| [MET-07-025](clase-025.md) | Formación de graupel por escarchado | Captura de gotas sobreenfriadas; Densidad del graupel; Diferencia con nieve granulada; Papel en la electrificación | intermedio | 60 |
| [MET-07-026](clase-026.md) | Crecimiento del granizo | Embriones de granizo; Crecimiento seco y húmedo; Capas concéntricas; Corrientes ascendentes necesarias | intermedio | 60 |
| [MET-07-027](clase-027.md) | Distribución de tamaños de gota | Espectros medidos; Momentos de la distribución; Distribución gamma; Relación con intensidad y reflectividad | intermedio | 60 |
| [MET-07-028](clase-028.md) | Distribución Marshall-Palmer y su validez | Forma exponencial; Parámetro de pendiente; Desviaciones en llovizna y convección; Ajuste a datos sintéticos | intermedio | 60 |
| [MET-07-029](clase-029.md) | Colisión, ruptura y equilibrio del espectro de lluvia | Ruptura por tamaño; Ruptura por colisión; Espectro en equilibrio; Límite de diámetro de una gota | intermedio | 60 |
| [MET-07-030](clase-030.md) | Parametrización masiva de microfísica | Especies de agua en un esquema; Autoconversión y acreción; Esquemas de uno y dos momentos; Sensibilidad de la lluvia simulada | intermedio | 60 |
| [MET-07-031](clase-031.md) | Caso integrador: de la gotita a la gota de lluvia | Tiempos de crecimiento comparados; Vía cálida y vía fría; Temporal de la zona central como contexto; Límites del modelo | intermedio | 90 |

**Producto integrador del módulo:** Modelo simple de crecimiento de gotas por difusión y colisión con datos sintéticos.

## Módulo 4 · Nubes y su clasificación

Enseña a identificar géneros nubosos y relacionarlos con los movimientos del aire que los generan.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-032](clase-032.md) | Clasificación de nubes del Atlas de la OMM | Diez géneros; Especies y variedades; Pisos bajo, medio y alto; Códigos de observación | intermedio | 60 |
| [MET-07-033](clase-033.md) | Nubes estratiformes | Estratos, nimboestratos y altoestratos; Ascenso lento y extenso; Estratocúmulo del Pacífico suroriental; Precipitación asociada | intermedio | 60 |
| [MET-07-034](clase-034.md) | Nubes convectivas | Etapas de cúmulos; Cumulonimbo y yunque; Base y tope estimados; Señales de tiempo severo | intermedio | 60 |
| [MET-07-035](clase-035.md) | Cirros y nubes altas de hielo | Cirros, cirrostratos y cirrocúmulos; Halos solares y lunares; Avance de un frente; Estelas de aviones | intermedio | 60 |
| [MET-07-036](clase-036.md) | Nubes lenticulares y ondas orográficas | Ascenso en crestas de onda; Nubes rotor; Observación en Patagonia y Andes; Riesgo aeronáutico | intermedio | 60 |
| [MET-07-037](clase-037.md) | Nubes noctilucentes y polares estratosféricas | Altura mesosférica y estratosférica; Condiciones de formación; Visibilidad desde altas latitudes; Clasificación aparte | intermedio | 60 |
| [MET-07-038](clase-038.md) | Fenómenos ópticos asociados a nubes y gotas | Arcoíris primario y secundario; Halos y parhelios; Coronas e iridiscencia; Gloria en la camanchaca | intermedio | 60 |
| [MET-07-039](clase-039.md) | Validación de catálogos nubosos | Acuerdo entre observadores; Matriz de confusión; Casos ambiguos; Metadatos de cada fotografía | intermedio | 60 |
| [MET-07-040](clase-040.md) | Caso integrador: catálogo de nubes y lluvias de una localidad | Registro fotográfico fechado; Clasificación y justificación; Relación con la precipitación observada; Privacidad y derechos de imagen | intermedio | 120 |

**Producto integrador del módulo:** Catálogo fotográfico propio de nubes clasificadas según el Atlas de la OMM y verificado.

## Módulo 5 · Nieblas, camanchaca y formas de precipitación

Recorre las nubes a ras de suelo y los distintos tipos de precipitación presentes en Chile.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-041](clase-041.md) | Niebla y neblina | Visibilidad bajo un kilómetro; Mecanismos de formación; Códigos de observación; Impacto en transporte | intermedio | 60 |
| [MET-07-042](clase-042.md) | Niebla de radiación e inversión | Noches despejadas y húmedas; Valles centrales; Disipación matinal; Cierre de aeródromos y carreteras | intermedio | 60 |
| [MET-07-043](clase-043.md) | Niebla de advección costera | Aire húmedo sobre agua fría; Corriente de Humboldt; Persistencia en bahías; Diferencia con estratos bajos | intermedio | 60 |
| [MET-07-044](clase-044.md) | Camanchaca: formación y observación | Estratocúmulo interceptado por el relieve; Altura de la base; Oasis de niebla; Estacionalidad en el norte | intermedio | 60 |
| [MET-07-045](clase-045.md) | Atrapanieblas y captación de agua de niebla | Mallas colectoras; Experiencias de Chungungo y Peña Blanca; Rendimiento por metro cuadrado; Limitaciones operativas | intermedio | 60 |
| [MET-07-046](clase-046.md) | Lluvia: características e intensidades | Tamaño de gotas; Lluvia ligera, moderada y fuerte; Duración y continuidad; Claves de observación | intermedio | 60 |
| [MET-07-047](clase-047.md) | Llovizna y chubascos | Gotas finas de estratos; Chubascos convectivos; Diferencias de inicio y término; Claves METAR | intermedio | 60 |
| [MET-07-048](clase-048.md) | Nieve y aguanieve | Isoterma cero y cota de nieve; Fusión parcial; Nieve húmeda y seca; Nevadas en zonas bajas | intermedio | 60 |
| [MET-07-049](clase-049.md) | Lluvia engelante y hielo en superficie | Capa cálida sobre capa fría; Gotas en sobreenfriamiento; Escarcha y cencellada; Riesgo en caminos cordilleranos y aeronaves | intermedio | 60 |
| [MET-07-050](clase-050.md) | Depósitos a ras de suelo: rocío, escarcha y cencellada | Formación nocturna; Diferencia con la helada agronómica; Medición del mojado foliar; Aporte hídrico en el semiárido | intermedio | 60 |
| [MET-07-051](clase-051.md) | Caso integrador: qué cae y por qué en tres localidades | Perfiles térmicos sintéticos; Determinación del tipo de precipitación; Cota de nieve cordillerana; Mensaje claro para usuarios | intermedio | 90 |

**Producto integrador del módulo:** Ficha comparativa de tipos de niebla y precipitación con ejemplos chilenos y su observación.

## Módulo 6 · Organización de la precipitación y relieve

Analiza cómo se estructura espacialmente la lluvia y cómo los Andes la intensifican o bloquean.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-052](clase-052.md) | Precipitación convectiva y estratiforme comparada | Velocidades verticales; Perfiles de crecimiento; Extensión y duración; Banda brillante como señal | avanzado | 60 |
| [MET-07-053](clase-053.md) | Procesos orográficos en la precipitación | Ascenso forzado; Sombra de lluvia; Siembra de nubes bajas por altas; Gradiente pluviométrico andino | avanzado | 60 |
| [MET-07-054](clase-054.md) | Precipitación cálida sobre los Andes | Isoterma cero elevada; Área aportante mayor; Caso de mayo de 1993 en la quebrada de Macul; Vínculo con aluviones | avanzado | 60 |
| [MET-07-055](clase-055.md) | Bandas de precipitación | Bandas frontales; Celdas embebidas; Desplazamiento y estacionamiento; Acumulados locales muy distintos | avanzado | 60 |
| [MET-07-056](clase-056.md) | Eficiencia de precipitación de un sistema | Flujo de vapor entrante; Fracción que precipita; Factores microfísicos y dinámicos; Estimación con balance | avanzado | 60 |
| [MET-07-057](clase-057.md) | Siembra de nubes y modificación del tiempo | Yoduro de plata; Condiciones necesarias; Evidencia y evaluación estadística; Experiencias chilenas y límites | avanzado | 60 |
| [MET-07-058](clase-058.md) | Ríos atmosféricos como fuente de lluvia orográfica | Banda estrecha de vapor; Transporte integrado; Escala de categorías; Efecto del bloqueo andino sobre el flujo | avanzado | 60 |
| [MET-07-059](clase-059.md) | Precipitación estival en el altiplano | Aporte de humedad amazónica; Convección vespertina; Invierno boliviano; Crecidas en quebradas del norte | avanzado | 60 |
| [MET-07-060](clase-060.md) | Caso integrador: un temporal cálido en la cordillera central | Acumulados por altitud; Área que recibe lluvia en vez de nieve; Eficiencia estimada; Datos sintéticos rotulados | avanzado | 90 |

**Producto integrador del módulo:** Análisis de un evento sintético de lluvia orográfica con eficiencia de precipitación estimada.

## Módulo 7 · Medición e intensidades peligrosas

Cierra con la medición de la precipitación y la distinción entre acumular mucho y llover demasiado rápido.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-07-061](clase-061.md) | Pluviómetros y su instalación | Pluviómetro manual, de balancín y de pesada; Exposición y obstáculos; Lectura de las 24 horas; Precipitación sólida | avanzado | 60 |
| [MET-07-062](clase-062.md) | Corrección de subcaptura de pluviómetros | Efecto del viento; Mojado y evaporación; Pantallas protectoras; Funciones de transferencia de la OMM | avanzado | 60 |
| [MET-07-063](clase-063.md) | Medición de gotas con disdrómetros | Disdrómetros ópticos y de impacto; Tamaño y velocidad; Clasificación de hidrometeoros; Fuentes de error | avanzado | 60 |
| [MET-07-064](clase-064.md) | Equivalente en agua de la nieve | Densidad de la nieve; Tubos y almohadas de nieve; Rutas de nieve de la DGA; Aporte al deshielo | avanzado | 60 |
| [MET-07-065](clase-065.md) | Intensidad frente a acumulación | Milímetros por hora; Ventanas de duración; Construcción de hietogramas; Mismo total con distinto peligro | avanzado | 60 |
| [MET-07-066](clase-066.md) | Identificación de precipitación extrema | Percentiles y umbrales locales; Récords con metadatos; Aluvión de Atacama 2015 como caso; Relatividad según la climatología | avanzado | 60 |
| [MET-07-067](clase-067.md) | Variabilidad espacial y redes insuficientes | Representatividad de un punto; Polígonos de Thiessen; Trazado de isoyetas; Vacíos de observación en la cordillera | avanzado | 60 |
| [MET-07-068](clase-068.md) | Estimación de precipitación combinando fuentes | Pluviómetros y productos grillados; Sesgo en montaña; Productos satelitales IMERG y PERSIANN; Comparación punto a área | avanzado | 60 |
| [MET-07-069](clase-069.md) | Precipitación máxima y diseño de obras | Máximos anuales de 24 horas; Precipitación máxima probable; Uso en el Manual de Carreteras; Advertencias sobre extrapolar | avanzado | 60 |
| [MET-07-070](clase-070.md) | Proyecto de microfísica con datos sintéticos | Espectros de gotas generados; Cálculo de intensidad; Comparación con Marshall-Palmer; Informe reproducible | avanzado | 90 |
| [MET-07-071](clase-071.md) | Caso integrador: reconstruir una precipitación peligrosa | Datos de pluviómetros y nieve sintéticos; Correcciones aplicadas; Intensidad y acumulado por subcuenca; Comunicación sin suplantar avisos oficiales | avanzado | 120 |

**Producto integrador del módulo:** Informe de un evento extremo sintético que separa intensidad, duración y acumulado con correcciones de medición.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

