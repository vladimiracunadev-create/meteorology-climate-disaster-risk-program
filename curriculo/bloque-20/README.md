# Bloque 20 · Meteorología aplicada a sectores

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 19](../bloque-19/README.md) · [Bloque 21 →](../bloque-21/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🟠 Predecir y aplicar | 6 | 61 | 80 | [14](../bloque-14/README.md), [16](../bloque-16/README.md), [17](../bloque-17/README.md) |

## 🎯 Resultado de aprendizaje

Aplicar la meteorología a decisiones sectoriales concretas con datos, límites y responsabilidades claras.

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Decisiones sectoriales y servicios climáticos"]
    M2["2 · Meteorología aeronáutica"]
    M3["3 · Mar, puertos y transporte terrestre"]
    M4["4 · Agrometeorología"]
    M5["5 · Energía"]
    M6["6 · Salud, industria, finanzas y montaña"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
```

## Módulo 1 · Decisiones sectoriales y servicios climáticos

Establece cómo una variable meteorológica se transforma en decisión, con umbrales y responsabilidades, antes de entrar a cada sector.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-20-001](clase-001.md) | De la variable meteorológica a la decisión | Cadena de valor de la información; Umbrales operativos del usuario; Horizonte de anticipación útil; Quién decide y quién informa | inicial | 60 |
| [MET-20-002](clase-002.md) | Modelo costo-pérdida para actuar con probabilidades | Razón entre costo y pérdida; Tabla de contingencia de decisiones; Valor económico relativo; Aversión al riesgo del usuario | inicial | 75 |
| [MET-20-003](clase-003.md) | Selección de datos y productos según el uso | Observaciones de Agromet y DMC; Pronóstico determinista y por conjuntos; Representatividad del punto; Latencia y disponibilidad | inicial | 75 |
| [MET-20-004](clase-004.md) | Índices derivados hechos a la medida del usuario | Días sobre umbral; Índices combinados de viento y lluvia; Climatología de excedencias; Traducción a impacto operativo | inicial | 75 |
| [MET-20-005](clase-005.md) | Marco Mundial para los Servicios Climáticos | Pilares del MMSC; Coproducción con usuarios; Áreas prioritarias de la OMM; Servicios climáticos en Chile | inicial | 60 |
| [MET-20-006](clase-006.md) | Predicción estacional al servicio de sectores | Probabilidades por terciles; Boletines estacionales de la DMC; Destreza según región y estación; Decisiones que admiten anticipación estacional | inicial | 75 |
| [MET-20-007](clase-007.md) | Responsabilidad y límites del asesor sectorial | Alcance de una recomendación; Declaración de incertidumbre; Servicios oficiales y privados; Registro de lo comunicado | inicial | 60 |
| [MET-20-008](clase-008.md) | Diseño de productos con usuarios | Entrevistas de necesidades; Prototipo de boletín sectorial; Lenguaje propio del rubro; Evaluación de uso real | inicial | 75 |
| [MET-20-009](clase-009.md) | Caso integrador: decidir con pronóstico en una faena chilena | Definición de umbrales de suspensión; Análisis costo-pérdida; Ficha de fuentes oficiales; Protocolo ante datos ausentes | inicial | 120 |

**Producto integrador del módulo:** Matriz de decisión de un usuario sectorial con variables, umbrales, fuentes y responsables.

## Módulo 2 · Meteorología aeronáutica

Cubre códigos y peligros para el vuelo, un sector normado internacionalmente que ejercita la lectura rigurosa de mensajes.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-20-010](clase-010.md) | Marco OACI y servicios aeronáuticos en Chile | Anexo 3 de OACI; Rol de la DMC en aeródromos; Reglamentación de la DGAC; Centro de avisos de vigilancia | intermedio | 60 |
| [MET-20-011](clase-011.md) | Decodificación de METAR y SPECI | Grupos de viento y visibilidad; Fenómenos y nubosidad; QNH y punto de rocío; Criterios de emisión de SPECI | intermedio | 90 |
| [MET-20-012](clase-012.md) | Lectura de pronósticos TAF | Período de validez; Grupos BECMG y TEMPO; Probabilidades PROB30 y PROB40; Enmiendas del pronóstico | intermedio | 75 |
| [MET-20-013](clase-013.md) | SIGMET, AIRMET y cartas de tiempo significativo | Fenómenos que activan SIGMET; Regiones de información de vuelo; Cartas SIGWX; Niveles de vuelo | intermedio | 75 |
| [MET-20-014](clase-014.md) | Vientos en altura y altimetría en la planificación de vuelo | Cartas de viento en altura; Altitud de densidad; Ajuste altimétrico QNH y QFE; Consumo de combustible | intermedio | 75 |
| [MET-20-015](clase-015.md) | Engelamiento en aeronaves | Agua subfundida en nubes; Hielo claro, escarcha y mixto; Rango térmico crítico; Diagnóstico con radiosondeos | intermedio | 75 |
| [MET-20-016](clase-016.md) | Turbulencia y ondas de montaña andinas | Turbulencia en aire claro; Ondas orográficas y rotores; Índice de disipación turbulenta; Cruce de la cordillera | intermedio | 90 |
| [MET-20-017](clase-017.md) | Tormentas convectivas como peligro aeronáutico | Radar meteorológico a bordo; Granizo y rayos en vuelo; Reventones en final de pista; Reportes PIREP de pilotos | intermedio | 60 |
| [MET-20-018](clase-018.md) | Cizalladura, niebla y mínimos de operación | Cizalladura en aproximación; Niebla en Santiago y Puerto Montt; Alcance visual en pista; Sistemas LLWAS | intermedio | 75 |
| [MET-20-019](clase-019.md) | Ceniza volcánica en las rutas aéreas | Daño en turbinas; Centro VAAC Buenos Aires; Mensajes SIGMET de ceniza; Cierre aéreo por el Puyehue 2011 | intermedio | 75 |
| [MET-20-020](clase-020.md) | Caso integrador: briefing para cruzar los Andes | Ruta Santiago a Mendoza; Análisis de METAR y TAF; Evaluación de turbulencia y hielo; Decisión reservada al piloto | avanzado | 120 |

**Producto integrador del módulo:** Briefing meteorológico didáctico para una ruta chilena a partir de mensajes reales archivados.

## Módulo 3 · Mar, puertos y transporte terrestre

Aborda la movilidad por mar y carretera, donde viento, oleaje, visibilidad y nieve determinan restricciones de operación.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-20-021](clase-021.md) | Servicios meteorológicos marítimos en Chile | Servicio Meteorológico de la Armada; Atribuciones de DIRECTEMAR; Sistema mundial SMSSM; Boletines para aguas jurisdiccionales | intermedio | 60 |
| [MET-20-022](clase-022.md) | Oleaje operacional para la navegación | Altura significativa y período; Mar de viento y mar de fondo; Modelo WaveWatch III; Escala Douglas | intermedio | 75 |
| [MET-20-023](clase-023.md) | Viento marino y avisos a navegantes | Escala Beaufort; Avisos de temporal y mal tiempo; Surgencia costera y brisas; Canales australes | intermedio | 75 |
| [MET-20-024](clase-024.md) | Planificación de rutas marítimas y búsqueda y rescate | Ruteo meteorológico de naves; Deriva de objetos por viento y corriente; Temperatura del agua e hipotermia; Servicio de búsqueda y salvamento marítimo | intermedio | 75 |
| [MET-20-025](clase-025.md) | Operación portuaria ante marejadas | Cierre de puerto y capitanías; Agitación en dársenas; Amarras y ventanas de maniobra; Pérdidas por días cerrados en Valparaíso | intermedio | 75 |
| [MET-20-026](clase-026.md) | Pesca artesanal y acuicultura | Restricciones de zarpe; Temporales en Chiloé y Aysén; Floraciones algales y condiciones oceánicas; Canales de aviso a caletas | intermedio | 60 |
| [MET-20-027](clase-027.md) | Vialidad invernal y pasos fronterizos | Paso Los Libertadores; Hielo en la calzada y temperatura de superficie; Estaciones de meteorología vial; Criterios de cierre de Vialidad | intermedio | 90 |
| [MET-20-028](clase-028.md) | Transporte urbano y ferroviario bajo lluvia y calor | Anegamiento de pasos bajo nivel; Visibilidad y distancia de frenado; Dilatación de rieles; Planes de invierno del MOP | intermedio | 60 |
| [MET-20-029](clase-029.md) | Caso integrador: corredor bioceánico en invierno | Pronóstico de nevada en ruta; Umbrales de cierre preventivo; Coordinación con autoridades fronterizas; Mensaje a transportistas | intermedio | 120 |

**Producto integrador del módulo:** Plan de criterios meteorológicos para un corredor marítimo o vial de Chile.

## Módulo 4 · Agrometeorología

Relaciona clima y cultivo mediante índices cuantitativos, desde el desarrollo fenológico hasta el riego y la protección contra heladas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-20-030](clase-030.md) | Redes agrometeorológicas y el INIA | Red Agromet de INIA; Red de la Fundación para el Desarrollo Frutícola; Variables a dos metros; Control de calidad en predios | intermedio | 60 |
| [MET-20-031](clase-031.md) | Grados-día y acumulación térmica | Temperatura base por especie; Método del triángulo; Horas frío y porciones de frío; Predicción de cosecha | intermedio | 75 |
| [MET-20-032](clase-032.md) | Fenología y ventanas sensibles | Escala BBCH; Floración de frutales; Lluvias en cerezos; Vendimia y olas de calor | intermedio | 60 |
| [MET-20-033](clase-033.md) | Evapotranspiración de referencia para cultivos | Ecuación FAO Penman-Monteith; Radiación neta y déficit de vapor; Método de Hargreaves; Coeficiente de cultivo Kc | intermedio | 90 |
| [MET-20-034](clase-034.md) | Programación del riego | Balance hídrico del suelo radicular; Agua fácilmente aprovechable; Lámina y frecuencia de riego; Riego deficitario en sequía | intermedio | 90 |
| [MET-20-035](clase-035.md) | Sensores de suelo y teledetección para el manejo hídrico | Sondas de capacitancia; Índice NDVI satelital; Déficit hídrico por imágenes térmicas; Validación en terreno | intermedio | 75 |
| [MET-20-036](clase-036.md) | Heladas en el predio y su control | Helada radiativa y advectiva; Punto de rocío como predictor; Ventiladores, aspersión y calefactores; Temperaturas críticas por estado fenológico | intermedio | 90 |
| [MET-20-037](clase-037.md) | Calor, granizo y lluvia como daños a la producción | Golpe de sol en frutales; Mallas antigranizo; Partidura de fruto; Estrés calórico en ganado | intermedio | 75 |
| [MET-20-038](clase-038.md) | Plagas, enfermedades y seguro agrícola | Modelos de riesgo de tizón; Horas de mojado foliar; Seguro agrícola con subsidio de Agroseguros; Registro de daños | intermedio | 60 |
| [MET-20-039](clase-039.md) | Proyecto de agrometeorología para un valle chileno | Serie de estación Agromet; Cálculo de grados-día y ETo; Alarma didáctica de heladas; Recomendación con incertidumbre | avanzado | 120 |

**Producto integrador del módulo:** Plan agrometeorológico estacional de un predio con grados-día, riego y heladas.

## Módulo 5 · Energía

Trata la generación y la demanda eléctrica, que dependen del recurso atmosférico y exigen estadística y pronóstico.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-20-040](clase-040.md) | Potencial eólico a partir del viento | Densidad de potencia del viento; Distribución de Weibull; Perfil vertical y rugosidad; Curva de potencia y límite de Betz | avanzado | 90 |
| [MET-20-041](clase-041.md) | Recurso solar en el desierto de Atacama | Irradiancia global, directa y difusa; Explorador Solar de Chile; Ensuciamiento de paneles; Altitud y cielos despejados | avanzado | 75 |
| [MET-20-042](clase-042.md) | Pronóstico de generación renovable | Nowcasting de nubes por satélite; Modelos numéricos a día siguiente; Rampas de potencia; Coordinador Eléctrico Nacional | avanzado | 90 |
| [MET-20-043](clase-043.md) | Transmisión, almacenamiento y eventos extremos en la red | Vientos fuertes sobre líneas; Caída de árboles y apagones de agosto 2024; Almacenamiento con baterías; Sequía solar y eólica | avanzado | 75 |
| [MET-20-044](clase-044.md) | Hidroelectricidad y disponibilidad de agua | Pronóstico de deshielo; Centrales de pasada y embalses; Probabilidad de excedencia; Impacto de la megasequía | avanzado | 75 |
| [MET-20-045](clase-045.md) | Demanda eléctrica y temperatura | Grados-día de calefacción y refrigeración; Regresión de demanda; Máximos en olas de calor; Temperatura y capacidad de líneas | avanzado | 75 |
| [MET-20-046](clase-046.md) | Proyecto de energía eólica y solar en Chile | Datos de exploradores de energía; Factor de planta estimado; Complementariedad temporal; Informe de supuestos y límites | avanzado | 120 |

**Producto integrador del módulo:** Estudio de complementariedad eólica, solar e hídrica con pronóstico de demanda.

## Módulo 6 · Salud, industria, finanzas y montaña

Completa los sectores donde la exposición humana y económica es central, y cierra integrando la comunicación sectorial.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-20-047](clase-047.md) | Calor y frío como señales para el sector salud | Curva temperatura-mortalidad; Exceso de mortalidad; Campaña de invierno del MINSAL; Anticipación para servicios de urgencia | avanzado | 75 |
| [MET-20-048](clase-048.md) | Enfermedades respiratorias, vectores y meteorología | Virus respiratorios en invierno; Hantavirus y condiciones ambientales; Vigilancia de Aedes aegypti; Datos de atenciones de urgencia del DEIS | avanzado | 75 |
| [MET-20-049](clase-049.md) | Índice UV y exposición solar | Escala del índice UV; Altitud y nieve; Guía técnica de radiación UV laboral; Ozono estratosférico en Magallanes | avanzado | 60 |
| [MET-20-050](clase-050.md) | Polen, ventilación y calidad del aire para usuarios | Recuento polínico en Santiago; Ventilación e inversión térmica; Restricción vehicular por episodios; Personas sensibles | avanzado | 60 |
| [MET-20-051](clase-051.md) | Minería en altura | Viento blanco en faenas cordilleranas; Tormentas eléctricas y tronaduras; Hipoxia y frío; Protocolos de evacuación interna | avanzado | 90 |
| [MET-20-052](clase-052.md) | Cargas de viento en construcción e ingeniería | Norma NCh432; Velocidad básica y exposición; Presión dinámica; Operación de grúas | avanzado | 90 |
| [MET-20-053](clase-053.md) | Ventanas de clima para faenas de obra | Hormigonado con frío o calor; Trabajo en altura y ráfagas; Plazos y días perdidos por lluvia; Cláusulas contractuales por clima | avanzado | 60 |
| [MET-20-054](clase-054.md) | Cargas de nieve y diseño hidrometeorológico | Norma NCh431; Densidad y acumulación en techumbres; Lluvia de diseño para evacuación de aguas; Revisión bajo clima cambiante | avanzado | 75 |
| [MET-20-055](clase-055.md) | Turismo y actividades de montaña | Pronóstico en altura; Factor de enfriamiento por viento; Centros de esquí y avalanchas; Criterios de suspensión | avanzado | 75 |
| [MET-20-056](clase-056.md) | Eventos masivos y actividades al aire libre | Criterios para rayos; Carga térmica de asistentes; Viento en estructuras temporales; Plan de suspensión | avanzado | 60 |
| [MET-20-057](clase-057.md) | Seguros y finanzas ante el riesgo meteorológico | Modelos de catástrofe; Seguros paramétricos; Derivados climáticos y riesgo base; Riesgo climático en la norma de la CMF | avanzado | 90 |
| [MET-20-058](clase-058.md) | Verificación del valor entregado a un sector | Calidad y valor del servicio; Indicadores acordados con el usuario; Beneficios evitados estimados; Registro de falsas alarmas | avanzado | 75 |
| [MET-20-059](clase-059.md) | Divulgación de riesgos físicos en empresas | Riesgo físico agudo y crónico; Recomendaciones TCFD e ISSB; Escenarios para carteras; Norma de carácter general 461 | avanzado | 75 |
| [MET-20-060](clase-060.md) | Comunicación sectorial eficaz | Boletín con umbrales de acción; Semáforos y sus trampas; Frecuencia y canal según usuario; Retroalimentación posterior al evento | avanzado | 75 |
| [MET-20-061](clase-061.md) | Caso integrador: servicio meteorológico para un sector elegido | Ficha de usuario y decisiones; Producto con probabilidades; Plan de verificación; Declaración de límites | avanzado | 120 |

**Producto integrador del módulo:** Boletín sectorial multivariable con criterios de acción y evaluación de comprensión.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

