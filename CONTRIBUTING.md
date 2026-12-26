# Guía de contribución

Gracias por ayudar a mejorar este programa.

## Qué se necesita más

1. Revisión científica por especialidad (física atmosférica, sinóptica, hidrología, climatología, gestión del riesgo).
2. Ecuaciones, problemas resueltos y referencias académicas para las clases.
3. Laboratorios con datos históricos abiertos y licencia clara.
4. Verificación de enlaces oficiales y de vigencia de protocolos.
5. Versiones accesibles y en lenguaje claro.

## Reglas editoriales

- **Edita los datos, no el Markdown generado.** El plan vive en `datos/plan/`, las clases desarrolladas en `datos/clases/`, los glosarios en `datos/glosario/` y la bibliografía en `datos/bibliografia.json`; `curriculo/`, `docs/PROGRAMA.md`, `docs/GLOSARIO.md` y las cifras del README se regeneran con `python3 herramientas/construir.py`.
- Redacta clases según el [estándar de clase](docs/ESTANDAR_DE_CLASE.md) y cita solo IDs de la bibliografía.
- **No edites el archivo histórico** `auditoria/edicion_950_curriculo/`: sus 400 fichas originales se verifican por SHA-256 y el CI fallará.
- Rotula todo dato sintético como **SINTÉTICO**.
- Ningún texto puede parecer una alerta, aviso u orden oficial, ni imitar la identidad de un organismo.
- Cita autor, versión, fecha y URL. Sin fuente verificable, marca la afirmación como pendiente.
- No edites las figuras de `assets/` a mano: regéneralas.

## Flujo

1. Abre un issue con la plantilla adecuada.
2. Crea una rama desde `main`.
3. Ejecuta las validaciones:

```bash
python3 herramientas/construir.py --check
```

```bash
python3 herramientas/validar_curriculo.py
```

```bash
python3 -m unittest discover -s herramientas/tests -v
```

```bash
python3 herramientas/generar_svg.py
```

```bash
python3 herramientas/validar_documentacion.py
```

4. Abre un pull request describiendo qué cambia y con qué fuentes.

Al contribuir aceptas que tu aporte se publique bajo [CC BY-NC-SA 4.0](LICENSE-CONTENT.md) (contenido) o [MIT](LICENSE) (código), y te comprometes con el [código de conducta](CODE_OF_CONDUCT.md).
