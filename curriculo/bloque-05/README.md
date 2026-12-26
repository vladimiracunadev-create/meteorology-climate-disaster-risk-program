# Bloque 05 · Programación científica y datos meteorológicos

<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md) · [← Bloque 04](../bloque-04/README.md) · [Bloque 06 →](../bloque-06/README.md)</sub>

| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |
|---|:-:|:-:|:-:|---|
| 🔵 Bases científicas | 7 | 66 | 72 | [01](../bloque-01/README.md), [02](../bloque-02/README.md) |

## 🎯 Resultado de aprendizaje

Construir flujos de datos reproducibles en Python para leer, limpiar, transformar y visualizar datos meteorológicos.

**Fuera de alcance aquí:** inferencia estadística (bloque 13) y aprendizaje automático (bloque 18).

## 🗺️ Mapa de módulos

```mermaid
flowchart LR
    M1["1 · Python y el taller reproducible"]
    M2["2 · Formatos, unidades y tiempo en los datos"]
    M3["3 · Arreglos, tablas y series temporales"]
    M4["4 · Rejillas, coordenadas y mapas"]
    M5["5 · Datos abiertos, procedencia y gestión responsable"]
    M6["6 · Procesos por lotes y flujos ETL"]
    M7["7 · Pruebas, empaquetado y entrega"]
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
    M6 --> M7
```

## Módulo 1 · Python y el taller reproducible

Instala las herramientas y hábitos de trabajo que permiten repetir cualquier análisis posterior del programa.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-001](clase-001.md) | Terminal, archivos y rutas para trabajo científico | Navegación por directorios; Rutas relativas y absolutas; Ejecución de un script; Codificación UTF-8 | inicial | 60 |
| [MET-05-002](clase-002.md) | Variables, tipos y control de flujo en Python | Números, cadenas y booleanos; Condicionales y ciclos; Errores y trazas; Conversión de lecturas de una estación | inicial | 60 |
| [MET-05-003](clase-003.md) | Estructuras de datos para observaciones | Listas y tuplas; Diccionarios por estación; Conjuntos para códigos; Comprensiones de listas | inicial | 60 |
| [MET-05-004](clase-004.md) | Funciones, módulos y documentación interna | Parámetros y retorno; Anotaciones de tipo; Cadenas de documentación; Separación entre cálculo y lectura | inicial | 60 |
| [MET-05-005](clase-005.md) | Entornos de Python reproducibles con uv y bloqueo | Creación de proyecto; Archivo pyproject.toml; Bloqueo de dependencias; Reinstalación en otra máquina | inicial | 60 |
| [MET-05-006](clase-006.md) | Control de versiones con Git | Repositorio y confirmaciones; Ramas y diferencias; Archivo gitignore; Recuperar una versión anterior | inicial | 60 |
| [MET-05-007](clase-007.md) | Notebooks científicos responsables | Orden de ejecución de celdas; Reinicio y ejecución completa; Limpieza de salidas; Paso de notebook a módulo | inicial | 60 |
| [MET-05-008](clase-008.md) | Lectura y escritura de archivos de texto | Apertura con contexto; Recorrido línea a línea; Separación de campos; Manejo de excepciones de archivo | inicial | 60 |
| [MET-05-009](clase-009.md) | Librería estándar para datos sencillos | Módulo pathlib; Módulo csv; Módulo datetime; Módulo statistics | inicial | 60 |
| [MET-05-010](clase-010.md) | Caso integrador: primer análisis de una estación sintética | Lectura de archivo pequeño; Resumen de temperaturas diarias; Entorno y commits registrados; Datos sintéticos rotulados | inicial | 90 |

**Producto integrador del módulo:** Repositorio propio con entorno bloqueado, script ejecutable y registro de cambios.

## Módulo 2 · Formatos, unidades y tiempo en los datos

Enseña a leer los formatos meteorológicos y a tratar unidades y fechas sin errores silenciosos.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-011](clase-011.md) | Panorama de tipos y formatos de datos | Datos tabulares, en rejilla y binarios; Metadatos autodescriptivos; Elección según el uso; Compresión y tamaño | inicial | 60 |
| [MET-05-012](clase-012.md) | CSV y JSON de estaciones | Separadores y decimales; Codificaciones de texto; Estructuras anidadas; Esquema esperado y validación | inicial | 60 |
| [MET-05-013](clase-013.md) | NetCDF y su modelo de datos | Dimensiones y variables; Atributos y factores de escala; Valores de relleno; Inspección con ncdump | inicial | 60 |
| [MET-05-014](clase-014.md) | Mensajes GRIB2 de modelos | Estructura por mensajes; Claves de parámetro y nivel; Lectura con cfgrib y ecCodes; Rejillas reducidas | inicial | 60 |
| [MET-05-015](clase-015.md) | Informes BUFR de observaciones | Tablas y descriptores OMM; Sondeos y sinópticos; Decodificación con ecCodes; Comparación con mensajes METAR | inicial | 60 |
| [MET-05-016](clase-016.md) | Almacenamiento Zarr en bloques | Fragmentos y compresión; Acceso remoto parcial; Elección del tamaño de fragmento; Metadatos consolidados | inicial | 60 |
| [MET-05-017](clase-017.md) | Fechas, zonas horarias y calendarios climáticos | UTC frente a hora de Chile; Cambios de horario en series; Calendarios de modelos sin bisiestos; Año hidrológico | inicial | 60 |
| [MET-05-018](clase-018.md) | Unidades físicas verificadas con pint | Cantidades con unidad; Conversiones automáticas; Detección de incompatibilidades; Temperaturas absolutas y diferencias | inicial | 60 |
| [MET-05-019](clase-019.md) | Mensajes METAR y SYNOP como texto codificado | Grupos de un METAR chileno; Expresiones regulares; Claves de un SYNOP; Validación del decodificado | inicial | 60 |
| [MET-05-020](clase-020.md) | Metadatos de estaciones y diccionarios de datos | Identificadores OMM; Coordenadas y altitud; Historial de cambios de instrumentos; Diccionario de variables | inicial | 60 |
| [MET-05-021](clase-021.md) | Caso integrador: unificar registros de tres fuentes | Archivos CSV, NetCDF y BUFR sintéticos; Normalización de nombres; Unidades y UTC comunes; Informe de conversiones | inicial | 90 |

**Producto integrador del módulo:** Conversor documentado que ingresa varios formatos y entrega una tabla con unidades y horas en UTC.

## Módulo 3 · Arreglos, tablas y series temporales

Introduce cálculo vectorizado y análisis de series, base del procesamiento de estaciones.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-022](clase-022.md) | Arreglos NumPy, índices y difusión | Forma y tipo de dato; Indexación booleana; Reglas de broadcasting; Valores NaN y máscaras | intermedio | 60 |
| [MET-05-023](clase-023.md) | Vectorización y rendimiento numérico | Reemplazo de ciclos; Medición de tiempos; Uso de memoria; Precisión float32 y float64 | intermedio | 60 |
| [MET-05-024](clase-024.md) | DataFrames de pandas para estaciones | Índice temporal; Selección y filtrado; Agrupaciones por estación; Uniones de tablas | intermedio | 60 |
| [MET-05-025](clase-025.md) | Series temporales con pandas | Ventanas móviles; Acumulados y extremos diarios; Ciclo diario promedio; Desfases y diferencias | intermedio | 60 |
| [MET-05-026](clase-026.md) | Remuestreo temporal conservativo | Variables instantáneas y acumuladas; Conservación del total de lluvia; Promedio del viento por componentes; Umbral de datos mínimos | intermedio | 60 |
| [MET-05-027](clase-027.md) | Valores faltantes y limpieza de registros | Códigos especiales disfrazados de datos; Duplicados y saltos de tiempo; Imputación con marca; Bitácora de cambios | intermedio | 60 |
| [MET-05-028](clase-028.md) | Programar pruebas de control de calidad | Rangos físicos; Consistencia temporal e interna; Banderas de calidad; Comparación con estaciones vecinas | intermedio | 60 |
| [MET-05-029](clase-029.md) | Gráficos de series con Matplotlib | Figuras y ejes; Ejes de tiempo; Barras de precipitación y líneas de temperatura; Exportación reproducible | intermedio | 60 |
| [MET-05-030](clase-030.md) | Análisis programado del viento | Componentes u y v; Promedio vectorial frente a escalar; Rosa de vientos; Manejo de calmas | intermedio | 60 |
| [MET-05-031](clase-031.md) | Caso integrador: depurar un año de lluvia y temperatura | Detección de errores inyectados; Totales mensuales verificados; Fracción de datos faltantes; Informe reproducible con datos sintéticos | intermedio | 120 |

**Producto integrador del módulo:** Serie de estación depurada, remuestreada y resumida con pandas, con pruebas de sus totales.

## Módulo 4 · Rejillas, coordenadas y mapas

Extiende el análisis a campos multidimensionales y a su representación cartográfica correcta.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-032](clase-032.md) | Conjuntos multidimensionales con xarray | DataArray y Dataset; Selección por etiquetas; Operaciones por dimensión; Apertura de múltiples archivos | intermedio | 60 |
| [MET-05-033](clase-033.md) | Convenciones CF y coordenadas de rejilla | Nombres estándar; Unidades y ejes; Rejillas rotadas y curvilíneas; Verificación de cumplimiento | intermedio | 60 |
| [MET-05-034](clase-034.md) | Proyecciones y reproyección cartográfica | Elipsoide y datum; Proyección UTM y Lambert; Transformación con pyproj; Distorsión en un país alargado | intermedio | 60 |
| [MET-05-035](clase-035.md) | Interpolación espacial y evaluación de errores | Vecino más cercano y bilineal; Distancia inversa; Validación dejando una estación fuera; Efecto de la topografía | intermedio | 60 |
| [MET-05-036](clase-036.md) | Regrillado y conservación de flujos | Cambio de resolución; Método conservativo de primer orden; Máscaras de tierra y mar; Extracción en puntos de estación | intermedio | 60 |
| [MET-05-037](clase-037.md) | Mapas con Cartopy | Costas y límites; Contornos y sombreado; Barbas de viento; Fuentes cartográficas abiertas | intermedio | 60 |
| [MET-05-038](clase-038.md) | Visualización responsable y accesible | Paletas seguras para daltonismo; Escalas honestas; Texto alternativo; Comunicación de incertidumbre en gráficos | intermedio | 60 |
| [MET-05-039](clase-039.md) | Climatologías y anomalías en rejillas | Agrupación por mes; Periodo de referencia; Anomalía absoluta y porcentual; Ponderación por área | intermedio | 60 |
| [MET-05-040](clase-040.md) | Topografía y datos ráster | Modelos digitales de elevación; Formato GeoTIFF; Muestreo en puntos; Corrección de temperatura por altura | intermedio | 60 |
| [MET-05-041](clase-041.md) | Datos vectoriales de cuencas y comunas | GeoPandas y geometrías; Límites administrativos; Cuencas de la DGA; Promedio zonal de un campo | intermedio | 60 |
| [MET-05-042](clase-042.md) | Caso integrador: campo de precipitación sobre Chile central | Recorte por región; Acumulado del evento sintético; Mapa accesible; Comparación con puntos de estación | intermedio | 120 |

**Producto integrador del módulo:** Mapa de un campo en rejilla recortado a Chile con proyección, leyenda y fuente declaradas.

## Módulo 5 · Datos abiertos, procedencia y gestión responsable

Conecta las herramientas con las fuentes reales y sus condiciones de uso, seguridad y publicación.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-043](clase-043.md) | Portales de datos de la DMC y la DGA | Catálogo de estaciones; Formatos de descarga; Metadatos de emplazamiento; Condiciones de uso | intermedio | 60 |
| [MET-05-044](clase-044.md) | Reanálisis ERA5 y Climate Data Store | Variables y niveles; Solicitudes por API; Volumen y colas de descarga; Diferencia entre reanálisis y observación | intermedio | 60 |
| [MET-05-045](clase-045.md) | Explorador Climático y repositorios del CR2 | Series compiladas de Chile; Productos grillados CR2MET; Acceso y cita; Comparación con fuentes originales | intermedio | 60 |
| [MET-05-046](clase-046.md) | Consumo de API y descargas robustas | Peticiones HTTP; Reintentos y límites de tasa; Sumas de verificación; Caché local | intermedio | 60 |
| [MET-05-047](clase-047.md) | Gestión de secretos y credenciales | Variables de entorno; Archivos excluidos del repositorio; Rotación de claves expuestas; Permisos mínimos | intermedio | 60 |
| [MET-05-048](clase-048.md) | Versionado de conjuntos de datos | Identificadores de versión; Huellas criptográficas; Archivos grandes y DVC; Registro de actualizaciones | intermedio | 60 |
| [MET-05-049](clase-049.md) | Procedencia, licencias y principios FAIR | Cadena de transformaciones; Licencias Creative Commons; Identificadores persistentes; Publicación en repositorios como Zenodo | intermedio | 60 |
| [MET-05-050](clase-050.md) | Imágenes satelitales en repositorios abiertos | Archivos de GOES en la nube; Nomenclatura de productos; Selección por canal y hora; Volumen de almacenamiento | intermedio | 60 |
| [MET-05-051](clase-051.md) | Caso integrador: descarga trazable de datos para una cuenca | Selección de estaciones; Script sin credenciales incrustadas; Manifiesto de archivos; Declaración de licencia | intermedio | 90 |

**Producto integrador del módulo:** Ficha FAIR y descarga automatizada documentada de un conjunto abierto, sin secretos en el código.

## Módulo 6 · Procesos por lotes y flujos ETL

Escala las operaciones anteriores a volúmenes grandes y ejecuciones repetidas.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-052](clase-052.md) | Cálculo diferido con Dask | Fragmentos y grafo de tareas; Ejecución en paralelo; Panel de diagnóstico; Límites de memoria | avanzado | 60 |
| [MET-05-053](clase-053.md) | Almacenamiento analítico con Parquet y bases de datos | Formato columnar; Particionado por año y estación; Consultas con DuckDB o SQL; Índices temporales | avanzado | 60 |
| [MET-05-054](clase-054.md) | Diseño de un proceso ETL de estaciones | Extracción, transformación y carga; Cargas idempotentes; Manejo de fallas parciales; Registro de eventos | avanzado | 60 |
| [MET-05-055](clase-055.md) | Automatización y ejecución programada | Interfaz de línea de comandos; Tareas programadas; Alertas internas de fallo; Monitoreo de frescura | avanzado | 60 |
| [MET-05-056](clase-056.md) | Acceso perezoso a grandes colecciones en la nube | Almacenamiento de objetos; Zarr remoto; Costo de transferencia; Estrategia de fragmentos | avanzado | 60 |
| [MET-05-057](clase-057.md) | Flujos de trabajo con dependencias declaradas | Grafo de etapas; Snakemake o Make; Reejecución selectiva; Parámetros externos | avanzado | 60 |
| [MET-05-058](clase-058.md) | Caso integrador: ETL diario de una red sintética | Ingesta de archivos nuevos; Banderas de calidad; Salida Parquet particionada; Reprocesamiento sin duplicados | avanzado | 120 |

**Producto integrador del módulo:** Flujo ETL de estaciones ejecutable de extremo a extremo con registro de fallas.

## Módulo 7 · Pruebas, empaquetado y entrega

Cierra el bloque convirtiendo scripts en software verificable y distribuible.

| Clase | Título | Contenidos | Nivel | Min |
|---|---|---|---|:-:|
| [MET-05-059](clase-059.md) | Pruebas automáticas con pytest | Casos conocidos y tolerancias; Datos de prueba pequeños; Casos límite; Cobertura de código | avanzado | 60 |
| [MET-05-060](clase-060.md) | Pruebas de calidad de datos | Contratos de esquema; Rangos y completitud; Detección de cambios en la fuente; Reporte automático | avanzado | 60 |
| [MET-05-061](clase-061.md) | Depuración, registros y rendimiento | Depurador interactivo; Módulo logging; Perfilado de tiempo y memoria; Mensajes de error útiles | avanzado | 60 |
| [MET-05-062](clase-062.md) | Integración continua para análisis científicos | Flujos de GitHub Actions; Instalación desde el bloqueo; Ejecución de pruebas; Formato y análisis estático | avanzado | 60 |
| [MET-05-063](clase-063.md) | Estructura y empaquetado de un proyecto | Carpeta src y módulos; Metadatos de distribución; Versionado semántico; Licencia y README | avanzado | 60 |
| [MET-05-064](clase-064.md) | Interfaz de línea de comandos y configuración | Argumentos con argparse; Archivo de configuración; Códigos de salida; Ayuda al usuario | avanzado | 60 |
| [MET-05-065](clase-065.md) | Documentación de usuario y revisión de código | Ejemplos ejecutables; Referencia de la API; Solicitudes de cambio en Git; Lista de revisión | avanzado | 60 |
| [MET-05-066](clase-066.md) | Caso integrador: publicar un paquete meteorológico en Python | Funciones de humedad y viento; Pruebas y documentación; Instalación limpia; Revisión entre pares | avanzado | 180 |

**Producto integrador del módulo:** Paquete Python meteorológico instalable con pruebas, documentación e integración continua.

## 🧪 Recursos del bloque

- [Laboratorios del programa](../../LABORATORIOS.md)
- [Rutas por rol](../../rutas/RUTAS.md)
- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)

