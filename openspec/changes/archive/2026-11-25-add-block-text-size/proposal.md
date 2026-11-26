# Proposal

## Why

La apariencia por bloque permite cambiar el tamaño del título, pero no el del resto del texto.
Al probar el panel de la vista previa, se pidió poder agrandar o achicar también los párrafos
y demás textos de un bloque.

## What Changes

- Un campo opcional "Tamaño del texto (píxeles)" en cada bloque, entre 12 y 32, junto al
  tamaño del título; vacío significa "como el diseño del sitio". Se aplica de forma
  proporcional (en `rem`), igual que el del título.
- Afecta el texto de lectura del bloque (párrafos, citas, pies de foto, listas del texto
  enriquecido). No afecta títulos, antetítulos, botones ni las cifras grandes.
- El campo aparece en el engranaje del bloque y en el panel de la vista previa, y la acción de
  quitar la apariencia lo vacía también.
- Un bloque sin valor se ve igual que hoy. Sin cambios de datos.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `block-appearance`: suma el tamaño del texto y define a qué textos afecta.
- `preview-appearance-panel`: la acción de quitar deja vacíos todos los campos de apariencia.

## Impact

- Código: `core/blocks/content.py` (campo y envoltura), `core/static_src/orion.css` y su CSS
  compilado, la plantilla de las cifras (una clase para excluirlas),
  `editor/static/orion/editor/preview_panel.js` y sus textos.
- Cambia la definición de los bloques: migración de estado en `orion_pages`, `demo` y en cada
  proyecto con cuerpos propios.
- Docs: `estilos-y-diseno.md`, `CHANGELOG.md` y traducciones.
- Orden: `add-preview-appearance-panel` se archiva antes que este cambio, porque este modifica
  su especificación.
- Riesgo: un bloque propio de un proyecto que use párrafos como cifras o adornos también
  cambiaría de tamaño si el editor lo elige.
