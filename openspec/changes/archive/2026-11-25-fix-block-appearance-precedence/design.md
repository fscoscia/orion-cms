# Design

## Context

La apariencia por bloque (`add-block-appearance`) se aplicó con reglas de atributo sin
`!important` y con el color en el contenedor. El `project.css` de un proyecto carga después de
`orion.css`, con reglas de igual o mayor especificidad, y las utilidades como `text-white` en
la sección fijan su propio color; así que ganaban al editor. Comprobado en un navegador real
contra el CSS de ceamso: título a 32px blanco con "grande" y color elegidos.

## Goals / Non-Goals

**Goals:**
- Que la elección explícita del editor para un bloque se vea siempre.

**Non-Goals:**
- Cambiar qué campos ofrece cada bloque ni su guardado.
- Una forma de que un proyecto bloquee la apariencia de un bloque concreto.

## Decisions

1. **`!important` en las reglas de apariencia.** Es la forma más simple de que una elección
   explícita gane a cualquier especificidad del proyecto. Alternativas descartadas: subir la
   especificidad con selectores repetidos (frágil: un proyecto podría subirla más) y pedir a
   cada proyecto que ceda (rompe la promesa al editor).
2. **El color se aplica a los textos del bloque** (`h1..h6, p, li, blockquote, figcaption, dt,
   dd, summary`), no solo al contenedor, porque una utilidad `text-white` en una sección corta
   la herencia. Los botones y enlaces que fijan su color siguen siendo del diseño.
3. **Los botones conservan el texto del sitio.** Dentro del bloque se redefine `--color-ink`
   para que los textos lo sigan, y un proyecto puede usarlo en un botón (ceamso: `.orion-on-dark
   .orion-button--primary { color: var(--color-ink) }`). El valor del sitio se guarda aparte
   (`--orion-site-ink`, en `:root`) y `.orion-buttons` lo restaura. Alternativa descartada: no
   redefinir `--color-ink` y colorear solo los textos por etiqueta; deja sin seguir a los
   `span` y `div` que usan `text-ink`.
4. **Los bloques sin valores no se tocan**: las reglas dependen de los atributos `data-*`.

## Risks / Trade-offs

- **`!important` es difícil de anular desde un proyecto.** Es a propósito; solo aplica a bloques
  con valores elegidos por el editor.
- **Un color de texto elegido sobre una tarjeta oscura** (llamada a la acción, cuenta regresiva)
  puede quedar ilegible; es la excepción ya documentada.
