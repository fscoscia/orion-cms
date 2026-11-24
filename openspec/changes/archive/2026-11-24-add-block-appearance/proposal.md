# Proposal

## Why

Con la apariencia del sitio (`add-site-appearance`) el cliente cambia el aspecto global. Pero
suele querer ajustar un bloque concreto: otro fondo, otro color de texto, un título más
grande o más espacio. Hoy solo puede elegir uno de los estilos que el proyecto declaró en
`ORION_BLOCK_STYLES`, y cualquier otro cambio exige código.

## What Changes

- Cuatro campos opcionales en el engranaje de cada bloque de contenido, junto a Ancla,
  Estilo y Visible: color de fondo, color de texto, tamaño del título (chico, mediano,
  grande) y espacio vertical (compacto, normal, amplio).
- Los valores se aplican a la envoltura del bloque como variables CSS en línea, que las
  reglas de Orion usan para pintar el fondo, el texto, el título y el espacio.
- Si se elige un fondo y no un color de texto, el texto se elige solo (oscuro o claro) para
  que se lea.
- Un bloque sin valores se ve exactamente igual que hoy.
- Sin cambios en el contenido guardado: los campos son opcionales y su ausencia equivale a
  "como siempre".

## Capabilities

### New Capabilities

- `block-appearance`: los campos de apariencia por bloque y cómo se aplican.

### Modified Capabilities

Ninguna.

## Impact

- Código: `BaseContentBlock` y la envoltura de `ContentStreamBlock`
  (`core/blocks/content.py`), un widget de color, `core/static_src/orion.css` (reglas que
  leen las variables) y su CSS compilado.
- Los bloques de Orion y los del proyecto cambian de definición (hijos opcionales nuevos):
  hace falta una migración de definición de StreamField en Orion (`orion_pages` y otras
  apps con cuerpos) y en cada proyecto con sus propios modelos. No altera datos.
- Docs: `docs/guias/estilos-y-diseno.md`, `crear-un-bloque.md`, `CHANGELOG.md`, traducciones.
- Riesgos: bloques cuyo `<section>` interno pinta su propio fondo pueden no reflejar el
  color elegido; se comprueba bloque por bloque (ver `design.md`).
- Depende de `add-site-appearance` solo para reutilizar el campo de color; puede ir después.
