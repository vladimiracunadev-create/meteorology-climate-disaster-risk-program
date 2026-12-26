# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). El programa no tendrá versión estable (1.0.0) sin revisión humana cualificada.

## [Sin publicar] · propuesta pendiente de aprobación

La versión sigue siendo 0.1.0 hasta que se apruebe la planificación y la cantidad de clases.

### Añadido
- Propuesta de programa en 6 etapas, 27 bloques y 165 módulos, con 1.711 fichas de plan: módulo, nivel, duración, prerrequisitos y entre 3 y 6 contenidos específicos por clase.
- Constructor `herramientas/construir.py`, que valida los datos de `datos/` y genera el índice, el catálogo, las fichas, el programa, el glosario, la bibliografía, el mapeo y las cifras del README.
- [Estándar de clase](docs/ESTANDAR_DE_CLASE.md) y clase modelo desarrollada (MET-03-039, ecuación de Clausius-Clapeyron).
- Bibliografía cerrada de 82 referencias citables.
- Pie del README con estrellas, forks y seguidores.
- Archivos AGENTS, INSTALL, DATA_LICENSES, ASSET_LICENSES, THIRD_PARTY_NOTICES, TRADEMARKS y LICENSING_AUDIT.

- Glosarios profesionales generados desde `datos/glosario/`: simple, técnico, magnitudes y unidades, conceptos frente a frente, se suelen confundir, inglés–español con falsos amigos, siglas por ámbito, instituciones, diccionario por letra y por bloque, con enlace a las clases; figura `assets/glosarios.svg`.
- Prerrequisitos entre bloques (`MET-BB-NNN`) y revisión pedagógica de los prerrequisitos de todas las clases.

### Cambiado
- Orden pedagógico corregido: la programación pasa a la etapa 1, la radiación tiene bloque propio y se fusionaron los temas repetidos entre bloques.
- Las 950 guías anteriores quedan archivadas en `auditoria/edicion_950_curriculo/` y cada una tiene un destino único, enlazado desde su clase nueva.
- Las rutas por rol pasan de 15 a 20. Se actualizaron los laboratorios, la matriz de competencias y la documentación.

## [0.1.0] - 2026-12-25 · borrador público

### Añadido
- Publicación inicial en GitHub con validación continua en Python 3.11 y 3.13.
- Documentación profesional: README, [Empieza aquí](docs/EMPIEZA-AQUI.md), [programa completo](docs/PROGRAMA.md), [alcance y estado](docs/ALCANCE_Y_ESTADO.md), guías del estudiante y del formador, glosario, FAQ, arquitectura y validación.
- Ocho figuras SVG accesibles generadas desde el catálogo (`herramientas/generar_svg.py`).
- Validador de enlaces y SVG (`herramientas/validar_documentacion.py`).
- Archivos de comunidad: contribución, código de conducta, seguridad, soporte, hoja de ruta, cita y plantillas de issues y pull requests.
- Licencias: contenido CC BY-NC-SA 4.0 y código MIT.

### Contenido de partida (13-10-2026)
- 950 guías de clase en 20 bloques: 400 originales con manifiesto SHA-256 y 550 de ampliación.
- 25 laboratorios, 15 rutas por rol, 15 simulacros de mesa, 12 guías por amenaza, rúbrica y matriz de competencias.
