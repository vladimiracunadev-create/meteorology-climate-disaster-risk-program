# Auditoría curricular de 950 clases

**Fecha de generación:** 2026-10-13 · **Versión:** propuesta curricular para revisión editorial (no acreditada).

## Método comprobable

1. Se leyó `curriculo/catalogo.json` de la versión original y se preservaron 400 títulos y archivos sin modificar su texto. Copias de los inventarios y documentos reemplazados se guardaron en `auditoria/linea_base_400/`.
2. Se añadieron 550 temas identificados de manera explícita y asignados a los 20 bloques. No se añadieron bloques ni semestres ni horas obligatorias.
3. Se revisó por software unicidad de 950 IDs, 950 títulos normalizados, existencia de rutas, 20 bloques, y 400+550 de procedencia. El manifiesto `auditoria/MANIFIESTO_SHA256_ORIGINALES.json` permite comprobar posteriormente la integridad de las fichas originales mediante SHA-256.
4. Se crearon 550 **guías** nuevas con propósitos, prerrequisitos, contenido, ejercicio, producto evaluable, rúbrica y consideraciones de seguridad.
5. Se añadieron una matriz de competencias, rutas, simulaciones, referencias y un verificador automático. Fuentes meteorológicas principales: OMM 1083 (2023), OMM BIP-M, OMM Early Warnings for All y SENAPRED Plan Familia Preparada.

## Hallazgos críticos

- El ZIP de origen contenía 400 fichas estructuradas, no 400 capítulos exhaustivos. Esta versión contiene 950 fichas estructuradas y **no 950 manuales desarrollados**.
- El aumento de 550 temas es una decisión editorial para cubrir nuevas materias. La cantidad **no** significa cumplimiento acreditado del BIP-M ni equivalencia universitaria.
- El detector de duplicados revisa textos de títulos normalizados. **No** garantiza ausencia de solapamientos semánticos: se requiere un revisor científico por especialidad.
- No se hizo validación empírica de cada laboratorio con estaciones reales ni revisión jurídica de cada protocolo. Los ejercicios son docentes y los protocolos oficiales deben contrastarse antes de usarse.
- Rutas por rol son itinerarios de aprendizaje, no habilitaciones laborales.

## Siguientes controles antes de una publicación estable

- Validar correspondencia clase ↔ requisitos del BIP-M y BIP-MT por una persona competente en meteorología.
- Desarrollar libros de clase con ecuaciones, problemas resueltos, soluciones, referencias académicas específicas y revisión de pares.
- Verificar vigencia de cada enlace SENAPRED/DMC/SHOA/DGA/SERNAGEOMIN y pasar revisión de accesibilidad e inclusión.
- Probar los ejercicios con datos históricos reales, reproducibilidad de notebooks y registro de licencias.
- Validar planes de simulacros con responsables institucionales antes de cualquier práctica presencial.

## Propuesta de reorganización (25-12-2026, pendiente de aprobación)

- Las 950 guías de esta edición se archivaron en [`edicion_950_curriculo/`](edicion_950_curriculo/) sin cambios; las 400 originales siguen verificándose por SHA-256.
- El programa se reordenó en 27 bloques y 6 etapas con módulos. Cada guía anterior tiene un único destino en el plan nuevo ([mapeo](MAPEO_950.md)) y queda enlazada desde esa clase.
- Problemas corregidos: programación tardía (bloque 11) frente a su uso previo, radiación dispersa en varios bloques, temas repetidos entre bloques (humedad, ríos atmosféricos, olas de calor, verificación) y texto de plantilla repetido entre clases.
