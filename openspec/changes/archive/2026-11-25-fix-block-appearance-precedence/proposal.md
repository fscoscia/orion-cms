# Proposal

## Why

Al probar la apariencia por bloque en ceamso (un proyecto real con su propio CSS), los valores
no se veían: el HTML llevaba los atributos, pero el `project.css` del proyecto tiene
`.block-hero--portada h1 { font-size: … }` con la misma especificidad y carga después, y la
sección de la portada fija `text-white`. El editor elegía "título grande" y un color y no
pasaba nada. La guía decía que el valor del editor gana al estilo del proyecto, y solo era
cierto para los colores en línea. Las pruebas de Orion no lo detectaron porque no tienen CSS
de proyecto.

## What Changes

- Las reglas de apariencia por bloque (fondo, color de texto, tamaño del título y espacio
  vertical) pasan a ser `!important`, de modo que lo que el editor elige para un bloque gana al
  CSS del proyecto y a los textos que fijan su propio color.
- El color de texto elegido se aplica directamente a los textos del bloque (títulos, párrafos,
  listas, citas), no solo al contenedor.
- Los botones del bloque conservan los colores del sitio: el color de texto elegido no los
  alcanza, aunque el proyecto pinte el texto de un botón con `var(--color-ink)` (caso de ceamso).
- Una prueba de punta a punta simula un CSS de proyecto más específico y comprueba que gana la
  elección del editor, y que un bloque sin valores conserva el estilo del proyecto.
- Se corrige la guía `estilos-y-diseno.md`.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `block-appearance`: lo que el editor elige para un bloque gana al diseño del sitio y del
  proyecto.

## Impact

- Código: `core/static_src/orion.css` y su CSS compilado.
- Docs: `docs/guias/estilos-y-diseno.md` y `CHANGELOG.md`.
- Sin migraciones ni cambios de datos. Un bloque sin valores no cambia.
- Riesgo: `!important` es intencional y solo afecta a bloques con valores; un proyecto que
  quiera conservar un aspecto fijo no debería dejar que se elija otro en ese bloque.
