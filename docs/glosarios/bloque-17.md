<div align="center">

# 🧱 Bloque 17 · Verificación, postproceso y pronóstico probabilístico

**Meteorología, Clima y Riesgo de Desastres · glosarios**

[🏠 Inicio](../../README.md) · [📖 Glosarios](../../docs/GLOSARIO.md) · [📘 Simple](../../docs/GLOSARIO_SIMPLE.md) · [📕 Técnico](../../docs/GLOSARIO_TECNICO.md) · [📋 Índice de clases](../../curriculo/INDICE.md)

</div>

---

[← Bloque 16](bloque-16.md) · [📖 Todos los glosarios](../GLOSARIO.md) · [Clases del bloque](../../curriculo/bloque-17/README.md) · [Bloque 18 →](bloque-18.md)

**67 términos** del bloque.

> [!IMPORTANT]
> **Material de estudio, no fuente oficial.** Las definiciones orientan el aprendizaje; para citar, consulta el [Vocabulario Meteorológico Internacional (OMM-N.° 182)](https://wmo.int/), la normativa vigente o la bibliografía del programa. Elaboradas con asistencia de IA; pendientes de revisión experta.


| Término | En simple | Inglés | Clases |
|---|---|---|---|
| [**agudeza**](letra-a.md#agudeza) | Cuánto se atreve un pronóstico a alejarse de lo habitual. | *sharpness* | [MET-17-002](../../curriculo/bloque-17/clase-002.md), [MET-17-024](../../curriculo/bloque-17/clase-024.md) |
| [**atributos de calidad**](letra-a.md#atributos-de-calidad) | Distintos aspectos que hacen bueno a un pronóstico. | *forecast quality attributes* | [MET-17-002](../../curriculo/bloque-17/clase-002.md) |
| [**bootstrap**](letra-b.md#bootstrap) | Repetir muchas veces un sorteo con los mismos datos para saber cuánto podría variar un resultado. | *bootstrap* | [MET-17-018](../../curriculo/bloque-17/clase-018.md) |
| [**calibración de probabilidades**](letra-c.md#calibración-de-probabilidades) | Ajustar las probabilidades para que coincidan con lo que de verdad ocurre. | *probability calibration* | [MET-17-039](../../curriculo/bloque-17/clase-039.md) |
| [**conjunto de prueba**](letra-c.md#conjunto-de-prueba) | Datos guardados aparte para evaluar al final, sin haberlos usado antes. | *test set* | — |
| [**corrección de sesgo**](letra-c.md#corrección-de-sesgo) | Restar o ajustar el error que un modelo repite. | *bias correction* | — |
| [**CRPS**](letra-c.md#crps) | Error de un pronóstico que entrega toda una gama de valores posibles. | *continuous ranked probability score* | [MET-17-026](../../curriculo/bloque-17/clase-026.md), [MET-17-040](../../curriculo/bloque-17/clase-040.md) |
| [**cuantil**](letra-c.md#cuantil) | Valor que deja por debajo una proporción dada de los datos. | *quantile* | [MET-17-042](../../curriculo/bloque-17/clase-042.md) |
| [**curva ROC**](letra-c.md#curva-roc) | Gráfico que muestra si un pronóstico separa bien los casos con y sin evento. | *relative operating characteristic* | [MET-17-025](../../curriculo/bloque-17/clase-025.md) |
| [**desviación estándar**](letra-d.md#desviación-estándar) | Medida de cuánto se apartan normalmente los datos de su promedio. | *standard deviation* | — |
| [**diagrama de fiabilidad**](letra-d.md#diagrama-de-fiabilidad) | Gráfico que compara las probabilidades anunciadas con lo que ocurrió. | *reliability diagram* | — |
| [**diagrama de Taylor**](letra-d.md#diagrama-de-taylor) | Gráfico que resume en un punto cuánto se parece un modelo a las observaciones. | *Taylor diagram* | — |
| [**discriminación**](letra-d.md#discriminación) | Capacidad de dar señales distintas cuando el evento va a ocurrir y cuando no. | *discrimination* | [MET-17-002](../../curriculo/bloque-17/clase-002.md), [MET-17-025](../../curriculo/bloque-17/clase-025.md) |
| [**dispersión del conjunto**](letra-d.md#dispersión-del-conjunto) | Cuánto difieren entre sí las simulaciones de un conjunto. | *ensemble spread* | — |
| [**distribución gamma**](letra-d.md#distribución-gamma) | Curva de probabilidad para cantidades positivas y asimétricas, como la lluvia acumulada. | *gamma distribution* | — |
| [**doble penalización**](letra-d.md#doble-penalización) | Castigar dos veces una lluvia bien prevista pero corrida de lugar. | *double penalty* | [MET-17-031](../../curriculo/bloque-17/clase-031.md) |
| [**eficiencia de Nash-Sutcliffe**](letra-e.md#eficiencia-de-nash-sutcliffe) | Un puntaje de cuánto mejor predice un modelo de río que usar el promedio observado. | *Nash-Sutcliffe efficiency* | — |
| [**EMOS**](letra-e.md#emos) | Método que convierte un conjunto de simulaciones en probabilidades mejor ajustadas. | *ensemble model output statistics* | [MET-17-040](../../curriculo/bloque-17/clase-040.md), [MET-17-041](../../curriculo/bloque-17/clase-041.md) |
| [**error absoluto medio**](letra-e.md#error-absoluto-medio) | Promedio de cuánto se equivoca un pronóstico, sin importar el signo. | *mean absolute error* | — |
| [**fiabilidad**](letra-f.md#fiabilidad) | Que cuando se dice 30 por ciento, el evento ocurra cerca de 3 de cada 10 veces. | *reliability* | — |
| [**FSS**](letra-f.md#fss) | Puntaje que acepta pequeños desplazamientos al comparar mapas de lluvia. | *Fractions Skill Score* | [MET-17-032](../../curriculo/bloque-17/clase-032.md), [MET-17-035](../../curriculo/bloque-17/clase-035.md) |
| [**fuga de información**](letra-f.md#fuga-de-información) | Cuando el modelo ve sin querer datos que no tendría en la vida real. | *data leakage* | — |
| [**función de pérdida**](letra-f.md#función-de-pérdida) | Número que mide cuánto se equivoca el modelo y que se intenta reducir. | *loss function* | [MET-17-042](../../curriculo/bloque-17/clase-042.md) |
| [**hindcast**](letra-h.md#hindcast) | Pronóstico hecho ahora para fechas pasadas, usado para saber qué tan bien funciona un modelo. | *hindcast* | — |
| [**histograma de rango**](letra-h.md#histograma-de-rango) | Gráfico que muestra dónde cae la observación respecto de los miembros de un conjunto. | *rank histogram* | — |
| [**incertidumbre de fase**](letra-i.md#incertidumbre-de-fase) | Duda sobre cuándo llegará un fenómeno o dónde estará en cada hora. | *timing uncertainty* | — |
| [**índice de éxito crítico**](letra-i.md#índice-de-éxito-crítico) | Proporción de aciertos sin contar las veces en que no se esperaba ni ocurrió nada. | *critical success index* | [MET-17-015](../../curriculo/bloque-17/clase-015.md) |
| [**intervalo de confianza**](letra-i.md#intervalo-de-confianza) | Rango calculado que expresa la incertidumbre de una estimación. | *confidence interval* | — |
| [**línea base**](letra-l.md#línea-base) | Método sencillo que sirve de vara mínima para juzgar uno complejo. | *baseline* | [MET-17-052](../../curriculo/bloque-17/clase-052.md) |
| [**línea base ingenua**](letra-l.md#línea-base-ingenua) | La predicción más simple contra la que se compara un modelo. | *naive baseline* | — |
| [**mapeo de cuantiles**](letra-m.md#mapeo-de-cuantiles) | Ajustar los valores del modelo para que se repartan como los observados. | *quantile mapping* | [MET-17-037](../../curriculo/bloque-17/clase-037.md) |
| [**media móvil**](letra-m.md#media-móvil) | Promedio que se va desplazando en el tiempo para suavizar los altibajos de una serie. | *moving average* | [MET-17-037](../../curriculo/bloque-17/clase-037.md) |
| [**modelo costo-pérdida**](letra-m.md#modelo-costo-pérdida) | Cálculo simple para decidir si conviene protegerse según la probabilidad de un evento. | *cost-loss model* | [MET-17-045](../../curriculo/bloque-17/clase-045.md) |
| [**modelo generativo**](letra-m.md#modelo-generativo) | Modelo que produce ejemplos nuevos y plausibles parecidos a los reales. | *generative model* | — |
| [**MOS**](letra-m.md#mos) | Ajuste que aprende la relación entre lo que dice el modelo y lo que mide la estación. | *model output statistics* | [MET-17-036](../../curriculo/bloque-17/clase-036.md) |
| [**paradoja de la acción preventiva**](letra-p.md#paradoja-de-la-acción-preventiva) | Cuando actuar bien evita el daño y el aviso parece exagerado. | *preparedness paradox* | [MET-17-047](../../curriculo/bloque-17/clase-047.md) |
| [**persistencia**](letra-p.md#persistencia) | Suponer que el tiempo seguirá como está ahora. | *persistence forecast* | [MET-17-004](../../curriculo/bloque-17/clase-004.md), [MET-17-028](../../curriculo/bloque-17/clase-028.md) |
| [**postprocesamiento estadístico**](letra-p.md#postprocesamiento-estadístico) | Corregir la salida de un modelo usando sus errores pasados. | *statistical post-processing* | [MET-17-036](../../curriculo/bloque-17/clase-036.md) |
| [**probabilidad de detección**](letra-p.md#probabilidad-de-detección) | De todos los eventos que ocurrieron, qué parte se había pronosticado. | *probability of detection* | [MET-17-014](../../curriculo/bloque-17/clase-014.md) |
| [**promediado bayesiano de modelos**](letra-p.md#promediado-bayesiano-de-modelos) | Mezcla varios pronósticos dando más peso a los que han funcionado mejor. | *Bayesian model averaging* | [MET-17-041](../../curriculo/bloque-17/clase-041.md) |
| [**pronóstico de referencia**](letra-p.md#pronóstico-de-referencia) | Pronóstico muy simple que sirve para saber si otro aporta algo. | *reference forecast* | — |
| [**pronóstico por conjuntos**](letra-p.md#pronóstico-por-conjuntos) | Muchas simulaciones algo distintas para ver qué resultados son posibles y probables. | *ensemble forecast* | — |
| [**pronóstico por terciles**](letra-p.md#pronóstico-por-terciles) | Pronóstico que reparte probabilidades entre bajo lo normal, normal y sobre lo normal. | *tercile forecast* | — |
| [**publicación de desempeño**](letra-p.md#publicación-de-desempeño) | Informar con honestidad cuánto acierta y falla el producto. | *performance reporting* | — |
| [**puntaje de Brier**](letra-p.md#puntaje-de-brier) | Mide el error de los pronósticos dados como probabilidades; cuanto menor, mejor. | *Brier score* | [MET-17-022](../../curriculo/bloque-17/clase-022.md), [MET-17-023](../../curriculo/bloque-17/clase-023.md) |
| [**puntaje de habilidad**](letra-p.md#puntaje-de-habilidad) | Número que dice cuánto mejora un pronóstico respecto de uno muy simple. | *skill score* | [MET-17-032](../../curriculo/bloque-17/clase-032.md) |
| [**puntaje propio**](letra-p.md#puntaje-propio) | Forma de calificar que premia al pronosticador por decir lo que realmente cree. | *proper scoring rule* | [MET-17-022](../../curriculo/bloque-17/clase-022.md) |
| [**raíz del error cuadrático medio**](letra-r.md#raíz-del-error-cuadrático-medio) | Error típico que castiga más las equivocaciones grandes. | *root mean square error* | — |
| [**razón costo-pérdida**](letra-r.md#razón-costo-pérdida) | La comparación entre lo que cuesta protegerse y lo que se perdería sin protección. | *cost-loss ratio* | [MET-17-045](../../curriculo/bloque-17/clase-045.md) |
| [**razón de falsas alarmas**](letra-r.md#razón-de-falsas-alarmas) | De todas las veces que se anunció un evento, qué parte no ocurrió. | *false alarm ratio* | [MET-17-014](../../curriculo/bloque-17/clase-014.md) |
| [**rechazo correcto**](letra-r.md#rechazo-correcto) | Caso en que no se anunció el evento y efectivamente no ocurrió. | *correct rejection* | — |
| [**reducción de escala**](letra-r.md#reducción-de-escala) | Pasar de información de poca resolución a detalles propios de un lugar. | *downscaling* | [MET-17-038](../../curriculo/bloque-17/clase-038.md) |
| [**representatividad**](letra-r.md#representatividad) | Hasta qué distancia y para qué usos lo medido en un punto vale también alrededor. | *representativeness* | — |
| [**resolución probabilística**](letra-r.md#resolución-probabilística) | Capacidad de distinguir situaciones en que el evento es más o menos frecuente. | *forecast resolution* | — |
| [**río atmosférico**](letra-r.md#río-atmosférico) | Franja larga y angosta de aire muy cargado de vapor. | *atmospheric river* | [MET-17-035](../../curriculo/bloque-17/clase-035.md) |
| [**señal forzada**](letra-s.md#señal-forzada) | La parte de un cambio del clima que se debe a causas externas, como los gases emitidos, y no al azar natural. | *forced signal* | — |
| [**sesgo de frecuencia**](letra-s.md#sesgo-de-frecuencia) | Compara cuántas veces se anuncia un evento con cuántas ocurre. | *frequency bias* | [MET-17-013](../../curriculo/bloque-17/clase-013.md) |
| [**sesgo de pronóstico**](letra-s.md#sesgo-de-pronóstico) | Tendencia a pronosticar sistemáticamente de más o de menos. | *forecast bias* | — |
| [**sobreajuste**](letra-s.md#sobreajuste) | El modelo aprende de memoria los ejemplos y falla con casos nuevos. | *overfitting* | [MET-17-039](../../curriculo/bloque-17/clase-039.md) |
| [**subdispersión**](letra-s.md#subdispersión) | El conjunto de simulaciones varía demasiado poco y parece más seguro de lo que debería. | *underdispersion* | [MET-17-030](../../curriculo/bloque-17/clase-030.md) |
| [**tabla de contingencia**](letra-t.md#tabla-de-contingencia) | Cuadro que cuenta aciertos, fallas y falsas alarmas. | *contingency table* | — |
| [**tasa base**](letra-t.md#tasa-base) | Con qué frecuencia ocurre algo en general, antes de mirar cualquier pronóstico o señal. | *base rate* | [MET-17-013](../../curriculo/bloque-17/clase-013.md), [MET-17-015](../../curriculo/bloque-17/clase-015.md), [MET-17-020](../../curriculo/bloque-17/clase-020.md) |
| [**tasa de falsa detección**](letra-t.md#tasa-de-falsa-detección) | De las veces que no ocurrió nada, en cuántas se anunció igual. | *probability of false detection* | [MET-17-014](../../curriculo/bloque-17/clase-014.md) |
| [**validación cruzada**](letra-v.md#validación-cruzada) | Probar un modelo con datos que no usó para ajustarse, repitiendo por turnos. | *cross-validation* | — |
| [**valor de un pronóstico**](letra-v.md#valor-de-un-pronóstico) | Beneficio que obtiene alguien al usar un pronóstico para decidir. | *forecast value* | — |
| [**verificación de pronósticos**](letra-v.md#verificación-de-pronósticos) | Comparar lo que se pronosticó con lo que realmente ocurrió, para saber qué tan bueno fue. | *forecast verification* | — |
| [**verificación por objetos**](letra-v.md#verificación-por-objetos) | Comparar zonas de lluvia como figuras: su tamaño, forma y posición. | *object-based verification* | [MET-17-033](../../curriculo/bloque-17/clase-033.md) |

## Siglas del bloque

**CRPS** (Puntuación de probabilidad por rangos continua), **EPS** (Sistema de predicción por conjuntos), **GEFS** (Sistema de Pronóstico Global por Conjuntos), **GloFAS** (Sistema Global de Alerta de Inundaciones), **MAE** (Error absoluto medio), **MOS** (Estadísticas de salida de modelos), **QPF** (Pronóstico cuantitativo de precipitación), **RMSE** (Raíz del error cuadrático medio), **ROC** (Característica operativa del receptor)
