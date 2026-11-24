# Design

## Context

- `BaseContentBlock` (`core/blocks/content.py`) agrega Ancla, Estilo y Visible a cada bloque y
  los pone en un área plegable de ajustes (`settings_block_names`).
- La envoltura de cada bloque se arma en un solo lugar, en el render de `ContentStreamBlock`:
  `<div class="block-<nombre>" id=… data-block-style=… data-reveal>`.
- Todos los bloques de Orion abren con `<section class="orion-block …  py-N">`; el CSS propio
  va fuera de `@layer` para ganar a las utilidades de Tailwind.
- La política de seguridad permite estilos en línea (`style-src` con `'unsafe-inline'`).
- Esta propuesta sigue a `add-site-appearance`, de la que reutiliza el cálculo de contraste y
  el selector de color.

## Goals / Non-Goals

**Goals:**
- Que el editor ajuste fondo, texto, título y espacio de un bloque sin código.
- Que el contenido existente no cambie ni requiera migrar datos.

**Non-Goals:**
- Alineación, columnas o cualquier ajuste que dependa de la forma de cada bloque.
- Tamaños libres en píxeles o CSS libre.
- Apariencia por ítem dentro de un bloque (una tarjeta suelta).

## Decisions

Las marcadas "por defecto" son supuestos del plan.

1. **Campos planos en `BaseContentBlock`** (no un grupo anidado, para no sumar un nivel al
   formulario): `background_color`, `text_color`, `title_size`, `spacing`, agregados a
   `settings_block_names`. Los colores usan un bloque `ColorBlock` (texto con expresión
   regular `#rrggbb`, opcional, con el `<input type="color">` nativo y una acción de borrar).
2. **Aplicación en la envoltura:** variables `--block-bg` y `--block-ink` en un atributo
   `style` y los atributos `data-bg`, `data-ink`, `data-title-size` y `data-spacing`, solo
   cuando hay valor (un atributo por efecto, para que cada regla CSS aplique solo con valor
   y no haya variables que se referencien a sí mismas). Las reglas en `orion.css`, fuera de
   `@layer`:
   - fondo: `[data-bg]` usa `var(--block-bg)`, y la sección interna que pinte su propio fondo
     (la portada, las cifras) se vuelve transparente para que se vea;
   - texto: `[data-ink]` fija `color` y redefine `--color-ink` y `--color-ink-muted` para que
     las utilidades `text-ink` de los descendientes lo sigan, y las variables `--tw-prose-*`
     del texto enriquecido;
   - título: `[data-title-size] :is(h1, h2, h3)` fija el tamaño por opción;
   - espacio: `[data-spacing] > .orion-block` redefine su `padding-block`, lo que permite
     compactar además de ampliar.
3. **Texto automático (por defecto):** con fondo y sin color de texto, se elige blanco o casi
   negro según el contraste, con la función que `add-site-appearance` reutiliza del admin.
4. **Compatibilidad de StreamField:** los hijos nuevos son opcionales y su ausencia es "como
   siempre", así que el JSON guardado sigue siendo válido. Cambia la definición del bloque,
   por lo que Django genera una migración de estado en Orion y en cada proyecto con cuerpos
   propios (ya ocurre cuando Orion agrega un bloque). No altera datos.
5. **Sin cambios en el esquema del MCP salvo lo que ya expone `schema`:** los campos nuevos
   aparecen en la descripción de cada bloque; escribirlos desde el MCP sigue la misma
   validación.
6. **Permisos (por defecto):** los ve quien edita la página; no hay un permiso aparte.
7. **Los estilos de bloque del proyecto siguen funcionando:** un valor de apariencia gana al
   fondo que fije un estilo del proyecto, porque está en línea. Se documenta.

## Risks / Trade-offs

- **Bloques que pintan su propio fondo.** La portada y las cifras pintan la sección y se
  tratan haciéndola transparente. La llamada a la acción y la cuenta regresiva pintan una
  tarjeta interior con texto blanco fijo: el color elegido se ve alrededor y la tarjeta
  conserva el suyo. Queda documentado como excepción.
- **Una migración de estado en cada proyecto.** Es mecánica y sin datos, y se avisa en el
  `CHANGELOG` y la guía.
- **Formulario más largo.** Mitigado: van en el área de ajustes plegable.
- **Inconsistencias visuales a gusto del editor.** Aceptado a propósito (pedido del cliente);
  el cliente tiene el restablecer del sitio y puede vaciar los campos de un bloque.
- **Título "grande" en un bloque sin título.** No hace nada y no da error.
