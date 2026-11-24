# Proposal

## Why

Los colores y las fuentes de un sitio de Orion son variables CSS que solo cambia un
desarrollador en `static_src/project.css`. Un cliente sin conocimientos técnicos no puede
ajustar el color de su marca, la tipografía ni el tamaño de letra, y cada pedido pasa por
quien mantiene el sitio. Se quiere un panel en el admin, sin código, con libertad real
(colores libres, no solo una lista) pero con una forma segura de volver atrás.

## What Changes

- Un ajuste del sitio "Apariencia", visible solo para Administradores, con: color principal
  y de acento (selector de color libre), una combinación de tipografías entre unas pocas
  propias, tamaño base de letra (chico, mediano, grande) y esquinas (rectas, suaves,
  redondeadas).
- Orion calcula la escala de tonos del color principal y escribe los valores como las
  variables CSS que ya existen, en una etiqueta `<style>` del `<head>` que carga al final,
  de modo que gane a las variables de Orion y a las del proyecto.
- Aviso de contraste en el formulario (texto sobre el color principal) que informa pero no
  impide guardar.
- Botón "Restablecer" que vuelve a los valores de Orion y del proyecto, con registro de
  quién y cuándo.
- Tipografías propias en woff2, sin Google Fonts: una combinación solo se descarga si se
  usa.
- La caché de páginas se vacía al guardar.
- Sin cambios para los sitios que no tocan el panel: sin valores guardados no se agrega
  nada al `<head>`.

## Capabilities

### New Capabilities

- `site-appearance`: el ajuste de apariencia, sus controles, cómo se aplica al sitio y cómo
  se restablece.

### Modified Capabilities

Ninguna.

## Impact

- Código: app nueva `orion.appearance` (modelo del ajuste, migración, formulario con el
  selector de color, etiqueta de plantilla, vista de restablecer, hooks del admin),
  `core/templates/orion/base.html` (la etiqueta), `core/static_src/orion.css` y
  `core/static/orion/` (CSS compilado y fuentes), `core/cache/signals.py` (el modelo
  invalida la caché).
- Migración nueva y aditiva (tabla del ajuste); no toca contenido existente.
- Docs: `docs/guias/estilos-y-diseno.md`, `CHANGELOG.md` y traducciones al español.
- Dependencias: ninguna de Python. Se agregan archivos de fuente (licencia SIL OFL); ver
  `design.md`.
- Riesgos: las fuentes suman peso al paquete; un color elegido por el cliente puede dar mal
  contraste (se avisa, no se bloquea).
