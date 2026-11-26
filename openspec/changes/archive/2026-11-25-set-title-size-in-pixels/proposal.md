# Proposal

## Why

El tamaño del título de un bloque solo se elige entre chico, mediano y grande. Quien edita
quiere escribir el tamaño que necesita, y con un número en píxeles la lista de tres opciones
sobra: cualquier tamaño que ofrecía se puede escribir.

## What Changes

- El campo "Tamaño del título" de cada bloque pasa a ser un número en píxeles, entre 16 y
  120, opcional. Vacío significa "como el diseño del sitio". **BREAKING** para el editor: deja
  de haber lista de chico, mediano y grande.
- Los valores ya guardados (`small`, `medium`, `large`) siguen siendo válidos: se leen como
  24, 36 y 52 px y se guardan como número la próxima vez que se guarda la página. No se
  migran datos.
- El número se aplica de forma proporcional (en `rem`): sigue el ajuste de tamaño de letra.
- En pantallas chicas un tamaño grande se reduce solo para que el título no se desborde.
- El color, el fondo y el espacio vertical (compacto, normal, amplio) no cambian.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `block-appearance`: el tamaño del título es un número en píxeles, los valores anteriores se
  siguen leyendo y se adapta a pantallas chicas.

## Impact

- Código: el campo en `core/blocks/content.py` (bloque numérico propio y los atributos de la
  envoltura), `core/static_src/orion.css` y su CSS compilado.
- Cambia la definición de los bloques: migración de estado en `orion_pages`, `demo` y en cada
  proyecto con cuerpos propios. Sin cambios de datos.
- Docs: `docs/guias/estilos-y-diseno.md`, `CHANGELOG.md` y traducciones.
- Riesgos: el tamaño de un valor anterior puede verse algo distinto (un "grande" de antes
  variaba entre 36 y 52 px según la pantalla); el número es exacto solo con el tamaño
  de letra normal; con el ajuste del panel de Apariencia o del navegador, escala con el resto.
