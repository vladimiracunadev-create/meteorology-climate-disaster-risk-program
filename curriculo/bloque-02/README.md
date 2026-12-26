# Bloque 02 · Matemáticas para las ciencias atmosféricas

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 01](../bloque-01/README.md) · [Bloque 03 →](../bloque-03/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🔵 Bases científicas | 7 | 66 | 70 | [01](../bloque-01/README.md) |

## 🎯 Resultado de aprendizaje

Usar álgebra, cálculo, vectores, ecuaciones diferenciales y métodos numéricos para describir la atmósfera sin ocultar supuestos ni errores.

**Fuera de alcance aquí:** estadística aplicada a datos (bloque 13) y modelos numéricos completos (bloque 16).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Cuentas, escalas y análisis dimensional"]
    M2["2 · Funciones, trigonometría y geometría sobre la esfera"]
    M3["3 · Cálculo de una variable para cambios y acumulados"]
    M4["4 · Vectores, matrices y cálculo vectorial"]
    M5["5 · Ecuaciones diferenciales de la atmósfera"]
    M6["6 · Métodos numéricos y estabilidad"]
    M7["7 · Señales, ajuste e incertidumbre"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
    M6 --> M7
```

## Módulo 1 · Cuentas, escalas y análisis dimensional

Consolida el cálculo aritmético y algebraico con magnitudes reales, porque todo lo posterior depende de unidades y órdenes correctos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-001](clase-001.md) | Razones, proporciones y porcentajes con datos del aire | Regla de tres y sus límites; Razón de mezcla como proporción; Porcentaje de anomalía de lluvia; Cambio absoluto y relativo | inicial | 60 |
| [MET-02-002](clase-002.md) | Despeje de ecuaciones usadas en meteorología | Ecuaciones lineales y cuadráticas; Despeje en la ley de gases; Sistemas de dos incógnitas; Comprobación por sustitución | inicial | 60 |
| [MET-02-003](clase-003.md) | Notación científica y órdenes de magnitud | Potencias de diez; Prefijos del Sistema Internacional; Estimaciones tipo Fermi de agua precipitable; Cifras significativas en cálculos | inicial | 60 |
| [MET-02-004](clase-004.md) | Conversión de unidades compuestas | Factores de conversión encadenados; Milímetros por hora a litros por metro cuadrado; Geopotencial y metros geopotenciales; Concentraciones en ppm y microgramos | inicial | 60 |
| [MET-02-005](clase-005.md) | Homogeneidad dimensional de ecuaciones | Dimensiones masa, longitud, tiempo y temperatura; Detección de fórmulas erróneas; Constantes con dimensiones; Grupos adimensionales sencillos | inicial | 60 |
| [MET-02-006](clase-006.md) | Teorema pi de Buckingham | Matriz dimensional; Elección de variables repetidas; Deducción del número de Froude; Similitud entre modelo y atmósfera | inicial | 60 |
| [MET-02-007](clase-007.md) | Análisis de escala y términos dominantes | Escalas características sinópticas; Comparación de magnitudes de términos; Número de Rossby; Cuándo despreciar un término | inicial | 60 |
| [MET-02-008](clase-008.md) | Promedios, medias móviles y sumatorias | Notación de sumatoria; Media aritmética y ponderada; Media diaria con distintas horas de observación; Suavizado por media móvil | inicial | 60 |
| [MET-02-009](clase-009.md) | Caso integrador: estimar el volumen de agua de un temporal | Área de una cuenca chilena; Lámina precipitada a volumen; Orden de magnitud del caudal medio; Supuestos y errores declarados | inicial | 90 |

**Producto integrador del módulo:** Hoja de cálculos dimensionalmente verificada para variables de una estación, con datos sintéticos rotulados.

## Módulo 2 · Funciones, trigonometría y geometría sobre la esfera

Entrega el lenguaje gráfico y angular para representar relaciones, direcciones de viento y distancias sobre la Tierra.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-010](clase-010.md) | Funciones, dominios y lectura de gráficos | Función lineal y pendiente; Dominio físico válido; Lectura de ejes dobles; Composición de funciones | inicial | 60 |
| [MET-02-011](clase-011.md) | Exponenciales, decaimiento y crecimiento | Constante de tiempo; Disminución de presión con altura; Enfriamiento newtoniano; Vida media de un contaminante | inicial | 60 |
| [MET-02-012](clase-012.md) | Logaritmos y escalas logarítmicas | Propiedades de logaritmos; Ejes log y semilog; Decibeles de reflectividad radar; Presión logarítmica en diagramas | inicial | 60 |
| [MET-02-013](clase-013.md) | Trigonometría para descomponer el viento | Seno, coseno y arcotangente; Convención meteorológica de dirección; Componentes zonal y meridional; Uso de atan2 sin errores de cuadrante | inicial | 60 |
| [MET-02-014](clase-014.md) | Funciones periódicas para ciclos diarios y anuales | Amplitud, periodo y fase; Ajuste sinusoidal del ciclo diario; Promedios de ángulos; Armónico anual de temperatura | inicial | 60 |
| [MET-02-015](clase-015.md) | Trigonometría esférica y posición solar | Triángulo esférico astronómico; Ángulo cenital y azimut; Declinación y ángulo horario; Duración del día en Arica y Punta Arenas | inicial | 60 |
| [MET-02-016](clase-016.md) | Distancias y rumbos sobre la esfera | Ortodrómica y loxodrómica; Fórmula de haversine; Rumbo inicial y final; Error de la aproximación plana | inicial | 60 |
| [MET-02-017](clase-017.md) | Coordenadas polares, números complejos y rotaciones | Conversión polar y cartesiana; Fórmula de Euler; Rotación de vectores de viento; Fasores para señales periódicas | inicial | 60 |
| [MET-02-018](clase-018.md) | Caso integrador: viento y distancia entre estaciones chilenas | Coordenadas de tres aeródromos; Cálculo de distancias y rumbos; Proyección del viento sobre un eje; Verificación con datos sintéticos | inicial | 90 |

**Producto integrador del módulo:** Gráficos y cálculos de rumbo y distancia entre estaciones chilenas, con verificación independiente.

## Módulo 3 · Cálculo de una variable para cambios y acumulados

Introduce derivadas, integrales y series como herramientas de tasa, acumulación y aproximación antes del cálculo en el espacio.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-019](clase-019.md) | Límites, continuidad y tasa de cambio | Cambio promedio e instantáneo; Continuidad de series físicas; Límite como idea numérica; Saltos en el paso de un frente | intermedio | 60 |
| [MET-02-020](clase-020.md) | Derivadas y reglas de derivación | Regla del producto y cadena; Tendencia de presión en tres horas; Máximos y mínimos; Segunda derivada y curvatura | intermedio | 60 |
| [MET-02-021](clase-021.md) | Integrales definidas y acumulados | Área bajo la curva; Lluvia desde intensidades; Grados-día; Teorema fundamental del cálculo | intermedio | 60 |
| [MET-02-022](clase-022.md) | Integración de la presión con la altura | Separación de variables; Altura de escala; Masa de una columna de aire; Agua precipitable como integral | intermedio | 60 |
| [MET-02-023](clase-023.md) | Series de Taylor y truncamiento | Expansión en torno a un punto; Orden del error; Linealización de la saturación; Radio de validez | intermedio | 60 |
| [MET-02-024](clase-024.md) | Derivadas parciales y diferencial total | Variables independientes; Regla de la cadena multivariable; Diferenciales exactos en termodinámica; Sensibilidad de una función | intermedio | 60 |
| [MET-02-025](clase-025.md) | Derivada local y derivada material | Visión euleriana y lagrangiana; Término advectivo; Parcela que cruza un gradiente; Ejemplo de advección costera | intermedio | 60 |
| [MET-02-026](clase-026.md) | Optimización de funciones de varias variables | Gradiente nulo y matriz hessiana; Descenso por gradiente; Ajuste de parámetros por mínimos cuadrados; Restricciones y multiplicadores de Lagrange | intermedio | 60 |
| [MET-02-027](clase-027.md) | Integrales múltiples y promedios espaciales | Integral sobre un área; Elemento de área en la esfera; Promedio ponderado por coseno de latitud; Integración de masa en una columna | intermedio | 60 |
| [MET-02-028](clase-028.md) | Caso integrador: tasas y acumulados de un sistema frontal | Tendencias de presión y temperatura; Acumulado horario de lluvia; Aproximación lineal y su error; Datos sintéticos de una estación central | intermedio | 90 |

**Producto integrador del módulo:** Cuaderno de cálculo que obtiene tasas, acumulados y aproximaciones de una serie meteorológica sintética.

## Módulo 4 · Vectores, matrices y cálculo vectorial

Extiende el cálculo al espacio tridimensional y a las coordenadas que usa la atmósfera real.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-029](clase-029.md) | Vectores, producto punto y producto cruz | Componentes y norma; Proyección de un vector; Producto cruz y regla de la mano derecha; Vector de rotación terrestre | intermedio | 60 |
| [MET-02-030](clase-030.md) | Matrices y sistemas lineales | Operaciones matriciales; Eliminación gaussiana; Condicionamiento de un sistema; Solución con NumPy a modo ilustrativo | intermedio | 60 |
| [MET-02-031](clase-031.md) | Valores propios y cambios de base | Autovalores y autovectores; Rotación de ejes del viento; Modos de un sistema acoplado; Base para componentes principales | intermedio | 60 |
| [MET-02-032](clase-032.md) | Gradiente, divergencia y laplaciano | Campos escalares y vectoriales; Gradiente de presión y temperatura; Divergencia del viento; Laplaciano como suavizado | intermedio | 60 |
| [MET-02-033](clase-033.md) | Rotacional, circulación y teoremas integrales | Rotacional del viento; Circulación en un contorno; Teorema de Stokes; Teorema de Gauss y flujos | intermedio | 60 |
| [MET-02-034](clase-034.md) | Coordenadas cilíndricas, esféricas y locales | Sistema local este, norte, vertical; Factores de escala métricos; Términos de curvatura; Operadores en coordenadas esféricas | intermedio | 60 |
| [MET-02-035](clase-035.md) | La presión como coordenada vertical | Transformación de coordenadas; Gradiente en superficies isobáricas; Velocidad vertical omega; Coordenada sigma que sigue el terreno | intermedio | 60 |
| [MET-02-036](clase-036.md) | Deformación y descomposición cinemática del viento | Divergencia y rotación pura; Deformación por estiramiento y cizalle; Teorema de Helmholtz; Función corriente y potencial de velocidad | intermedio | 60 |
| [MET-02-037](clase-037.md) | Caso integrador: cinemática de una baja presión sintética | Campo de presión idealizado; Cálculo de gradiente y vorticidad; Verificación con el teorema de Stokes; Interpretación para Chile austral | intermedio | 90 |

**Producto integrador del módulo:** Diagnóstico de gradiente, divergencia y vorticidad sobre una grilla sintética con sus gráficos.

## Módulo 5 · Ecuaciones diferenciales de la atmósfera

Formula y resuelve analíticamente los modelos diferenciales que luego se aproximarán numéricamente.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-038](clase-038.md) | Ecuaciones diferenciales ordinarias de primer orden | Separación de variables; Factor integrante; Condición inicial; Velocidad terminal de una gota | avanzado | 60 |
| [MET-02-039](clase-039.md) | Sistemas de EDO y oscilaciones | Oscilador armónico; Oscilación inercial; Plano de fase; Sistema caótico de Lorenz | avanzado | 60 |
| [MET-02-040](clase-040.md) | Clasificación de ecuaciones en derivadas parciales | Elípticas, parabólicas e hiperbólicas; Condiciones de borde e iniciales; Problema bien planteado; Superposición lineal | avanzado | 60 |
| [MET-02-041](clase-041.md) | La ecuación de advección lineal | Curvas características; Transporte sin deformación; Advección de un pulso de temperatura; Límite de la solución analítica | avanzado | 60 |
| [MET-02-042](clase-042.md) | Difusión y conducción en el suelo | Ley de Fick y Fourier; Solución gaussiana; Penetración de la onda térmica diaria; Difusividad turbulenta como analogía | avanzado | 60 |
| [MET-02-043](clase-043.md) | Ecuación de ondas y relación de dispersión | Ondas planas; Velocidad de fase y de grupo; Linealización por perturbaciones; Ondas de aguas someras | avanzado | 60 |
| [MET-02-044](clase-044.md) | Análisis adimensional de ecuaciones diferenciales | Adimensionalización de variables; Número de Péclet; Número de Reynolds; Parámetros pequeños y perturbación | avanzado | 60 |
| [MET-02-045](clase-045.md) | Ecuaciones de Poisson y Laplace | Problema de valores de contorno; Condiciones de Dirichlet y Neumann; Función de Green; Obtención de la función corriente | avanzado | 60 |
| [MET-02-046](clase-046.md) | Caso integrador: pluma y onda térmica como EDP | Elección de ecuación según proceso; Análisis de escala de términos; Solución idealizada de una pluma; Supuestos frente a un valle chileno | avanzado | 90 |

**Producto integrador del módulo:** Soluciones analíticas comentadas de advección, difusión y un oscilador, con sus supuestos.

## Módulo 6 · Métodos numéricos y estabilidad

Traduce las ecuaciones a algoritmos, medir su error y entender por qué un esquema puede explotar.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-047](clase-047.md) | Aritmética de punto flotante y errores numéricos | Representación binaria finita; Cancelación catastrófica; Error de redondeo y truncamiento; Comparación con tolerancias | avanzado | 60 |
| [MET-02-048](clase-048.md) | Raíces e integración numérica | Bisección y Newton-Raphson; Regla del trapecio y Simpson; Cálculo iterativo de temperatura de saturación; Criterios de detención | avanzado | 60 |
| [MET-02-049](clase-049.md) | Interpolación y extrapolación | Interpolación lineal y bilineal; Splines cúbicos; Niveles de presión faltantes; Riesgos de extrapolar | avanzado | 60 |
| [MET-02-050](clase-050.md) | Diferencias finitas en malla | Esquemas adelantado, atrasado y centrado; Orden de precisión; Mallas escalonadas; Derivadas en los bordes | avanzado | 60 |
| [MET-02-051](clase-051.md) | Métodos de Runge-Kutta | Método de Euler y su error; Runge-Kutta de segundo orden; Runge-Kutta de cuarto orden; Paso adaptativo | avanzado | 60 |
| [MET-02-052](clase-052.md) | Estabilidad y condición de Courant-Friedrichs-Lewy | Análisis de von Neumann; Número de Courant; Difusión y dispersión numéricas; Elección del paso de tiempo | avanzado | 60 |
| [MET-02-053](clase-053.md) | Esquemas explícitos, implícitos y semiimplícitos | Crank-Nicolson; Matrices tridiagonales; Rigidez de un sistema; Costo frente a estabilidad | avanzado | 60 |
| [MET-02-054](clase-054.md) | Solución iterativa de sistemas grandes | Métodos de Jacobi y Gauss-Seidel; Sobrerrelajación sucesiva; Residuo y convergencia; Resolución numérica de la ecuación de Poisson | avanzado | 60 |
| [MET-02-055](clase-055.md) | Fundamentos numéricos: métodos espectrales y de volúmenes finitos | Expansión en funciones base; Armónicos esféricos; Conservación de flujos en celdas; Comparación con diferencias finitas | avanzado | 60 |
| [MET-02-056](clase-056.md) | Caso integrador: integrar numéricamente un modelo simple | Modelo de enfriamiento y advección; Prueba de convergencia; Comparación con solución analítica; Informe de estabilidad observada | avanzado | 120 |

**Producto integrador del módulo:** Integración numérica reproducible de la advección con análisis de convergencia y estabilidad.

## Módulo 7 · Señales, ajuste e incertidumbre

Cierra con herramientas para extraer periodicidades, ajustar modelos, resolver problemas inversos y declarar la incertidumbre resultante.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-02-057](clase-057.md) | Propagación de errores e incertidumbre de medición | Derivadas como sensibilidad; Suma cuadrática de incertidumbres; Método de Monte Carlo; Incertidumbre del punto de rocío | avanzado | 60 |
| [MET-02-058](clase-058.md) | Series de Fourier y ciclos superpuestos | Base de senos y cosenos; Coeficientes de Fourier; Ciclo diario y semidiario; Fenómeno de Gibbs | avanzado | 60 |
| [MET-02-059](clase-059.md) | Transformada discreta de Fourier | Algoritmo FFT; Frecuencia de Nyquist; Aliasing en muestreos lentos; Ventanas y fuga espectral | avanzado | 60 |
| [MET-02-060](clase-060.md) | Análisis espectral de series temporales | Periodograma de una serie; Espectro de potencia suavizado; Periodicidades interanuales; Ruido rojo como referencia | avanzado | 60 |
| [MET-02-061](clase-061.md) | Autocorrelación y memoria de una serie | Función de autocorrelación; Tiempo de decorrelación; Proceso autorregresivo simple; Tamaño de muestra efectivo | avanzado | 60 |
| [MET-02-062](clase-062.md) | Ajuste de curvas no lineales | Mínimos cuadrados no lineales; Método de Levenberg-Marquardt; Valores iniciales; Análisis de residuos | avanzado | 60 |
| [MET-02-063](clase-063.md) | Problemas inversos y regularización | Operador directo e inverso; Mal condicionamiento; Regularización de Tikhonov; Vínculo con asimilación de datos | avanzado | 60 |
| [MET-02-064](clase-064.md) | Método de Monte Carlo y conjuntos de integraciones | Generación de números pseudoaleatorios; Muestreo de condiciones iniciales; Dispersión de trayectorias de Lorenz; Convergencia con el tamaño muestral | avanzado | 60 |
| [MET-02-065](clase-065.md) | Ondículas y análisis tiempo-frecuencia | Limitaciones de Fourier en series no estacionarias; Ondícula de Morlet; Escalograma y cono de influencia; Lectura de un evento intermitente | avanzado | 60 |
| [MET-02-066](clase-066.md) | Caso integrador: construir y defender un modelo matemático | Formulación desde una pregunta chilena; Calibración y validación separadas; Presupuesto de incertidumbre; Comunicación de supuestos | avanzado | 120 |

**Producto integrador del módulo:** Modelo matemático ajustado a datos sintéticos con espectro, parámetros e incertidumbres propagadas.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

