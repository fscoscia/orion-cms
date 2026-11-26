# Design

## Context

- `BaseContentBlock` tiene `title_size` (`TitleSizeBlock`, 16 a 120) y la envoltura escribe
  `data-title-size` y `--block-title-size` en `rem`.
- El panel de la vista previa (`preview_panel.js`) recorre una lista fija de campos.
- Los templates usan `p`, `figcaption` y `li` para el texto, pero también `p` para el
  antetítulo (`.orion-eyebrow`) y para la cifra grande de las estadísticas; varios `li` son
  contenedores de tarjetas o pasos.

## Goals / Non-Goals

**Goals:**
- Ajustar el tamaño del texto de lectura de un bloque con el mismo trato que el del título.

**Non-Goals:**
- Tamaños distintos por elemento, interlineado o familia por bloque.
- Cambiar botones, formularios, cifras o antetítulos.

## Decisions

Pedido del usuario: poder cambiar el tamaño de párrafos y demás. El resto son decisiones de
este plan.

1. **Campo `text_size`**, entero opcional de 12 a 32, después de `title_size`, con la misma
   conversión a `rem` (píxeles / 16). Sin valores anteriores que leer.
2. **Envoltura:** `data-text-size` y `--block-text-size`, solo con un entero válido.
3. **Regla:** `[data-text-size] :is(p, blockquote, figcaption, dt, dd, .orion-richtext li)`
   excluyendo `.orion-eyebrow` y `.orion-figure`, con `!important` (como el resto de la
   apariencia) e interlineado 1,6. No se usan todos los `li`, porque muchos son contenedores.
   La cifra de las estadísticas suma la clase `orion-figure`.
4. **Sin reducción en pantallas chicas:** el máximo de 32 px no desborda.
5. **Panel:** el campo entra en su lista, con su etiqueta traducida; "Quitar la apariencia" lo
   vacía.

## Risks / Trade-offs

- **Textos de bloques propios** que no usen esas etiquetas no cambian, y los que usen `p` para
  adornos sí. Se documenta que un elemento que no deba cambiar lleva `orion-figure`.
- **Un tamaño chico o grande puede desarmar un diseño ajustado**; es la elección del editor y
  se quita con un clic.
- **Migración de estado** en cada proyecto con cuerpos propios, como en los cambios anteriores.
