# Design

## Context

La prueba del MCP local en Intervita (cuenta `orion-agent`, grupo Editores) dejó cuatro
huecos observados, no supuestos:

- `schema` describe un bloque con `describe_block` (`src/orion/mcp/serialization.py`):
  nombre, tipo, etiqueta, `required`, hijos, ítem de lista y opciones. Un `RichTextBlock`
  sale solo como su clase (`HighlightedTitleBlock`), sin decir qué entrada acepta.
- `update_page_draft` asigna el campo de cuerpo completo (`assign_fields` →
  `_stream_value`): reemplaza, no combina. La descripción de `page_update_draft` solo habla
  de la revisión esperada.
- `AGENTS.md` de la plantilla (121 líneas) solo enlaza `usar-el-mcp.md`; `CLAUDE.md` tiene
  tres líneas y remite al `AGENTS.md`.
- Un campo opcional omitido en un bloque (`anchor`, un `RegexBlock`) se guarda `null`; uno
  enviado vacío, `""`. La diferencia no es entre crear y editar: es entre omitir y enviar
  vacío. Los templates tratan ambos igual.

Wagtail acepta texto plano en un `RichTextBlock` y lo envuelve en `<p>`; `clean_rich_text`
normaliza el HTML a las funciones del bloque (`features`).

## Goals / Non-Goals

**Goals:**
- Que un asistente que lee solo `AGENTS.md` y las herramientas acierte el formato y no
  pierda bloques sin querer.
- Que el contenido escrito por el asistente quede igual que el del editor.

**Non-Goals:**
- No cambiar el comportamiento de escritura (el cuerpo sigue reemplazándose entero; no se
  agrega una herramienta de edición por bloque).
- No migrar el contenido ya guardado ni actualizar `AGENTS.md` de proyectos existentes.
- No tocar el endpoint HTTP, que sigue pausado.

## Decisions

1. **El formato de entrada sale de la definición del bloque.** `describe_block` agrega, para
   un `RichTextBlock`, un campo `input` con `accepts` ("texto plano o HTML"), `features`
   (las del bloque, p. ej. `["bold"]`) y un ejemplo corto armado con ellas. Para
   `HighlightedTitleBlock` agrega que es un solo párrafo (su `clean` lo exige). Alternativa
   descartada: escribirlo a mano en la guía; se desactualiza cuando un proyecto define un
   bloque propio, mientras que derivarlo del bloque vale para los de Orion y los del
   proyecto.
2. **El aviso de reemplazo va en la descripción de `page_update_draft`**, que es lo primero
   que lee el asistente. También se anota en la guía. Alternativa descartada: una
   herramienta de edición por bloque (`update_block_draft`); es una funcionalidad nueva y
   aparte.
3. **`AGENTS.md` lleva un resumen corto, no la guía.** Unas diez líneas con enlace a
   `usar-el-mcp.md`. `CLAUDE.md` no cambia (ya remite). Los proyectos ya generados no lo
   reciben solos: la guía indica copiar la sección. Alternativa descartada: un comando que
   actualice `AGENTS.md`; sobreingeniería para un archivo de texto.
4. **Omitidos como el editor.** En `clean_block_value`, al limpiar un `StructBlock`, los
   hijos de texto opcionales (`CharBlock`, `TextBlock`, `URLBlock`, `EmailBlock`,
   `RegexBlock`) ausentes en el valor se agregan como `""`. No se agregan otros tipos (una
   imagen ausente sigue siendo nula, como en el editor). Un valor presente no se toca.
   Alternativa descartada: dejar `null` y documentar que `null` y `""` son equivalentes;
   deja dos formas de lo mismo en la base y en las respuestas de `page_get`.
   - Supuesto (a confirmar al implementar): el editor guarda `""` para un texto opcional
     en blanco. Se comprueba guardando un bloque desde el admin antes de cambiar nada.
5. **Todo aditivo.** Sin modelos ni migraciones. Las cadenas nuevas de `schema` van en
   inglés como el resto de la salida del MCP, que no se traduce.

## Risks / Trade-offs

- **Ejemplos engañosos.** Si el ejemplo generado no valida, confunde más que ayuda. Una
  prueba valida cada ejemplo emitido contra su propio bloque.
- **`AGENTS.md` desactualizado en proyectos viejos.** Mitigación: nota en la guía y en el
  `CHANGELOG`.
- **Normalizar omitidos cambia lo guardado desde ahora**, no lo anterior; puede mostrar una
  diferencia entre páginas viejas (`null`) y nuevas (`""`). Es el mismo estado que ya existe
  entre páginas del admin y de la API, y los templates no distinguen.
- **Longitud de la respuesta de `schema`.** Se agrega un campo solo a los bloques de texto
  enriquecido para no inflar la lista general.
