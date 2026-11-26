# Estilos y diseño de un sitio sobre Orion

Para quien le da su diseño a un sitio sobre Orion, con o sin asistente de IA. Orion trae su
hoja de estilos ya compilada, así que un proyecto nuevo se ve bien sin tocar nada; esta guía
explica dónde y cómo se cambia el aspecto. Para crear un bloque propio, ver
[Crear un bloque](crear-un-bloque.md); para decidir si hace falta, [Trabajar con
IA](trabajar-con-ia.md).

## Si todavía no hay diseño

Con el contenido definido y sin diseño, no se espera al diseño para avanzar: el orden se
invierte.

1. **Estructura.** Armar las páginas y cargar el contenido con los bloques de Orion tal
   cual. Con el aspecto por defecto ya se puede revisar el orden de la información. Un
   pedido para empezar:

   ```text
   Lee el AGENTS.md y docs/contenido.md. Haz un inventario: por cada página, qué bloque de
   Orion cubre cada parte del contenido y qué parte no tiene equivalente. No escribas
   código ni toques estilos.
   ```

2. **Dirección visual mínima.** Reunir lo que ya existe: logo, colores de marca, tipografía
   si la hay, dos o tres sitios de referencia que le gusten al cliente y alguno que no, y el
   tono (sobrio, cálido, técnico…). Con eso una skill de dirección (ver [Trabajar con
   IA](trabajar-con-ia.md)) puede proponer una paleta, tipografías y espaciado.
3. **Aprobación.** La dirección propuesta la aprueba una persona, idealmente el cliente,
   antes de aplicarla. La skill propone; no decide.
4. **Tokens y estilos de bloque.** Recién entonces la paleta y las tipografías pasan a las
   variables CSS (sección 2) y las secciones que necesiten otro aspecto usan un estilo de
   bloque (sección 4).

## 1. Dónde vive el CSS del proyecto

| Archivo | Qué es | ¿Se edita? | ¿Se versiona? |
|---|---|---|---|
| `static_src/project.css` | Fuente del CSS del proyecto | Sí | Sí |
| `assets/project/css/project.css` | CSS compilado que carga el sitio | No, se genera | Sí |
| `templates/orion/base.html` | Carga el CSS compilado del proyecto después del de Orion | Rara vez | Sí |
| `.tailwind/` | Binario de Tailwind descargado | No | No |

`static_src/project.css` importa la hoja de Orion (colores, fuentes y las clases de sus
componentes) y compila las clases de Tailwind que se usen en `home/` y en `templates/`. Para
compilarlo:

```bash
pipenv run css-build    # una vez
pipenv run css-watch    # mientras se diseña: recompila con cada cambio
```

El CSS compilado se versiona porque los despliegues no compilan. Después de un cambio de
estilos, compilar antes de hacer el commit.

## 2. Colores y tipografías

Los colores y las fuentes son variables CSS. Se cambian redefiniéndolas en
`static_src/project.css`, **fuera de cualquier `@layer`**, de modo que ganen a las de Orion:

```css
:root {
  --color-primary-700: #1d4ed8;
  --font-sans: "Inter", ui-sans-serif, system-ui, sans-serif;
}
```

Las variables disponibles son la escala `--color-primary-50` a `--color-primary-900`,
`--color-accent-500`, `--color-accent-600`, `--color-surface`, `--color-surface-muted`,
`--color-ink`, `--color-ink-muted`, `--color-line`, `--font-sans` y `--font-display` (títulos).
Están en el bloque `@theme` de `src/orion/core/static_src/orion.css`.

Una tipografía propia se sirve desde el sitio en `woff2`, sin servicios de fuentes externos:
poner el archivo en `assets/project/fonts/`, declararla con `@font-face` y `font-display: swap`
en `static_src/project.css` (la ruta es relativa al CSS compilado, `../fonts/mi-fuente.woff2`),
redefinir `--font-sans` y `--font-display`, y precargarla desde los ajustes:

```python
ORION_FONT_PRELOAD = ["project/fonts/mi-fuente.woff2"]
```

### El panel de Apariencia: lo que cambia el cliente sin código

Los Administradores del sitio ven **Ajustes → Apariencia** (un Editor no). Cambian cinco cosas,
todas opcionales:

- el **color principal** y el **de acento**, con un selector de color libre. El principal se usa
  como el tono `--color-primary-600`; Orion deriva los demás tonos de la escala. El formulario
  avisa si el texto blanco se lee mal sobre el color elegido, pero deja guardar;
- la **tipografía**, entre tres combinaciones con fuentes propias (Figtree; Young Serif con
  Figtree; Atkinson Hyperlegible), sin servicios externos;
- el **tamaño de letra** (chico, mediano, grande) y las **esquinas** (rectas, suaves,
  redondeadas), que valen para todo el sitio.

Orion escribe esos valores como las variables de arriba en un `<style>` al final del `<head>`, de
modo que **ganan al CSS del proyecto**: si un proyecto quiere valores fijos que el cliente no
pueda cambiar, deja el panel vacío. Un panel sin valores no agrega nada a la página.
"Restablecer la apariencia" borra todos los valores y vuelve al diseño del proyecto; queda
registrado quién lo hizo. Guardar vacía la caché de páginas.

## 3. Por qué el CSS propio va fuera de `@layer`

Los templates de Orion usan utilidades de Tailwind (`bg-surface-muted`, `text-ink-muted`…),
que viven dentro de una capa. Una regla propia dentro de `@layer` pierde contra ellas sin
avisar, aunque parezca más específica. Escribir el CSS propio fuera de cualquier capa.

Un caso frecuente: el `<section>` interno de varios bloques trae su propio fondo. Para pintar
una banda de color a todo el ancho hay que anular ese fondo (`background: transparent`) en
la regla de la banda.

## 4. Variantes de un bloque: estilos de bloque

Cada bloque tiene un campo "Estilo" en su engranaje del editor. Las opciones las declara el
proyecto en los ajustes (`<proyecto>/settings.py`), con la clave del bloque; Orion siempre suma
"Estándar" primero y el editor no ve el campo mientras haya una sola opción:

```python
ORION_BLOCK_STYLES = {
    "hero": [("split", "Imagen al costado")],
    "cards": [("oscuro", "Banda oscura")],
}
```

El estilo elegido llega al CSS de dos maneras:

- La envoltura del bloque lleva `data-block-style="oscuro"` (el estándar no lo lleva), útil
  para una banda de color: `[data-block-style="oscuro"] { background: #0f172a; }`.
- Los templates de Orion agregan la clase `block-<clave>--<estilo>`, por ejemplo
  `block-hero--split`.

Cambiar la lista no requiere migraciones, y un bloque cuyo estilo se quitó se muestra con el
estándar.

### Apariencia de un bloque: lo que cambia el editor sin código

Todo bloque de contenido trae, en su engranaje, cinco campos opcionales: **color de fondo**,
**color del texto**, **tamaño del título** (un número en píxeles) y **espacio arriba y abajo**
(compacto, normal, amplio). Vacíos, el bloque se ve como siempre. Orion los pone en la
envoltura del bloque (`style="--block-bg:…;--block-ink:…"` y los atributos `data-bg`,
`data-ink`, `data-title-size` y `data-spacing`) y su CSS (fuera de `@layer`) los aplica:

- con un fondo y sin color de texto, el texto se elige solo, claro u oscuro, según el
  contraste;
- el color del texto también llega al texto enriquecido (`prose`) y a las utilidades `text-ink`;
- un bloque cuya sección pinta su propio fondo (la portada, las cifras) lo deja transparente
  para que se vea el color elegido;
- el tamaño del título va de 16 a 120 px y se aplica en `rem` (píxeles / 16, variable
  `--block-title-size`): con el tamaño de letra normal el número es exacto, y con el ajuste de
  tamaño de letra de Apariencia o la preferencia del navegador escala con el resto. En pantallas
  angostas un título grande se achica solo, sin bajar de 32 px, para no desbordarse. Los valores
  guardados antes (chico, mediano, grande) se leen como 24, 36 y 52 px y quedan como número al
  volver a guardar la página;
- el tamaño del título es solo visual: no cambia el nivel del encabezado;
- el **tamaño del texto** (12 a 32 px, también en `rem`, variable `--block-text-size`) afecta el
  texto de lectura: párrafos, citas, pies de foto, términos y listas del texto con formato. No
  cambia títulos, antetítulos, botones ni las cifras grandes (clase `orion-figure`);

Excepciones conocidas: la **llamada a la acción** y la **cuenta regresiva** son una tarjeta con
su propio fondo oscuro, así que el color elegido se ve alrededor de la tarjeta y ella conserva
sus colores.

**Desde la vista previa.** En el editor de páginas, un clic sobre un bloque de la vista previa lo
resalta y abre un panel con esos campos y "Quitar la apariencia". El panel escribe en el
formulario de la página: la vista previa se actualiza, el borrador se guarda como con cualquier
edición (autoguardado incluido) y nada se publica hasta publicar. No aparece en pantallas
angostas, en la vista previa abierta en otra pestaña, en la compartible ni en el sitio.

**Lo que elige el editor gana al diseño del proyecto.** Las reglas de apariencia llevan
`!important` a propósito: un fondo, un color de texto, un tamaño de título o un espacio elegidos
para un bloque ganan al CSS del proyecto para ese bloque, incluso a un estilo propio
(`.block-hero--portada h1 { … }`) y a un texto que fija su color (`text-white`). Un bloque sin
valores conserva el diseño del proyecto tal cual. Si un proyecto no quiere que se pisen ciertos
bloques, no debe ofrecerlos en la página o debe decirlo a quien edita.

## 5. Imágenes: tamaños y recortes

Los templates muestran las imágenes con medidas con nombre (`hero`, `image`, `image_text`,
`gallery`, `card`, `logo`, `article`, `site_logo`). `card`, que usan las tarjetas y los pasos,
**recorta a 8:5** en el servidor: una ilustración o un logo se corta. Para esos casos, declarar
una medida sin recorte y usarla en el template:

```python
ORION_IMAGE_SIZES = {
    "ilustracion": {
        "filters": "width-{480,800}",
        "sizes": "(min-width: 48rem) 33vw, 100vw",
    },
}
```

```django
{% load orion_core %}
{% responsive_image item.image "ilustracion" alt=item.title %}
```

Al cambiar `ORION_IMAGE_SIZES` hay que generar los recortes de las imágenes que ya estaban
cargadas:

```bash
pipenv run manage orion_generate_renditions
```

En el bloque Tarjetas, la opción de mostrar las imágenes completas, sin recortar, resuelve
buena parte de estos casos sin una medida nueva.

## 6. Cambiar el HTML de un bloque o del encabezado

Un template de Orion se reemplaza creando uno con el mismo nombre dentro de `templates/` del
proyecto:

| Para cambiar | Crear |
|---|---|
| Un bloque | `templates/orion/blocks/<clave>.html` (por ejemplo `hero.html`, `cards.html`) |
| El encabezado | `templates/orion/includes/header.html` |
| El pie | `templates/orion/includes/footer.html` |

Un template con el mismo nombre dentro de una app del proyecto **no** alcanza: las apps de
Orion van antes en `INSTALLED_APPS` y su template se encuentra primero. Las clases de Tailwind
que use el template nuevo las compila `css-build`.

Antes de reemplazar un template entero, probar si un estilo de bloque con CSS alcanza.

## 7. Movimiento

`ORION_BLOCK_REVEAL = True` hace que los bloques, salvo el primero, aparezcan con un fundido al
entrar en pantalla. Viene apagado y el contenido nunca queda oculto sin JavaScript. Todo
movimiento propio respeta `prefers-reduced-motion` y, si se repite, se puede pausar.

## 8. Qué revisar al terminar

Abrir el sitio a 390 y a 1280 px recorriendo la página entera (las imágenes perezosas no
cargan si solo se mira el principio), y comprobar el contraste del texto sobre fotos y el
orden de los títulos. El detalle está en [Trabajar con IA](trabajar-con-ia.md#5-qué-revisar-siempre-a-mano).
