# Bloque 04 · Radiación y balance de energía

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 03](../bloque-03/README.md) · [Bloque 05 →](../bloque-05/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🔵 Bases científicas | 6 | 55 | 58 | [02](../bloque-02/README.md), [03](../bloque-03/README.md) |

## 🎯 Resultado de aprendizaje

Cuantificar cómo la radiación solar y terrestre calienta y enfría la Tierra y por qué existe el efecto invernadero.

**Fuera de alcance aquí:** cambio climático global y escenarios (bloque 19).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Ondas, fotones y cuerpos que emiten"]
    M2["2 · Geometría solar, insolación y albedo"]
    M3["3 · Interacción de la radiación con la atmósfera"]
    M4["4 · Transferencia radiativa e invernadero"]
    M5["5 · Balances de energía en superficie y planeta"]
    M6["6 · Ultravioleta, medición y energía solar"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Ondas, fotones y cuerpos que emiten

Parte de los modos de transferencia de calor y las leyes del cuerpo negro, fundamento de todo cálculo radiativo.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-04-001](clase-001.md) | Conducción, convección y radiación como vías de calor | Ley de Fourier; Transporte por movimiento del aire; Radiación sin medio material; Ejemplos a distintas horas del día | inicial | 60 |
| [MET-04-002](clase-002.md) | Espectro electromagnético y magnitudes radiométricas | Longitud de onda y frecuencia; Irradiancia y radiancia; Ángulo sólido; Unidades en vatios por metro cuadrado | inicial | 60 |
| [MET-04-003](clase-003.md) | Cuerpo negro y ley de Planck | Radiador ideal; Función de Planck; Emisión espectral y temperatura; Emisividad de superficies reales | inicial | 60 |
| [MET-04-004](clase-004.md) | Ley de Wien y color de las fuentes | Máximo de emisión; Sol frente a superficie terrestre; Onda corta y onda larga; Termografía infrarroja | inicial | 60 |
| [MET-04-005](clase-005.md) | Ley de Stefan-Boltzmann y sus aplicaciones | Emisión integrada; Temperatura efectiva; Enfriamiento de superficies en noches despejadas; Sensibilidad a la temperatura | inicial | 60 |
| [MET-04-006](clase-006.md) | Ley de Kirchhoff y propiedades de los materiales | Absortividad, reflectividad y transmisividad; Equilibrio termodinámico local; Selectividad espectral; Cuerpo gris | inicial | 60 |
| [MET-04-007](clase-007.md) | Radiación solar y radiación terrestre comparadas | Bandas espectrales de cada una; Separación casi total de espectros; Ventana atmosférica; Fuentes y sumideros de energía | inicial | 60 |
| [MET-04-008](clase-008.md) | Emisividad del cielo y radiación de onda larga descendente | Cielo como emisor efectivo; Fórmulas de Brutsaert y Swinbank; Efecto de la cubierta nubosa; Temperatura radiativa del cielo | inicial | 60 |
| [MET-04-009](clase-009.md) | Caso integrador: heladas radiativas en los valles centrales | Noche despejada y sin viento; Pérdida neta de onda larga; Papel de nubes y humedad; Cálculo con temperaturas sintéticas | inicial | 90 |

**Producto integrador del módulo:** Gráfico reproducible de curvas de Planck del Sol y la Tierra con sus máximos explicados.

## Módulo 2 · Geometría solar, insolación y albedo

Determina cuánta energía llega y cuánta se refleja según astronomía, latitud, relieve y superficie.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-04-010](clase-010.md) | Constante solar y distancia Tierra-Sol | Irradiancia solar total; Ley del inverso del cuadrado; Variación orbital anual; Ciclo solar de once años | inicial | 60 |
| [MET-04-011](clase-011.md) | Ángulo cenital e irradiancia sobre una superficie | Ley del coseno; Declinación solar; Ángulo horario; Masa óptica relativa | inicial | 60 |
| [MET-04-012](clase-012.md) | Insolación diaria según latitud y estación | Integración desde el orto al ocaso; Duración del día; Contraste entre Arica y Magallanes; Máximo de verano austral | inicial | 60 |
| [MET-04-013](clase-013.md) | Radiación sobre laderas y terreno complejo | Orientación norte y sur; Pendiente y sombra orográfica; Efecto sobre nieve y combustibles; Horizonte cordillerano | inicial | 60 |
| [MET-04-014](clase-014.md) | Albedo de superficies chilenas | Nieve fresca y glaciar sucio; Desierto, bosque y océano; Albedo urbano; Retroalimentación por pérdida de nieve | inicial | 60 |
| [MET-04-015](clase-015.md) | Movimientos orbitales y ciclos de Milankovitch | Excentricidad y oblicuidad; Precesión de los equinoccios; Cambio en la distribución de insolación; Escalas de decenas de miles de años | inicial | 60 |
| [MET-04-016](clase-016.md) | Cálculo programado de la posición solar y la insolación | Algoritmo de declinación; Ecuación del tiempo; Irradiancia horaria sin atmósfera; Verificación con casos conocidos | inicial | 60 |
| [MET-04-017](clase-017.md) | Caso integrador: nieve en laderas de solana y umbría | Comparación de energía recibida; Efecto del albedo al envejecer la nieve; Consecuencias para el deshielo; Límites de una estimación simple | inicial | 90 |

**Producto integrador del módulo:** Estimación de insolación diaria para dos latitudes chilenas en solsticios y equinoccios.

## Módulo 3 · Interacción de la radiación con la atmósfera

Explica cómo gases, moléculas y partículas absorben, dispersan y atenúan la radiación en su trayecto.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-04-018](clase-018.md) | Absorción y emisión por gases | Transiciones vibracionales y rotacionales; Líneas y bandas de absorción; Vapor de agua, CO2 y ozono; Ensanchamiento por presión | intermedio | 60 |
| [MET-04-019](clase-019.md) | Dispersión de Rayleigh | Dependencia con la longitud de onda; Color del cielo y atardeceres; Polarización de la luz difusa; Parámetro de tamaño | intermedio | 60 |
| [MET-04-020](clase-020.md) | Dispersión de Mie y óptica de partículas | Partículas comparables a la longitud de onda; Dispersión frontal; Visibilidad reducida; Humo de incendios sobre Santiago | intermedio | 60 |
| [MET-04-021](clase-021.md) | Ley de Beer-Lambert en la atmósfera | Coeficiente de extinción; Transmitancia del trayecto; Trayectoria inclinada; Gráfico de Langley | intermedio | 60 |
| [MET-04-022](clase-022.md) | Espesor óptico y perfil de absorción | Profundidad óptica vertical; Nivel de máxima deposición; Capas de Chapman; Aerosoles medidos con fotómetros solares | intermedio | 60 |
| [MET-04-023](clase-023.md) | Flujos radiativos espectrales | Irradiancia por banda; Espectro en superficie y en el tope; Modelos línea a línea y de bandas; Lectura de un espectro solar | intermedio | 60 |
| [MET-04-024](clase-024.md) | Atenuación en cielo despejado: modelos de transmitancia | Transmitancia por Rayleigh, ozono y vapor; Índice de claridad; Componente directa y difusa; Error de un modelo simplificado | intermedio | 60 |
| [MET-04-025](clase-025.md) | Radiación difusa y dispersión múltiple | Albedo de dispersión simple; Factor de asimetría; Dispersiones sucesivas; Reflexión entre suelo nevado y nubes | intermedio | 60 |
| [MET-04-026](clase-026.md) | Caso integrador: cuánto atenúa el humo de un incendio | Espesor óptico antes y durante el humo; Reducción de irradiancia en superficie; Efecto sobre la temperatura diurna; Datos sintéticos rotulados | intermedio | 90 |

**Producto integrador del módulo:** Análisis de atenuación por Beer-Lambert con ajuste de espesor óptico a datos sintéticos.

## Módulo 4 · Transferencia radiativa e invernadero

Resuelve la propagación vertical de flujos para explicar físicamente el efecto invernadero y el forzamiento.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-04-027](clase-027.md) | Ecuación de transferencia de Schwarzschild | Emisión y absorción simultáneas; Función fuente; Solución formal; Peso de cada capa en la emisión | avanzado | 60 |
| [MET-04-028](clase-028.md) | Aproximación de dos flujos | Flujos ascendente y descendente; Factor de difusividad; Condiciones de borde; Perfil de equilibrio radiativo | avanzado | 60 |
| [MET-04-029](clase-029.md) | Modelos de capas del efecto invernadero | Planeta sin atmósfera; Una capa absorbente; Varias capas; Temperatura de superficie resultante | avanzado | 60 |
| [MET-04-030](clase-030.md) | Efecto invernadero físico | Altura efectiva de emisión; Papel del gradiente térmico; Por qué la analogía del invernadero falla; Saturación de bandas y alas | avanzado | 60 |
| [MET-04-031](clase-031.md) | Forzamiento radiativo | Cambio de flujo en la tropopausa; Aproximación logarítmica del CO2; Ajuste estratosférico; Forzantes positivos y negativos | avanzado | 60 |
| [MET-04-032](clase-032.md) | Tasas de calentamiento y enfriamiento radiativo | Divergencia del flujo neto; Calentamiento por ozono; Enfriamiento infrarrojo troposférico; Equilibrio radiativo-convectivo | avanzado | 60 |
| [MET-04-033](clase-033.md) | Funciones de peso y emisión hacia el espacio | Contribución de cada nivel; Radiancia saliente espectral; Niveles sensibles por canal; Puente hacia el sondeo satelital | avanzado | 60 |
| [MET-04-034](clase-034.md) | Retroalimentaciones radiativas elementales | Respuesta de Planck; Vapor de agua y gradiente térmico; Albedo superficial; Parámetro de sensibilidad | avanzado | 60 |
| [MET-04-035](clase-035.md) | Caso integrador: atmósfera seca de Atacama y enfriamiento nocturno | Poco vapor de agua y cielo transparente; Gran amplitud térmica diaria; Simulación con el modelo de capas; Razones de la astronomía en el norte | avanzado | 90 |

**Producto integrador del módulo:** Modelo de capas y de dos flujos programado, con sensibilidad a la opacidad infrarroja.

## Módulo 5 · Balances de energía en superficie y planeta

Integra los flujos en balances de superficie y globales, incluyendo calor sensible y latente, nubes y aerosoles.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-04-036](clase-036.md) | Balance de energía planetario | Entradas y salidas en el tope; Temperatura de equilibrio; Presupuesto global medio; Desequilibrio energético medido | avanzado | 60 |
| [MET-04-037](clase-037.md) | Transporte de energía entre ecuador y polos | Exceso tropical y déficit polar; Flujo meridional requerido; Atmósfera y océano como transportadores; Enlace con la circulación general | avanzado | 60 |
| [MET-04-038](clase-038.md) | Radiación neta y su ciclo diario | Cuatro componentes de flujo; Signo diurno y nocturno; Efecto de la nubosidad; Desfase con la temperatura | avanzado | 60 |
| [MET-04-039](clase-039.md) | Calor sensible, latente y flujo hacia el suelo | Cierre del balance de superficie; Razón de Bowen; Contraste entre desierto y campo regado; Residuo por error de medición | avanzado | 60 |
| [MET-04-040](clase-040.md) | Evaporación desde el balance de energía | Método de Priestley-Taylor; Ecuación de Penman-Monteith; Evapotranspiración de referencia FAO; Uso en riego en Chile | avanzado | 60 |
| [MET-04-041](clase-041.md) | Nubes en el balance radiativo | Efecto de albedo; Efecto invernadero nuboso; Nubes altas y bajas; Estratocúmulos del Pacífico suroriental | avanzado | 60 |
| [MET-04-042](clase-042.md) | Aerosoles y su efecto sobre la radiación | Efecto directo; Carbono negro y sulfatos; Efectos indirectos vía nubes; Depósito de hollín sobre nieve andina | avanzado | 60 |
| [MET-04-043](clase-043.md) | Almacenamiento de calor en suelo, agua y ciudades | Capacidad térmica volumétrica; Onda térmica en el subsuelo; Inercia del océano costero; Materiales urbanos | avanzado | 60 |
| [MET-04-044](clase-044.md) | Flujos turbulentos estimados con fórmulas aerodinámicas | Coeficientes de transferencia; Dependencia con el viento; Diferencia de temperatura y humedad; Incertidumbre frente a covarianza de torbellinos | avanzado | 60 |
| [MET-04-045](clase-045.md) | Observación del balance desde estaciones y satélites | Torres de flujo; Misión CERES; Estimación de albedo y radiación desde órbita; Cierre global con sus errores | avanzado | 60 |
| [MET-04-046](clase-046.md) | Caso integrador: balance de energía de un glaciar andino | Onda corta y albedo del hielo; Flujos turbulentos sobre hielo; Energía disponible para fusión; Comparación de día claro y nublado | avanzado | 90 |

**Producto integrador del módulo:** Balance energético diario de una superficie chilena con cierre y residuo discutidos.

## Módulo 6 · Ultravioleta, medición y energía solar

Lleva la teoría a instrumentos, protección de la salud y aprovechamiento energético en Chile.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-04-047](clase-047.md) | Ozono y filtrado de la radiación ultravioleta | Bandas UV-A, UV-B y UV-C; Absorción por ozono; Columna total en unidades Dobson; Agujero antártico y Magallanes | avanzado | 60 |
| [MET-04-048](clase-048.md) | Índice UV y protección de la población | Cálculo del índice UV; Escala de la OMS; Aumento con la altitud; Difusión de la DMC | avanzado | 60 |
| [MET-04-049](clase-049.md) | Medición de radiación con radiómetros | Piranómetro y pirheliómetro; Pirgeómetro y radiómetro neto; Clases ISO 9060; Calibración, limpieza y nivelación | avanzado | 60 |
| [MET-04-050](clase-050.md) | Control de calidad de series de radiación | Límites físicos posibles; Irradiancia extraterrestre como referencia; Detección de sombras y suciedad; Red de estaciones con radiación en Chile | avanzado | 60 |
| [MET-04-051](clase-051.md) | Radiación solar extrema en el desierto de Atacama | Irradiancia global, directa y difusa; Explorador Solar del Ministerio de Energía; Fotovoltaica y concentración solar; Pérdidas por polvo y camanchaca | avanzado | 60 |
| [MET-04-052](clase-052.md) | Efectos biológicos de la radiación ultravioleta y fotoprotección | Eritema y cáncer de piel; Fototipos de piel; Medidas de protección en faenas; Ley 20.096 sobre capa de ozono | avanzado | 60 |
| [MET-04-053](clase-053.md) | Radiación sobre un panel inclinado | Transposición de componentes; Inclinación y orientación óptimas; Seguimiento solar; Efecto de la temperatura en el panel | avanzado | 60 |
| [MET-04-054](clase-054.md) | Variabilidad y año meteorológico típico del recurso solar | Variabilidad interanual; Rampas por nubosidad; Año típico de referencia; Percentiles de producción | avanzado | 60 |
| [MET-04-055](clase-055.md) | Caso integrador: evaluar un sitio solar y su exposición UV | Estimación de recurso mensual; Riesgo UV para trabajadores en terreno; Incertidumbre de la medición; Recomendaciones según normativa laboral vigente | avanzado | 120 |

**Producto integrador del módulo:** Informe de recurso solar y radiación ultravioleta de una localidad nortina con protocolo de medición.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

