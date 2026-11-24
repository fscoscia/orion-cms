# Proposal

## Why

En la segunda prueba del MCP en Intervita, un asistente nuevo acertó todo a la primera, pero
dijo que le faltó saber el formato exacto de `fields`: la descripción de `page_create_draft`
y `page_update_draft` solo dice "Field names and their new values". No aclara que `title` y
`slug` van dentro de `fields`, ni que un cuerpo es una lista de `{"type", "value"}`. Lo dedujo
leyendo `page_get` y `schema`; un asistente menos cuidadoso adivinaría o pediría ayuda.

## What Changes

- La descripción del argumento `fields` de las herramientas de escritura de páginas dice
  que son nombres de campo con su valor, que el título y el slug van ahí, y que un campo de
  cuerpo es una lista de bloques `{"type": <nombre del bloque>, "value": {...}}`, con un
  ejemplo mínimo.
- En `schema`, el campo de cuerpo de cada tipo de página indica su forma (`input`: lista de
  `{type, value}`, con un ejemplo con el primer bloque del cuerpo), como ya lo hace el texto
  enriquecido.
- Sin cambios de comportamiento, de modelos ni de contenido guardado.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `mcp-server`: la herramienta de esquema y las herramientas de escritura de páginas
  describen la forma de `fields` y del cuerpo.

## Impact

- Código: `src/orion/mcp/tools_write.py` (descripciones) y `src/orion/mcp/tools_site.py`
  (campo de cuerpo en `schema`).
- Docs: nota en `docs/guias/usar-el-mcp.md` y `CHANGELOG.md`.
- Aditivo y sin dependencias nuevas; las cadenas de las herramientas no se traducen, como
  el resto de la salida del MCP.
- Fuera de alcance, comprobado: la diferencia `total: 17` frente a 18 ítems de `page_tree` no
  se reproduce (hoy `total` y la lista coinciden: 18), y el `image` nulo de un hero vacío es
  el valor de Wagtail para ese bloque, que no se sabe si el editor guarda igual.
