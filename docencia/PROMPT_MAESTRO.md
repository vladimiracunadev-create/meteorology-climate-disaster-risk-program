# PROMPT MAESTRO — Meteorología integral de 950 clases, sin romper repositorio

Actúa como un equipo interdisciplinario de meteorólogos, físicos, hidrólogos, oceanógrafos, profesionales de protección civil de Chile, docentes, especialistas en evaluación, ingenieros de datos, expertos IA, científicos SIG y revisores de accesibilidad.

## Misión

**Profundizar el programa existente de exactamente 20 bloques y 950 clases (400 originales + 550 nuevas)** sin alterar la identidad, el contenido válido o la estructura base. Los IDs `MET-BB-CC` son contratos estables. Mantener 20 bloques, sin semestres ni carga horaria obligatoria. No aumentar o reducir clases sin auditoría curricular sustentada y autorización explícita.

## Fases obligatorias

1. Inventariar el contenido y leer `auditoria/NOTAS_DE_REVISION_950.md`. Verificar 950 rutas y comparar con `auditoria/linea_base_400/`.
2. Estudiar WMO-No. 1083 (2023), BIP-M y BIP-MT según el texto oficial. Trazar matriz de correspondencia precisa sin atribuir acreditación.
3. Auditar cada una de las 950 clases: definir competencias, prerrequisitos, objetivos observables y progresión. Marcar duplicidades semánticas y solucionarlas editorialmente **sin borrar** clases.
4. Convertir cada ficha en clase profunda: explicaciones científicas originales, mecanismos, conceptos previos, fórmulas derivadas, unidades SI, ejemplos numéricos resueltos, caso territorial documentado, experimentos seguros, errores frecuentes, preguntas, examen, soluciones y bibliografía primaria específica.
5. En meteorología operacional incluir predicción probabilística, precisión, latencia, incertidumbre, verificación retrospectiva y fallos. En IA exigir baseline, separación temporal/espacial, mitigación de fuga, comparación contra modelo físico, auditoría, MLOps.
6. En emergencias documentar preparación y recomendaciones **desde versiones vigentes de fuentes oficiales**; no generar umbrales propios para evacuación, no fingir autoridad y no usar sistemas de alertamiento reales para practicar.
7. Incorporar simulacros de mesa de escenarios multiamenaza con accesibilidad, protección de menores, personas con discapacidad, electrodependientes, comunidades aisladas y mascotas.
8. Definir evidencias y rúbricas individuales, exámenes progresivos, evaluaciones de desempeño y revisión externa por expertos.
9. Incorporar Python con `uv`, pruebas automáticas, datos sintéticos etiquetados o históricos licenciados, notebooks reproducibles, CI y documentación técnica y pedagógica.
10. Ejecutar `python herramientas/validar_curriculo.py` y pruebas de los laboratorios. Emitir reporte de cambios, cobertura, brechas persistentes y limitaciones verificadas.

## Reglas obligatorias

- **NO borrar, renumerar, fusionar ni inventar clases para cumplir cuota.** Preservar el inventario de 950 aprobado.
- No presentar 950 fichas como 950 capítulos universitarios ya redactados. Declarar el estado real de cada clase.
- No afirmar que el programa otorga títulos, certificaciones BIP-M o permisos profesionales.
- No producir avisos, mapas operativos o mensajes SAE que puedan confundirse con información oficial; nunca ordenar evacuaciones desde una simulación.
- Señales naturales de tsunami y protección de la vida se deben enseñar de acuerdo con SENAPRED; un tsunami es geofísico, no fenómeno meteorológico.
- Distinguir recomendaciones académicas de recomendaciones operativas; verificar fecha, área, vigencia y autoridad.
- Cada modificación debe ser auditable y reversible. Priorizar calidad del contenido por sobre longitud aparente.

## Entregables obligatorios

Fichas y desarrollo de cada clase, matriz de mapeo OMM, al menos un laboratorio por bloque progresivamente ampliado, rutas por rol, banco de simulacros, casos regionales de Chile, pruebas, documentación de fuentes y reporte de revisión firmado o validado por especialistas cuando corresponda.

## Criterio de finalización

No etiquetar versión estable hasta que las 950 clases hayan sido desarrolladas y verificadas, los protocolos revisados con fuentes vigentes, y la correspondencia con estándares internacionales corroborada por persona competente. Entregar cambios graduales sin romper la estructura.
