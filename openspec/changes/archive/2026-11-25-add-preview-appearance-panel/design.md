# Design

## Context

- La vista previa del editor es un marco (`.w-preview__iframe`) del mismo origen que el admin
  (`X_FRAME_OPTIONS = SAMEORIGIN`, `frame-ancestors 'self'`). Wagtail reemplaza el marco en cada
  actualización (cada 500 ms por defecto tras un cambio).
- En vista previa Orion carga `core/static/orion/js/preview.js`, que impide que enlaces y
  formularios naveguen. La vista previa compartible (`/_preview/<token>/`) también es una vista
  previa para Django (`request.is_preview`), pero se abre sola, sin el editor.
- La envoltura de cada bloque se arma en `ContentStreamBlock.render_basic`, que conoce el id
  del bloque (`child.id`).
- Los campos de apariencia (`background_color`, `text_color`, `title_size`, `spacing`) están en
  los ajustes plegables de cada bloque; los colores usan el widget `data-orion-color`
  (`core/static/orion/admin/color.js`).
- `orion.editor` ya inyecta `editor.js` en el editor, con textos traducidos como atributos.

## Goals / Non-Goals

**Goals:**
- Cambiar la apariencia de un bloque desde donde se lo ve, con el guardado de siempre.
- No sumar una vía de escritura ni permisos nuevos.

**Non-Goals:**
- Panel de apariencia de todo el sitio (queda para después).
- Editar textos, imágenes u orden de bloques desde la vista previa.
- Panel en la vista previa en otra pestaña, en la compartible o en el sitio.
- Aplicar el estilo antes de que el servidor vuelva a dibujar la vista previa.

## Decisions

Pedido del usuario: panel en la vista previa del editor, empezando por los bloques. El resto son
decisiones de este plan.

1. **`data-block-id` en la envoltura solo si `request.is_preview`.** El sitio público no cambia.
2. **El marco avisa por `postMessage`.** `preview.js`, solo si está dentro de otra ventana,
   envía `orion:block-selected` al hacer clic y `orion:preview-ready` al cargar, con el origen
   propio como destino; el editor responde con el bloque elegido para volver a resaltarlo. El
   editor acepta mensajes solo de su mismo origen y de un marco de vista previa. Alternativa
   descartada: que el editor lea el documento del marco; hay que re-enganchar en cada reemplazo.
3. **El panel vive en la página del editor** (`orion/editor/preview_panel.js` y su CSS),
   flotando sobre la columna de vista previa: sobrevive a las actualizaciones del marco.
4. **Enlace con el formulario por id de bloque.** Se ubica el bloque por `data-contentpath` y se
   escriben sus campos `…-value-<campo>`, disparando `input` y `change` para que Wagtail marque
   cambios y actualice la vista previa. A confirmar al implementar que Wagtail 7.4 marca así
   cada bloque; si no, se usa el campo oculto `…-id` del bloque.
5. **Los controles de color reutilizan el widget `data-orion-color`**, que ya se activa solo al
   insertarse, con el mismo aviso y la misma validación.
6. **El panel no guarda por su cuenta.** Validación, permisos, borradores, historial y
   aprobación son los del editor; como el editor autoguarda, un cambio del panel queda en el
   borrador igual que uno escrito en el formulario, y nada se publica. En una página de solo lectura o bloqueada no hay campos que escribir y no se abre.
7. **Solo pantallas anchas** (800 px o más, el mismo corte que usa `editor.js`).

## Risks / Trade-offs

- **Dependencia del marcado interno de Wagtail.** Pruebas de navegador de punta a punta que
  fallan si una actualización lo cambia; si no encuentra el bloque, el panel no se abre y el
  formulario sigue funcionando.
- **El resaltado al hacer clic cambia el uso de la vista previa:** hoy un clic no hace nada, así
  que no se pierde un comportamiento.
- **Parpadeo al actualizar** la vista previa tras cada cambio; es el de siempre. El panel queda
  quieto porque está fuera del marco.
- **Panel sobre el contenido** de la vista previa: se puede cerrar y no tapa el formulario.
