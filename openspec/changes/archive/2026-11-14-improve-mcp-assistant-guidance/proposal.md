# Proposal

## Why

Se probó el MCP local de Orion en el sitio de Intervita con un asistente nuevo, sin contexto
previo: creó y editó un borrador a la primera, pero solo porque probó el formato de los
campos con formato y descubrió por ensayo que `page_update_draft` reemplaza todo el cuerpo.
El `AGENTS.md` del proyecto solo enlaza la guía del MCP, que el asistente no leyó. Son
huecos de información, no de funcionalidad: un asistente menos cuidadoso o con más bloques
por escribir fallaría o borraría contenido sin querer.

## What Changes

- La herramienta `schema` indica, para cada bloque de texto enriquecido (el título resaltado
  y el cuerpo de texto), qué entrada acepta: texto plano o HTML, las funciones permitidas
  (por ejemplo solo negrita en el título) y un ejemplo corto.
- La descripción de `page_update_draft` dice que el campo de cuerpo se reemplaza por
  completo, sin combinar con lo anterior, y que hay que reenviar todos los bloques.
- El `AGENTS.md` de la plantilla de proyecto resume el flujo del MCP en pocas líneas
  (consultar antes de escribir, `schema` antes de crear, `expected_revision`, solo
  borradores, qué no puede la cuenta `orion-agent`) en lugar de solo enlazar la guía. El
  `CLAUDE.md` no cambia: ya remite al `AGENTS.md`.
- Al guardar un cuerpo, los campos de texto opcionales que el llamador omite en un bloque se
  guardan vacíos (`""`), como los guarda el editor, en vez de nulos (`null`). Hoy omitir
  `anchor` guarda `null` y enviarlo vacío guarda `""`, así que dos páginas equivalentes se
  leen distinto.
- Sin cambios de modelos ni migraciones; el contenido ya guardado no se toca.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `mcp-server`: la herramienta de esquema describe el formato de entrada de los campos con
  formato; `page_update_draft` declara que reemplaza el cuerpo completo.
- `content-operations`: los campos de texto opcionales omitidos en un bloque se guardan
  vacíos, como los guarda el editor.
- `project-template`: el `AGENTS.md` generado resume el flujo del MCP.

## Impact

- Código: `src/orion/mcp/serialization.py` (descripción de bloques), la descripción de
  `page_update_draft` en `src/orion/mcp/tools_write.py`, `src/orion/operations/richtext.py`
  (normalizar omitidos), `src/orion/project_template/AGENTS.md`.
- Docs: `docs/guias/usar-el-mcp.md` (la nota sobre el reemplazo del cuerpo y los formatos) y
  `CHANGELOG.md`; traducciones al español de las cadenas nuevas si las hay.
- Compatibilidad: aditivo. Los proyectos ya generados no reciben el `AGENTS.md` nuevo solos;
  la guía lo indica para copiarlo a mano. Sin dependencias nuevas.
- Riesgo: normalizar omitidos solo afecta contenido escrito desde ahora por la capa de
  operaciones; los templates ya tratan `null` y `""` igual.
