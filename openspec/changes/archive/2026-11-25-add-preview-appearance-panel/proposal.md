# Proposal

## Why

Para cambiar el fondo, el color o el tamaño del título de un bloque hay que encontrarlo en el
formulario, entre secciones anidadas, y abrir su engranaje. Quien edita ve el bloque en la
vista previa, pero no puede actuar ahí. Fue la principal queja sobre la complejidad del admin.

## What Changes

- En la vista previa del editor de páginas, al hacer clic en un bloque se lo resalta y se abre
  un panel flotante con sus cuatro campos de apariencia: color de fondo, color del texto,
  tamaño del título en píxeles y espacio arriba y abajo, y un botón para quitarlos.
- El panel escribe en los campos del formulario de la página: la vista previa se actualiza como
  con cualquier cambio, y se guarda (con el autoguardado del editor) y publica como siempre. El
  panel no publica ni tiene una vía de guardado propia.
- Solo aparece en la vista previa dentro del editor. La vista previa compartible, la que se
  abre en otra pestaña y el sitio público no lo tienen ni cambian.

## Capabilities

### New Capabilities

- `preview-appearance-panel`: el panel flotante que, desde la vista previa del editor, edita la
  apariencia del bloque elegido.

### Modified Capabilities

Ninguna.

## Impact

- Código: la envoltura del bloque suma su identificador solo en la vista previa
  (`core/blocks/content.py`), `core/static/orion/js/preview.js`, un script y estilos del editor
  en `orion.editor` y su registro en los hooks.
- Sin modelos, migraciones, dependencias ni cambios de contenido.
- Docs: `docs/guias/estilos-y-diseno.md`, `CHANGELOG.md` y traducciones.
- Riesgos: depende de la estructura interna del editor de Wagtail 7.4 (cómo marca cada bloque y
  el marco de la vista previa); las pruebas de navegador avisan si una actualización la cambia.
