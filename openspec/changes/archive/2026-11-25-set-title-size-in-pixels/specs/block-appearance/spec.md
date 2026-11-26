## ADDED Requirements

### Requirement: The title size is a number of pixels
El tamaño del título de un bloque SHALL escribirse como un número entero de píxeles entre 16 y
120, opcional, y SHALL aplicarse de forma proporcional al tamaño de letra del sitio. Un valor fuera de ese rango o que no sea un número MUST rechazarse al guardar.

#### Scenario: A size is written
- **WHEN** el editor escribe 48 como tamaño del título y guarda, con el tamaño de letra normal
- **THEN** los títulos de ese bloque se muestran a 48 px en una pantalla ancha

#### Scenario: The site's text size is larger
- **WHEN** el sitio usa el tamaño de letra grande y un título tiene 48
- **THEN** el título crece en la misma proporción que el resto del texto

#### Scenario: Out of range
- **WHEN** el editor escribe 8 o 400
- **THEN** el bloque muestra un error de validación y no se guarda

### Requirement: Sizes saved as small, medium or large are still read
Un tamaño guardado antes como `small`, `medium` o `large` MUST seguir siendo válido, leerse
como 24, 36 y 52 píxeles, y guardarse como número cuando la página se vuelve a guardar, sin
migrar datos.

#### Scenario: Content saved before
- **WHEN** se renderiza o se edita un bloque guardado con tamaño `large`
- **THEN** el título se muestra a 52 px y el editor muestra 52 en el campo

### Requirement: A large title fits small screens
En una pantalla angosta el tamaño elegido MUST reducirse, sin bajar de 32 px, para que el
título no se desborde; un tamaño menor que ese se respeta tal cual.

#### Scenario: Phone width
- **WHEN** un título de 100 px se ve en una pantalla de 375 px de ancho
- **THEN** se muestra más chico que 100 px y la página no tiene desplazamiento horizontal

#### Scenario: Small size on a phone
- **WHEN** un título de 20 px se ve en una pantalla angosta
- **THEN** se muestra a 20 px

## MODIFIED Requirements

### Requirement: Content blocks offer appearance fields
Todo bloque de contenido SHALL ofrecer, en su área de ajustes junto a Ancla, Estilo y Visible,
cuatro campos opcionales: color de fondo, color de texto, tamaño del título en píxeles y
espacio vertical (compacto, normal, amplio). Un campo vacío MUST significar "como el diseño del
sitio".

#### Scenario: Fields in the settings area
- **WHEN** el editor abre los ajustes de un bloque
- **THEN** ve los cuatro campos de apariencia, vacíos, junto a los demás ajustes

### Requirement: Values are applied to the block wrapper
Los valores elegidos SHALL aplicarse a la envoltura del bloque como variables CSS y atributos
de datos, y las reglas de Orion SHALL usarlos para pintar el fondo y el texto, el tamaño del
título y el espacio vertical. Lo escrito en la página MUST salir solo de valores validados.

#### Scenario: Background and text
- **WHEN** un bloque tiene un fondo y un color de texto
- **THEN** su envoltura lleva esas variables y el bloque se ve con ellos

#### Scenario: Title size and spacing
- **WHEN** un bloque tiene un tamaño de título en píxeles y espacio amplio
- **THEN** su envoltura lo indica, el título se ve con ese tamaño y el bloque tiene más espacio

### Requirement: Appearance does not change the document outline
Los campos de apariencia MUST NOT alterar la estructura de encabezados, el orden de los
bloques ni su accesibilidad; el tamaño del título es solo visual.

#### Scenario: Large title
- **WHEN** un bloque usa un tamaño de título grande
- **THEN** su nivel de encabezado en el documento no cambia
