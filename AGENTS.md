# AGENTS.md

Instrucciones para agentes de IA (Claude Code, Codex, Gemini CLI u otros) que trabajen en este repositorio.

## Contexto

Currículo abierto en español de meteorología, clima y riesgo de desastres, con foco en Chile. El contenido es **educativo**: nunca debe parecer un pronóstico, alerta u orden oficial.

## Fuente de verdad y salidas generadas

| Editar | No editar a mano (se genera) |
|---|---|
| `datos/programa.json`, `datos/plan/**`, `datos/clases/**`, `datos/bibliografia.json`, `datos/glosario/**` | `curriculo/**`, `docs/PROGRAMA.md`, `docs/GLOSARIO*.md`, `docs/glosarios/**`, `fuentes/BIBLIOGRAFIA.md`, `auditoria/MAPEO_950.md` |
| `herramientas/*.py` | `assets/*.svg` (los produce `generar_svg.py`) |
| Documentos de `docs/` no listados arriba, `README.md` y archivos raíz | `auditoria/edicion_950_curriculo/**` y `auditoria/linea_base_400/**` (archivo histórico intocable) |

## Comandos

```bash
python3 herramientas/construir.py
```

```bash
python3 herramientas/construir.py --check
```

```bash
python3 herramientas/generar_svg.py
```

```bash
python3 herramientas/validar_curriculo.py
```

```bash
python3 -m unittest discover -s herramientas/tests -v
```

```bash
python3 herramientas/validar_documentacion.py
```

Todo usa la biblioteca estándar de Python 3.11+.

## Reglas

- No redactes clases sin que el plan del bloque esté aprobado; respeta el [estándar de clase](docs/ESTANDAR_DE_CLASE.md).
- Sigue el [prompt maestro](docencia/PROMPT_MAESTRO.md) y la clase modelo `datos/EJEMPLO_CLASE.json`.
- Cita solo IDs de `datos/bibliografia.json`; para añadir una referencia, agrégala allí con cita completa y verificable.
- No inventes datos, eventos ni estadísticas; rotula los datos sintéticos.
- Las cifras de README, About y figuras salen del catálogo.
- Commits en español; el CI debe quedar en verde.
