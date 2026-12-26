# Bloque 03 · Física y termodinámica de la atmósfera

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 02](../bloque-02/README.md) · [Bloque 04 →](../bloque-04/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🔵 Bases científicas | 7 | 66 | 72 | [01](../bloque-01/README.md), [02](../bloque-02/README.md) |

## 🎯 Resultado de aprendizaje

Explicar con leyes físicas la presión, la temperatura, la densidad, la estabilidad y la convección del aire seco y húmedo.

**Fuera de alcance aquí:** radiación (bloque 4); microfísica de nubes (bloque 7).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Magnitudes, fuerzas y energía en el aire"]
    M2["2 · Gas ideal, mezcla y aire húmedo"]
    M3["3 · Equilibrio hidrostático y estructura en altura"]
    M4["4 · Primera ley y procesos del aire seco"]
    M5["5 · Agua, calor latente y segunda ley"]
    M6["6 · Estabilidad, flotabilidad y convección"]
    M7["7 · Diagramas termodinámicos y mezcla"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
    M6 --> M7
```

## Módulo 1 · Magnitudes, fuerzas y energía en el aire

Establece las leyes mecánicas y las nociones de presión, temperatura y densidad sobre las que se construye toda la termodinámica.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-001](clase-001.md) | Magnitudes intensivas y extensivas del aire | Sistema, entorno y frontera; Variables de estado; Magnitudes específicas por unidad de masa; Parcela de aire como modelo | inicial | 60 |
| [MET-03-002](clase-002.md) | Temperatura, equilibrio térmico y escalas termométricas | Principio cero de la termodinámica; Escalas Celsius y Kelvin; Interpretación cinética molecular; Propiedades termométricas | inicial | 60 |
| [MET-03-003](clase-003.md) | Leyes de Newton aplicadas a una parcela de aire | Inercia y sistema de referencia; Segunda ley por unidad de masa; Acción y reacción; Aceleración vertical neta | inicial | 60 |
| [MET-03-004](clase-004.md) | Momento lineal y su conservación en fluidos | Cantidad de movimiento; Impulso de una fuerza; Flujo de momento; Arrastre sobre el suelo | inicial | 60 |
| [MET-03-005](clase-005.md) | Trabajo, energía y potencia en la atmósfera | Trabajo de una fuerza; Energía cinética y potencial; Potencia del viento por unidad de área; Potencial eólico como ejemplo | inicial | 60 |
| [MET-03-006](clase-006.md) | Presión como fuerza por área y densidad del aire | Peso de la columna atmosférica; Isotropía de la presión; Hectopascales y milímetros de mercurio; Densidad típica a nivel del mar | inicial | 60 |
| [MET-03-007](clase-007.md) | Geopotencial y gravedad variable | Gravedad según latitud y altura; Trabajo contra la gravedad; Altura geopotencial; Superficies equipotenciales | inicial | 60 |
| [MET-03-008](clase-008.md) | Análisis dimensional de las fuerzas y energías de una parcela | Órdenes de magnitud de las fuerzas; Energía cinética frente a térmica; Unidades julio por kilogramo; Comparación vertical y horizontal | inicial | 60 |
| [MET-03-009](clase-009.md) | Caso integrador: fuerza del viento y aire delgado en los Andes | Densidad del aire en Santiago y en Chajnantor; Carga del viento sobre una estructura; Efectos de la menor presión; Cálculos con datos sintéticos | inicial | 90 |

**Producto integrador del módulo:** Ficha de cálculo de fuerzas, presión y energía para una columna de aire, con unidades verificadas.

## Módulo 2 · Gas ideal, mezcla y aire húmedo

Deriva la ecuación de estado del aire seco y húmedo, necesaria antes de relacionar presión, altura y energía.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-010](clase-010.md) | Ley de los gases ideales y constante específica | Leyes de Boyle y Charles; Constante universal de los gases; Constante del aire seco; Límites del modelo ideal | inicial | 60 |
| [MET-03-011](clase-011.md) | Ley de Dalton y masa molar de la mezcla | Presiones parciales; Masa molar media del aire; Homósfera bien mezclada; Constante del vapor de agua | inicial | 60 |
| [MET-03-012](clase-012.md) | Cuantificar el vapor en el balance de masa | Razón de mezcla; Humedad específica; Presión de vapor parcial; Relación con la presión total | inicial | 60 |
| [MET-03-013](clase-013.md) | Ecuación de estado del aire húmedo | Composición aire seco más vapor; Constante variable de la mezcla; Deducción algebraica; Error de ignorar la humedad | inicial | 60 |
| [MET-03-014](clase-014.md) | Temperatura virtual y densidad del aire húmedo | Definición de temperatura virtual; Aire húmedo menos denso; Fórmula aproximada y exacta; Ejemplo en la costa y en el desierto | inicial | 60 |
| [MET-03-015](clase-015.md) | Higrometría de superficie: de la observación a las variables de estado | Lectura de temperatura, rocío y presión; Cálculo de razón de mezcla; Densidad derivada; Tabla de cálculo con unidades | inicial | 60 |
| [MET-03-016](clase-016.md) | Humedad y flotabilidad del aire en superficie | Aire húmedo frente a seco a igual presión; Malentendido del aire húmedo pesado; Diferencia de temperatura virtual; Efecto sobre convección marina | inicial | 60 |
| [MET-03-017](clase-017.md) | Caso integrador: densidad del aire en tres climas chilenos | Datos sintéticos de Iquique, Curicó y Coyhaique; Densidad seca y húmeda; Sensibilidad a presión y temperatura; Discusión de incertidumbre | inicial | 90 |

**Producto integrador del módulo:** Calculadora documentada de densidad y temperatura virtual a partir de observaciones de superficie.

## Módulo 3 · Equilibrio hidrostático y estructura en altura

Combina fuerzas y estado para explicar cómo varían presión y densidad con la altitud y cómo se reducen presiones.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-018](clase-018.md) | Deducción de la ecuación hidrostática | Balance entre gradiente y peso; Capa delgada de fluido; Validez y aproximaciones; Aceleraciones no hidrostáticas | intermedio | 60 |
| [MET-03-019](clase-019.md) | Ecuación hipsométrica y espesor de capas | Integración con temperatura virtual media; Espesor 1000-500 hPa; Relación entre espesor y temperatura; Uso en pronóstico de cota de nieve | intermedio | 60 |
| [MET-03-020](clase-020.md) | Presión y densidad en función de la altitud | Atmósfera isoterma; Altura de escala; Atmósfera de gradiente constante; Disponibilidad de oxígeno en altura | intermedio | 60 |
| [MET-03-021](clase-021.md) | Atmósfera estándar y altimetría | Atmósfera estándar ICAO; Ajuste altimétrico QNH y QFE; Altura de presión y de densidad; Uso aeronáutico en aeródromos chilenos | intermedio | 60 |
| [MET-03-022](clase-022.md) | Reducción de presión al nivel del mar y sus errores | Temperatura ficticia bajo el terreno; Estaciones de gran altitud; Errores en la cordillera; Tendencia barométrica | intermedio | 60 |
| [MET-03-023](clase-023.md) | Presión y oxígeno disponible en la altura chilena | Presión parcial de oxígeno; Hipoxia en faenas mineras; Punto de ebullición reducido; Densidad y sustentación de aeronaves | intermedio | 60 |
| [MET-03-024](clase-024.md) | Caso integrador: presión desde Valparaíso hasta Portillo | Cálculo hipsométrico por tramos; Comparación con la atmósfera estándar; Error de suponer densidad constante; Verificación con datos sintéticos | intermedio | 90 |

**Producto integrador del módulo:** Perfil de presión calculado para un transecto costa-cordillera y comparado con la atmósfera estándar.

## Módulo 4 · Primera ley y procesos del aire seco

Introduce el balance de energía de una parcela y sus procesos ideales, del cual surge la temperatura potencial.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-025](clase-025.md) | Primera ley de la termodinámica para una parcela | Calor, trabajo y energía interna; Forma por unidad de masa; Convención de signos; Forma en función de presión | intermedio | 60 |
| [MET-03-026](clase-026.md) | Trabajo de expansión y compresión del aire | Trabajo presión-volumen; Diagrama presión-volumen; Dependencia de la trayectoria; Procesos cuasiestáticos | intermedio | 60 |
| [MET-03-027](clase-027.md) | Calores específicos del aire seco y húmedo | Calor específico a presión constante; Calor específico a volumen constante; Relación de Mayer; Inercia térmica de agua y suelo | intermedio | 60 |
| [MET-03-028](clase-028.md) | Entalpía y energía interna del aire húmedo | Función de estado entalpía; Contribución del vapor; Entalpía de vaporización; Conservación en mezclas isobáricas | intermedio | 60 |
| [MET-03-029](clase-029.md) | Procesos isotérmicos, isobáricos y adiabáticos | Ecuaciones de Poisson; Exponente del aire seco; Enfriamiento por expansión; Cuándo es válida la adiabaticidad | intermedio | 60 |
| [MET-03-030](clase-030.md) | Temperatura potencial | Deducción a presión de referencia; Conservación en ascenso seco; Perfil de temperatura potencial; Descenso foehn y calentamiento | intermedio | 60 |
| [MET-03-031](clase-031.md) | Gradiente adiabático seco | Deducción desde hidrostática; Valor cercano a 9,8 K por kilómetro; Comparación con el gradiente observado; Tipos de gradiente térmico vertical | intermedio | 60 |
| [MET-03-032](clase-032.md) | Procesos politrópicos y diabáticos reales | Exponente politrópico; Calentamiento y enfriamiento externos; Tasa de cambio de temperatura potencial; Cuándo falla la aproximación adiabática | intermedio | 60 |
| [MET-03-033](clase-033.md) | Caso integrador: aire que baja de la cordillera | Compresión adiabática en el descenso; Calentamiento esperado en el valle; Supuestos sobre el calor intercambiado; Contraste con un episodio de raco simulado | intermedio | 90 |

**Producto integrador del módulo:** Análisis de ascenso y descenso adiabático de una parcela sobre la cordillera central.

## Módulo 5 · Agua, calor latente y segunda ley

Agrega los cambios de fase y la irreversibilidad, indispensables para entender la saturación y el aire que condensa.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-034](clase-034.md) | Calor sensible y calor latente | Calentamiento sin cambio de fase; Energía de vaporización y fusión; Enfriamiento evaporativo; Reparto de energía en superficie húmeda | intermedio | 60 |
| [MET-03-035](clase-035.md) | Cambios de fase del agua en la atmósfera | Evaporación, fusión y sublimación; Signo del intercambio de calor; Agua sobreenfriada; Liberación de calor en nubes | intermedio | 60 |
| [MET-03-036](clase-036.md) | Diagramas de fase del agua | Curvas de equilibrio; Punto triple; Punto crítico; Saturación sobre agua y sobre hielo | intermedio | 60 |
| [MET-03-037](clase-037.md) | Segunda ley, entropía e irreversibilidad | Procesos reversibles e irreversibles; Definición de entropía; Aumento en la mezcla; Entropía y temperatura potencial | intermedio | 60 |
| [MET-03-038](clase-038.md) | Ciclo de Carnot y motores atmosféricos | Rendimiento de una máquina térmica; Convección como motor; Ciclón tropical como ejemplo teórico; Límites de eficiencia | intermedio | 60 |
| [MET-03-039](clase-039.md) ✅ | Ecuación de Clausius-Clapeyron | Equilibrio de fases; Deducción y aproximaciones; Aumento cercano al 7 % por kelvin; Fórmula de Bolton | intermedio | 90 |
| [MET-03-040](clase-040.md) | Temperatura de bulbo húmedo | Psicrómetro y ecuación psicrométrica; Enfriamiento hasta saturación; Método de Stull y sus límites; Estrés térmico y cota de nieve | intermedio | 60 |
| [MET-03-041](clase-041.md) | Proceso pseudoadiabático y gradiente saturado | Condensación durante el ascenso; Deducción del gradiente húmedo; Dependencia de temperatura y presión; Proceso reversible frente a pseudoadiabático | intermedio | 60 |
| [MET-03-042](clase-042.md) | Temperatura equivalente potencial | Calor latente incorporado; Conservación en ascenso saturado; Fórmula aproximada; Identificación de masas cálidas y húmedas | intermedio | 60 |
| [MET-03-043](clase-043.md) | Mezcla de dos masas de aire y saturación | Mezcla isobárica de masas y calor; Curvatura de la curva de saturación; Niebla por mezcla; Estelas y vaho como ejemplos | intermedio | 60 |
| [MET-03-044](clase-044.md) | Variables conservadas para comparar parcelas | Temperatura potencial virtual; Temperatura potencial de agua líquida; Energía estática húmeda; Elección según el proceso | intermedio | 60 |
| [MET-03-045](clase-045.md) | Caso integrador: calentamiento a sotavento con lluvia a barlovento | Ascenso saturado y descenso seco; Temperaturas a ambos lados de los Andes; Agua removida de la parcela; Límites del modelo idealizado | intermedio | 90 |

**Producto integrador del módulo:** Cálculo reproducible de saturación, calor latente liberado y temperaturas derivadas para un sondeo sintético.

## Módulo 6 · Estabilidad, flotabilidad y convección

Usa los procesos anteriores para decidir si una parcela se hunde, oscila o asciende, base de la convección.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-046](clase-046.md) | Método de la parcela y principio de Arquímedes | Fuerza de flotabilidad; Comparación parcela-ambiente; Supuestos del método; Efecto de arrastre ignorado | avanzado | 60 |
| [MET-03-047](clase-047.md) | Estabilidad estática seca y húmeda | Atmósfera estable, neutra e inestable; Inestabilidad condicional; Criterio de temperatura potencial; Inestabilidad potencial o convectiva | avanzado | 60 |
| [MET-03-048](clase-048.md) | Frecuencia de Brunt-Väisälä | Oscilación de una parcela; Deducción de la frecuencia; Periodo típico troposférico; Ondas sobre terreno montañoso | avanzado | 60 |
| [MET-03-049](clase-049.md) | Niveles de condensación y de convección libre | Nivel de condensación por ascenso; Nivel de convección libre; Nivel de equilibrio; Estimación de base de nubes | avanzado | 60 |
| [MET-03-050](clase-050.md) | CAPE, CIN y velocidad vertical máxima | Integral de flotabilidad; Energía de inhibición; Velocidad teórica de ascenso; Valores modestos típicos en Chile | avanzado | 60 |
| [MET-03-051](clase-051.md) | Flotabilidad y desarrollo de la convección | Térmicas y convección seca; Mecanismos de disparo; Arrastre de aire ambiente; Trombas y tormentas en la zona central | avanzado | 60 |
| [MET-03-052](clase-052.md) | Eficiencia de la convección y transporte vertical de energía | Flujo de flotabilidad; Balance de energía convectiva; Pérdidas por arrastre y precipitación; Comparación con el ciclo ideal | avanzado | 60 |
| [MET-03-053](clase-053.md) | Inversiones térmicas por enfriamiento y subsidencia | Inversión radiativa nocturna; Inversión de subsidencia; Estabilidad extrema; Consecuencias para la ventilación en Santiago | avanzado | 60 |
| [MET-03-054](clase-054.md) | Capas en levantamiento y cambio de gradiente | Ascenso de una capa completa; Estiramiento vertical; Efecto de la saturación diferencial; Forzamiento orográfico en la cordillera de la Costa | avanzado | 60 |
| [MET-03-055](clase-055.md) | Convección organizada frente a celdas aisladas en el perfil | Papel de la cizalladura; Aire seco en niveles medios; Piscina de aire frío; Limitaciones del análisis de parcela | avanzado | 60 |
| [MET-03-056](clase-056.md) | Caso integrador: estabilidad en un episodio convectivo de la zona central | Perfil sintético de invierno frío en altura; Cálculo de índices de inestabilidad; Comparación con una situación estable; Lenguaje prudente sobre el potencial | avanzado | 90 |

**Producto integrador del módulo:** Informe de estabilidad de tres sondeos sintéticos con CAPE, CIN y niveles característicos.

## Módulo 7 · Diagramas termodinámicos y mezcla

Reúne el bloque en la lectura gráfica de sondeos y en el equilibrio entre estratificación y cizalladura.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-03-057](clase-057.md) | Emagrama y diagrama Skew-T: ejes y familias de curvas | Isobaras e isotermas inclinadas; Adiabáticas secas y saturadas; Líneas de razón de mezcla; Propiedad de áreas proporcionales a energía | avanzado | 60 |
| [MET-03-058](clase-058.md) | Trazado de un sondeo y ascenso de parcela | Curvas de temperatura y rocío; Regla de Normand; Lectura de niveles característicos; Áreas de CAPE y CIN | avanzado | 60 |
| [MET-03-059](clase-059.md) | Índices de estabilidad leídos en el diagrama | Índice de levantamiento; Índice K y Total Totals; Agua precipitable; Cuidados al usar umbrales | avanzado | 60 |
| [MET-03-060](clase-060.md) | Sondeos de Antofagasta, Santo Domingo, Puerto Montt y Punta Arenas | Red chilena de radiosondeo; Inversión costera del norte; Perfil frontal austral; Acceso a archivos públicos de sondeos | avanzado | 60 |
| [MET-03-061](clase-061.md) | Perfiles termodinámicos calculados con código propio | Cálculo nivel a nivel; Bibliotecas como MetPy; Verificación contra el diagrama manual; Datos sintéticos rotulados | avanzado | 60 |
| [MET-03-062](clase-062.md) | Número de Richardson y mezcla turbulenta | Cizalladura frente a estratificación; Número de gradiente y global; Valor crítico 0,25; Ondas de Kelvin-Helmholtz | avanzado | 60 |
| [MET-03-063](clase-063.md) | Caso integrador: balance de energía y estabilidad de una jornada | Evolución del perfil mañana a tarde; Energía aportada desde la superficie; Ruptura de la inversión; Informe con supuestos e incertidumbre | avanzado | 120 |
| [MET-03-064](clase-064.md) | Consistencia y errores de las fórmulas de humedad y saturación | Comparación de Magnus, Tetens y Bolton; Rangos de validez; Propagación de error instrumental; Saturación sobre hielo en altura | avanzado | 60 |
| [MET-03-065](clase-065.md) | Conservación de cantidades en procesos combinados | Elección de la variable conservada; Mezcla isobárica y adiabática; Niebla por mezcla; Diagrama de parámetros conservados | avanzado | 60 |
| [MET-03-066](clase-066.md) | Caso integrador: auditoría termodinámica de un perfil cordillerano | Datos sintéticos entre Los Andes y el paso fronterizo; Detección de valores físicamente imposibles; Recalcular variables derivadas; Informe de calidad y límites | avanzado | 120 |

**Producto integrador del módulo:** Análisis completo de un sondeo en diagrama Skew-T con balance de energía y diagnóstico de mezcla.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

