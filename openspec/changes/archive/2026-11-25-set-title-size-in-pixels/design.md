# Design

## Context

- `title_size` es hoy un `ChoiceBlock` opcional (`small`, `medium`, `large`) en
  `BaseContentBlock`; `get_appearance` escribe `data-title-size="<opción>"` en la envoltura y
  `orion.css` fija un tamaño por opción, con `!important`.
- Ya hay contenido guardado con esas opciones (por ejemplo, la portada de ceamso).
- Regla del proyecto: no eliminar datos ni generar migraciones destructivas sin autorización,
  y conservar la compatibilidad de StreamField.

## Goals / Non-Goals

**Goals:**
- Escribir el tamaño en píxeles, sin lista de opciones.
- Que lo guardado siga valiendo sin migrar datos.

**Non-Goals:**
- Cambiar el campo de espacio vertical (sigue siendo una lista).
- Tamaños distintos por pantalla, otras unidades o tamaño del texto del cuerpo.

## Decisions

Pedido del usuario: escribir píxeles, sin las tres opciones, aplicados de forma proporcional.
El resto son decisiones de este plan.

1. **Se conserva la clave `title_size`** y su tipo pasa a un bloque numérico propio
   (`IntegerBlock` opcional, 16 a 120). Alternativa descartada: una clave nueva (dejaría datos
   huérfanos en la anterior) o una migración de datos (toca contenido; innecesaria).
2. **Los valores anteriores se convierten al leer** (`small` → 24, `medium` → 36, `large` →
   52) en `to_python` del bloque, y la página queda con el número la próxima vez que se guarda.
   `get_appearance` aplica la misma conversión, para valores que lleguen sin pasar por el
   bloque.
3. **Aplicación:** la envoltura lleva `data-title-size` y la variable
   `--block-title-size` en `style`, escrita en `rem` (píxeles / 16). La regla:
   `font-size: min(var(--block-title-size), max(2rem, 10vw)) !important`, con
   `line-height: 1.15 !important`. Un tamaño chico se respeta; uno grande se reduce en
   pantallas angostas sin bajar de 32 px.
4. **Solo un entero validado llega al CSS**; cualquier otra cosa se ignora al renderizar.
5. **El editor escribe píxeles y se aplican en `rem`** (variante elegida por el usuario): con
   el tamaño de letra normal el número es exacto, y con el ajuste de tamaño de letra del panel
   de Apariencia o la preferencia del navegador el título escala con el resto. Alternativa
   descartada: píxeles fijos, que quedan fuera de ese ajuste y de la accesibilidad.

## Risks / Trade-offs

- **Un valor anterior puede verse algo distinto:** "grande" variaba entre 36 y 52 px y ahora
  es 52 px con el tope en móvil. Cambio visual menor, sin pérdida de datos.
- **Títulos desproporcionados:** el editor tiene libertad dentro de 16 a 120 px, a pedido.
- **Migración de estado** en cada proyecto con cuerpos propios, como en los cambios anteriores.
