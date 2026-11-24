# Design

## Context

- Las variables de diseño están en el bloque `@theme static` de
  `core/static_src/orion.css`: `--font-sans`, `--font-display`, `--color-primary-50..900`,
  `--color-accent-500/600`, `--color-surface*`, `--color-ink*`. Un proyecto las redefine en su
  CSS, fuera de `@layer`.
- `core/templates/orion/base.html` carga `orion.css`, luego `{% block extra_css %}` y los
  fragmentos de código del `<head>`.
- La política de seguridad (`core/csp.py`) permite estilos en línea (`style-src` con
  `'unsafe-inline'`); los scripts exigen nonce. Un `<style>` o un `style=""` no necesitan
  excepción.
- Los ajustes del sitio son `BaseGenericSetting` (`SiteSettings`); la caché de páginas se
  vacía al guardar los modelos de `INVALIDATING_MODELS` (`core/cache/signals.py`).
- `orion.editor.colors` ya calcula `hex_to_hsl` y el contraste con blanco para los colores
  del admin; el menú de Integraciones ya se muestra solo a Administradores
  (`is_site_administrator`).
- La especificación dice "sin Google Fonts" por rendimiento; el presupuesto de Lighthouse
  sigue vigente.

## Goals / Non-Goals

**Goals:**
- Que un administrador cambie lo central del aspecto sin código y pueda volver atrás.
- Que el sitio sin valores guardados quede intacto.

**Non-Goals:**
- Vista previa en vivo antes de guardar (el cambio se ve al guardar y se restablece con un
  botón).
- CSS libre y ajustes por bloque (los cubre `add-block-appearance` y, el CSS libre, no se
  hace).
- Exponer la apariencia por MCP.
- Apariencia distinta por idioma.

## Decisions

Las marcadas "por defecto" son supuestos del plan, no pedidos del usuario.

1. **App `orion.appearance` con `AppearanceSettings(BaseGenericSetting)`.** Campos:
   `primary_color`, `accent_color` (texto de 7 caracteres, vacío = sin cambio),
   `font_pairing`, `text_size` y `corners` (opciones; vacío = sin cambio). Alternativa
   descartada: agregarlos a `SiteSettings`, que ya mezcla identidad y contacto.
2. **El color elegido es el tono 600** de la escala; los demás se derivan con el mismo matiz
   y saturación y pasos fijos de luminosidad (por defecto). Para el acento, el elegido es el
   500 y el 600 se oscurece. Se comprueba en la implementación qué tonos usan los templates
   para botones y enlaces, y se ajusta la derivación si hace falta.
3. **Combinaciones de tipografía (por defecto):** "Sistema" (la actual, sin archivos),
   "Moderna" (Figtree), "Clásica" (Young Serif para títulos y Figtree para texto) y "Fácil de
   leer" (Atkinson Hyperlegible Next). Son fuentes de licencia SIL OFL en woff2, subconjunto
   latino, tomadas de otros proyectos del equipo (no se descargaron de internet), con una nota
   de licencia incluida. Cada `@font-face` va en `orion.css` con nombres propios ("Orion …"); un
   navegador solo descarga la familia que se usa. No es una dependencia de Python. Cambio
   respecto del plan inicial, que nombraba Inter, Lora y Nunito.
4. **Tamaño de letra:** el `font-size` del `html` en 93,75 %, 100 % o 112,5 %, porque los
   templates usan unidades relativas.
5. **Esquinas:** se redefine la escala `--radius-*` que usan las utilidades `rounded-*`.
   A confirmar en la implementación que el CSS compilado lee esas variables; si no, se
   declaran en `@theme static`. Si no es seguro, se omite este control.
6. **Aplicación:** la etiqueta `{% appearance_style %}` va después de `{% block extra_css %}`,
   emite un único `<style nonce="…">:root{…}` y nada si no hay valores. Los valores salen de
   campos validados (hexadecimal con expresión regular, opciones de lista), nunca de texto
   libre.
7. **Contraste:** se reutiliza `contrast_with_white`. El aviso es un indicador en el
   formulario que se actualiza al elegir el color, en JavaScript mínimo del admin, y no
   bloquea. Si el aviso en vivo resulta costoso, queda como texto calculado al guardar.
8. **Restablecer:** vista POST con CSRF, solo para administradores, que deja el ajuste vacío
   y escribe una entrada en el registro de Wagtail. A confirmar en la implementación que el
   registro admite ajustes; si no, se registra con el registro de Orion.
9. **Permisos (por defecto):** como Integraciones, solo Administradores y superusuarios.
   Pueden cambiarse con los permisos de Wagtail.
10. **Caché:** `orion_appearance.AppearanceSettings` entra en `INVALIDATING_MODELS`.
11. **Precedencia:** gana el ajuste del admin sobre el CSS del proyecto; si un proyecto quiere
    valores fijos, deja el panel vacío. Se documenta.

## Risks / Trade-offs

- **Contraste malo elegido por el cliente.** Se avisa y no se impide, a pedido.
- **Peso del paquete por las fuentes.** Unos cientos de KB; solo se descargan las usadas.
- **Derivación de tonos aproximada.** Un color muy claro o muy saturado puede dar una escala
  poco armónica; el restablecer y el aviso lo mitigan.
- **Un tamaño grande puede romper un diseño ajustado del proyecto.** Es una elección del
  administrador; se prueba en las páginas de ejemplo.
- **Migración:** una tabla nueva y aditiva; sin datos existentes.
