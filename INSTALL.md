# Instalación

No necesitas instalar nada para estudiar: las clases son Markdown y se leen en GitHub o en cualquier editor.

## Para ejecutar las herramientas

Requisito: **Python 3.11 o superior**. No hay dependencias externas.

```bash
git clone https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program.git
```

```bash
cd meteorology-climate-disaster-risk-program
```

```bash
python3 herramientas/validar_curriculo.py
```

En Windows usa `py` en lugar de `python3`. Con [uv](https://docs.astral.sh/uv/) también funciona `uv run python herramientas/validar_curriculo.py`.

## Leer sin conexión

Cualquier visor de Markdown con soporte de Mermaid y fórmulas (por ejemplo VS Code con la vista previa integrada) muestra las clases con sus esquemas y ecuaciones.

## Reconstruir el currículo

Si editas los datos de `datos/`:

```bash
python3 herramientas/construir.py
```

```bash
python3 herramientas/generar_svg.py
```
