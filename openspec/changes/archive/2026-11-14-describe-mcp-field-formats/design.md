# Design

## Context

`FIELDS` en `src/orion/mcp/tools_write.py` es un objeto con la descripción "Field names and
their new values." que usan `page_create_draft`, `page_update_draft` y las herramientas de
ajustes. `schema` (`tools_site.py`) lista los campos de cada tipo de página; para uno de cuerpo
solo agrega `stream_block` con la clave de su lista de bloques. Esta propuesta sigue a
`improve-mcp-assistant-guidance`, que ya agregó `input` a los textos enriquecidos de un bloque.

## Goals / Non-Goals

**Goals:**
- Que un asistente sepa la forma de `fields` y del cuerpo sin deducirla.

**Non-Goals:**
- No tocar el comportamiento de escritura ni la validación.
- No cambiar el `total` de `page_tree` ni los valores de bloques anidados: ver el proposal.

## Decisions

1. **Una descripción propia para las herramientas de página.** `FIELDS` sigue como está para
   las de ajustes (sus campos son otros) y se define `PAGE_FIELDS` con la descripción nueva
   para `page_create_draft` y `page_update_draft`. Alternativa descartada: una sola
   descripción larga para todas; confunde en las herramientas de ajustes.
2. **El ejemplo del cuerpo sale del esquema, no de un texto fijo.** En `schema`, un campo de
   cuerpo recibe `input` con `accepts` ("una lista de bloques con `type` y `value`") y un
   ejemplo con el nombre del primer bloque de su lista, de modo que sea válido también para
   un tipo de página del proyecto. La descripción de la herramienta usa un ejemplo genérico
   con `text`, que Orion siempre tiene, y remite a `schema`.
3. **Cadenas en inglés**, como el resto de la salida del MCP.

## Risks / Trade-offs

- **Ejemplo desactualizado si un proyecto quita `text`.** El de la herramienta es genérico y
  dice que el nombre sale de `schema`; el de `schema` se arma con el cuerpo real.
- **Respuesta de `schema` más larga.** Se agrega una entrada pequeña por campo de cuerpo; la
  prueba de tamaño existente (menos de 30.000 caracteres) la vigila.
