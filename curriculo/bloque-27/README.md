# Bloque 27 · Investigación y proyecto integrador

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 26](../bloque-26/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🩷 Investigación aplicada | 5 | 66 | 98 | [01](../bloque-01/README.md), [02](../bloque-02/README.md), [03](../bloque-03/README.md), [04](../bloque-04/README.md), [05](../bloque-05/README.md), [06](../bloque-06/README.md), [07](../bloque-07/README.md), [08](../bloque-08/README.md), [09](../bloque-09/README.md), [10](../bloque-10/README.md), [11](../bloque-11/README.md), [12](../bloque-12/README.md), [13](../bloque-13/README.md), [14](../bloque-14/README.md), [15](../bloque-15/README.md), [16](../bloque-16/README.md), [17](../bloque-17/README.md), [18](../bloque-18/README.md), [19](../bloque-19/README.md), [20](../bloque-20/README.md), [21](../bloque-21/README.md), [22](../bloque-22/README.md), [23](../bloque-23/README.md), [24](../bloque-24/README.md), [25](../bloque-25/README.md), [26](../bloque-26/README.md) |

## 🎯 Resultado de aprendizaje

Diseñar, ejecutar y defender una investigación reproducible sobre un fenómeno meteorológico y su riesgo asociado.

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Pregunta, literatura y diseño del estudio"]
    M2["2 · Datos y repositorio reproducible"]
    M3["3 · Modelos, validación e incertidumbre"]
    M4["4 · Comunicación científica y productos responsables"]
    M5["5 · Proyectos guiados y defensa"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
```

## Módulo 1 · Pregunta, literatura y diseño del estudio

Define qué se va a investigar y bajo qué reglas, antes de tocar datos, para evitar conclusiones acomodadas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-27-001](clase-001.md) | Formular una pregunta científica investigable | Criterios FINER; Alcance temporal y espacial; Pregunta descriptiva, predictiva o causal; Variable de respuesta | inicial | 75 |
| [MET-27-002](clase-002.md) | Planteamiento del problema y mapa causal | Grafos acíclicos dirigidos; Amenaza, exposición y vulnerabilidad; Variables de confusión; Mecanismo físico supuesto | inicial | 90 |
| [MET-27-003](clase-003.md) | Búsqueda sistemática de literatura | Cadenas de búsqueda booleanas; Scopus, SciELO y repositorio DMC; Flujo PRISMA; Gestor de referencias Zotero | inicial | 90 |
| [MET-27-004](clase-004.md) | Marco conceptual y síntesis bibliográfica | Matriz de evidencia; Vacíos de conocimiento; Calidad de las fuentes; Verificación de citas | inicial | 75 |
| [MET-27-005](clase-005.md) | Hipótesis falsables | Hipótesis nula y alternativa; Predicciones observables; Criterio de rechazo; Tamaño de efecto relevante | inicial | 60 |
| [MET-27-006](clase-006.md) | Registro previo de hipótesis | Plantillas de Open Science Framework; Análisis confirmatorio y exploratorio; Desviaciones del protocolo; Jardín de senderos que se bifurcan | inicial | 60 |
| [MET-27-007](clase-007.md) | Selección territorial del caso | Disponibilidad de observaciones; Relevancia del riesgo; Sesgo de selección; Delimitación del área | inicial | 75 |
| [MET-27-008](clase-008.md) | Plan de análisis estadístico | Métricas primarias; Tratamiento de faltantes; Comparaciones múltiples; Potencia con series cortas | inicial | 90 |
| [MET-27-009](clase-009.md) | Ética de datos, privacidad y extracción responsable | Leyes 19.628 y 21.719; Reidentificación geográfica; Consentimiento en datos ciudadanos; Términos de uso de portales; Límites de solicitudes en API | inicial | 75 |
| [MET-27-010](clase-010.md) | Caso integrador: protocolo de un estudio chileno | Pregunta sobre lluvia en Chile central; Hipótesis registradas; Plan de análisis; Revisión entre pares del protocolo | inicial | 120 |

**Producto integrador del módulo:** Protocolo de investigación registrado con pregunta, mapa causal, hipótesis y plan de análisis.

## Módulo 2 · Datos y repositorio reproducible

Construye la base empírica y la infraestructura de trabajo para que cualquiera pueda repetir los resultados.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-27-011](clase-011.md) | Diseño reproducible de principio a fin | Flujo desde datos crudos; Semillas aleatorias; Separación de código y datos; Niveles de reproducibilidad | intermedio | 75 |
| [MET-27-012](clase-012.md) | Selección de reanálisis y estaciones | ERA5 y ERA5-Land; Explorador Climático CR2; Representatividad en relieve complejo; Criterios de inclusión | intermedio | 90 |
| [MET-27-013](clase-013.md) | Descarga y curaduría de datos | Scripts de adquisición; Control de calidad; Sumas de verificación; Datos crudos inmutables | intermedio | 90 |
| [MET-27-014](clase-014.md) | Registro de fuentes, marcas de tiempo y diccionario de variables | Unidades y convenciones CF; Metadatos de procedencia; Fecha de acceso y zona horaria; Identificadores DOI; Codificación de faltantes | intermedio | 60 |
| [MET-27-015](clase-015.md) | Estructura del repositorio de investigación | Carpetas de datos y código; Archivo README ejecutable; Configuración centralizada; Separación de resultados | intermedio | 60 |
| [MET-27-016](clase-016.md) | Control de cambios y versionamiento | Commits atómicos en Git; Ramas y revisiones; Etiquetas de versión; Versionado de datos | intermedio | 75 |
| [MET-27-017](clase-017.md) | Entornos reproducibles con uv | Archivo pyproject; Bloqueo de dependencias; Versión de Python; Reconstrucción en otra máquina | intermedio | 60 |
| [MET-27-018](clase-018.md) | Pruebas unitarias de ecuaciones | Casos con solución conocida; Tolerancias numéricas; Verificación de unidades; Ejecución con unittest | intermedio | 75 |
| [MET-27-019](clase-019.md) | Pruebas de integridad de fuentes | Esquema esperado; Rangos físicos; Cambios silenciosos del proveedor; Fallo temprano | intermedio | 60 |
| [MET-27-020](clase-020.md) | Integración continua del laboratorio | GitHub Actions; Datos de prueba pequeños; Reglas de estilo; Estado verde obligatorio | intermedio | 75 |
| [MET-27-021](clase-021.md) | Secretos, permisos y claves de acceso | Variables de entorno; Archivo gitignore; Rotación de claves filtradas; Privilegio mínimo | intermedio | 45 |
| [MET-27-022](clase-022.md) | Caso integrador: reproducir el repositorio de otro | Clonado en entorno limpio; Regeneración de figuras; Informe de fallas; Correcciones propuestas | intermedio | 120 |

**Producto integrador del módulo:** Repositorio versionado con datos documentados, pruebas y ejecución automática.

## Módulo 3 · Modelos, validación e incertidumbre

Compara modelos con justicia y cuantifica lo que no se sabe, en el orden de lo simple a lo complejo.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-27-023](clase-023.md) | Líneas base de pronóstico | Persistencia y climatología; Pronóstico operacional como referencia; Puntajes de destreza; Mismas condiciones de información | intermedio | 75 |
| [MET-27-024](clase-024.md) | Superar o no al modelo ingenuo | Diferencias pareadas de error; Bootstrap por bloques; Significancia y relevancia; Reporte de resultados negativos | intermedio | 60 |
| [MET-27-025](clase-025.md) | Modelo estadístico interpretable | Regresión lineal y logística; Selección de predictores; Diagnóstico de residuos; Fuga de información | intermedio | 90 |
| [MET-27-026](clase-026.md) | Modelo de inteligencia artificial opcional | Bosques aleatorios y boosting; Ajuste de hiperparámetros; Comparación equitativa; Costo de cómputo | intermedio | 90 |
| [MET-27-027](clase-027.md) | Interpretabilidad del modelo | Importancia por permutación; Valores SHAP; Coherencia física; Explicación no es causalidad | intermedio | 75 |
| [MET-27-028](clase-028.md) | Diseño de la evaluación fuera de muestra | Entrenamiento, validación y prueba; Contaminación del conjunto reservado; Validación anidada; Uso único de la prueba | intermedio | 75 |
| [MET-27-029](clase-029.md) | Experimento fuera de muestra reservado | Período nunca consultado; Congelación del código; Ejecución única; Informe de desempeño | intermedio | 90 |
| [MET-27-030](clase-030.md) | Validación por bloques temporales | Autocorrelación serial; Origen móvil; Separación entre bloques; Cambios de régimen | intermedio | 75 |
| [MET-27-031](clase-031.md) | Validación por bloques espaciales | Dependencia entre estaciones; Dejar una región fuera; Extrapolación a sitios sin datos; Comparación con validación aleatoria | intermedio | 75 |
| [MET-27-032](clase-032.md) | Evaluación de eventos raros | Índices POD, FAR y CSI; Puntaje SEDI; Intervalos con pocos casos; Exactitud engañosa | intermedio | 90 |
| [MET-27-033](clase-033.md) | Robustez ante extremos no vistos | Retener el evento mayor; Extrapolación de árboles; Escenarios de estrés; Límites declarados | intermedio | 75 |
| [MET-27-034](clase-034.md) | Calibración de probabilidades en el proyecto | Diagrama de confiabilidad; Puntaje de Brier; Regresión isotónica; Calibrar con datos separados | intermedio | 75 |
| [MET-27-035](clase-035.md) | Incertidumbre observacional | Error instrumental y de representatividad; Subcaptación de pluviómetros; Desacuerdo entre productos; Presupuesto de incertidumbre | intermedio | 75 |
| [MET-27-036](clase-036.md) | Propagación de error en modelos | Método de primer orden; Simulación de Monte Carlo; Errores correlacionados; Análisis de sensibilidad | intermedio | 90 |
| [MET-27-037](clase-037.md) | Estimación de incertidumbre de resultados | Intervalos de confianza y predicción; Regresión por cuantiles; Predicción conforme; Cobertura empírica | intermedio | 75 |
| [MET-27-038](clase-038.md) | Caso integrador: auditoría de un experimento | Revisión de fugas; Contraste con línea base; Cobertura de intervalos; Dictamen de validez | intermedio | 120 |

**Producto integrador del módulo:** Experimento fuera de muestra con línea base, modelo estadístico e incertidumbre declarada.

## Módulo 4 · Comunicación científica y productos responsables

Convierte resultados en texto, figuras, mapas y tableros honestos, con licencias claras y sin suplantar avisos oficiales.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-27-039](clase-039.md) | Gráficos científicos accesibles | Paletas aptas para daltonismo; Ejes y unidades; Incertidumbre visible; Texto alternativo | avanzado | 75 |
| [MET-27-040](clase-040.md) | Mapas para comunicar resultados | Proyección apropiada; Clases y rampas de color; Interpolación y vacíos; Atribución de capas | avanzado | 75 |
| [MET-27-041](clase-041.md) | Mapa de riesgo y vulnerabilidad del estudio | Unión de resultados y exposición; Indicadores censales; Zonas sin información; Cautela interpretativa | avanzado | 90 |
| [MET-27-042](clase-042.md) | Redacción científica con estructura IMRyD | Introducción y brecha; Métodos replicables; Resultados sin interpretación; Discusión de limitaciones | avanzado | 90 |
| [MET-27-043](clase-043.md) | Documentación metodológica | Fichas de modelo; Fichas de datos; Decisiones registradas; Anexos suplementarios | avanzado | 60 |
| [MET-27-044](clase-044.md) | Revisión por pares | Informe de revisor; Criterios de evaluación; Respuesta punto por punto; Conflictos de interés | avanzado | 75 |
| [MET-27-045](clase-045.md) | Licencias abiertas y citación de datos | Licencias CC BY y MIT; Compatibilidad entre fuentes; DOI en Zenodo; Archivo CITATION.cff | avanzado | 60 |
| [MET-27-046](clase-046.md) | Publicación de datos anonimizados | Agregación espacial; Supresión de identificadores; Riesgo de cruce de bases; Acceso controlado | avanzado | 60 |
| [MET-27-047](clase-047.md) | Prototipo informativo con trazabilidad | Cada cifra enlazada a origen; Versión y hora visibles; Registro de transformaciones; Manejo de datos ausentes | avanzado | 90 |
| [MET-27-048](clase-048.md) | Tablero de observaciones | Series y mapas interactivos; Actualización y latencia; Indicador de calidad; Pruebas con usuarios | avanzado | 90 |
| [MET-27-049](clase-049.md) | Tablero de pronóstico didáctico | Probabilidades y conjuntos; Verificación junto al pronóstico; Datos sintéticos rotulados; Separación de productos oficiales | avanzado | 90 |
| [MET-27-050](clase-050.md) | Diseño responsable de interfaces de riesgo | Jerarquía de la información; Colores que imitan alertas; Enlace a fuentes oficiales; Accesibilidad WCAG | avanzado | 75 |
| [MET-27-051](clase-051.md) | Etiquetas de simulación y política de no emisión de alertas | Rótulo persistente en figuras; Lenguaje sin imperativos; Alcance educativo declarado; Derivación a SENAPRED y DMC; Protocolo ante confusión pública | avanzado | 45 |
| [MET-27-052](clase-052.md) | Reportes automáticos no operacionales | Generación programada; Plantillas con advertencias; Detención ante datos inválidos; Registro de ejecuciones | avanzado | 60 |
| [MET-27-053](clase-053.md) | Contingencia de la plataforma didáctica | Caída de la fuente; Mensaje de dato desactualizado; Respaldo y restauración; Retiro seguro del servicio | avanzado | 45 |
| [MET-27-054](clase-054.md) | Guía de respuesta oficial por amenaza | Recomendaciones de SENAPRED; Cita textual con fecha; Contactos de emergencia; Vigencia del contenido | avanzado | 60 |
| [MET-27-055](clase-055.md) | Caso integrador: informe y tablero revisados por pares | Intercambio de manuscritos; Prueba del tablero; Plan de correcciones; Verificación de rótulos | avanzado | 120 |

**Producto integrador del módulo:** Manuscrito IMRyD y tablero didáctico rotulado, con licencias y política de no alerta.

## Módulo 5 · Proyectos guiados y defensa

Aplica todo en un proyecto territorial o temático elegido y lo somete a defensa oral y auditoría externa.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-27-056](clase-056.md) | Proyecto del observatorio para el norte de Chile | Lluvias estivales y aluviones; Estaciones escasas en desierto; Quebradas de Atacama; Entrega de avance | avanzado | 150 |
| [MET-27-057](clase-057.md) | Proyecto del observatorio para Chile central | Frentes y ríos atmosféricos; Sequía y calor; Cuencas andinas pobladas; Entrega de avance | avanzado | 150 |
| [MET-27-058](clase-058.md) | Proyecto del observatorio para la Patagonia | Viento extremo persistente; Nieve y aislamiento; Precipitación en fiordos; Entrega de avance | avanzado | 150 |
| [MET-27-059](clase-059.md) | Proyecto comparativo entre costa e interior | Transecto de estaciones; Brisas y nubosidad costera; Amplitud térmica; Contraste de olas de calor | avanzado | 150 |
| [MET-27-060](clase-060.md) | Proyecto de pronóstico de lluvia extrema | Umbrales por percentil; Conjuntos frente a línea base; Verificación de eventos; Comunicación probabilística | avanzado | 180 |
| [MET-27-061](clase-061.md) | Proyecto de comunicación de riesgo accesible | Usuarios con necesidades diversas; Formatos múltiples; Prueba de comprensión; Iteración documentada | avanzado | 150 |
| [MET-27-062](clase-062.md) | Proyecto integrador de agrometeorología o energía | Pregunta del usuario sectorial; Datos Agromet o exploradores; Valor para la decisión; Entrega de avance | avanzado | 150 |
| [MET-27-063](clase-063.md) | Informe final y defensa técnica | Resumen ejecutivo; Demostración reproducible; Justificación de decisiones; Limitaciones reconocidas | avanzado | 120 |
| [MET-27-064](clase-064.md) | Defensa oral con preguntas críticas | Preguntas sobre causalidad; Explicaciones alternativas; Respuesta ante lo desconocido; Rúbrica de evaluación | avanzado | 90 |
| [MET-27-065](clase-065.md) | Auditoría externa y plan de mejora | Reproducción independiente; Hallazgos clasificados; Plan con plazos; Cierre de observaciones | avanzado | 120 |
| [MET-27-066](clase-066.md) | Caso integrador: observatorio didáctico final | Integración de datos y modelos; Tablero rotulado; Repositorio publicado; Presentación a una audiencia real | avanzado | 180 |

**Producto integrador del módulo:** Proyecto final completo, defendido y auditado, con plan de mejora.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

