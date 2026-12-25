# Guía de contribución

Gracias por ayudar a mejorar este programa.

## Qué se necesita más

1. Revisión científica por especialidad (física atmosférica, sinóptica, hidrología, climatología, gestión del riesgo).
2. Ecuaciones, problemas resueltos y referencias académicas para las clases.
3. Laboratorios con datos históricos abiertos y licencia clara.
4. Verificación de enlaces oficiales y de vigencia de protocolos.
5. Versiones accesibles y en lenguaje claro.

## Reglas editoriales

- **No edites las 400 fichas originales** listadas en `auditoria/MANIFIESTO_SHA256_ORIGINALES.json`: el CI fallará. Amplía en archivos nuevos (por ejemplo `AMPLIACION_950.md`) o propón un cambio de línea base en un issue.
- Rotula todo dato sintético como **SINTÉTICO**.
- Ningún texto puede parecer una alerta, aviso u orden oficial, ni imitar la identidad de un organismo.
- Cita autor, versión, fecha y URL. Sin fuente verificable, marca la afirmación como pendiente.
- Si cambias el catálogo, mantén sincronizados `catalogo.json` y `catalogo.csv`.
- No edites las figuras de `assets/` a mano: regéneralas.

## Flujo

1. Abre un issue con la plantilla adecuada.
2. Crea una rama desde `main`.
3. Ejecuta las validaciones:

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
