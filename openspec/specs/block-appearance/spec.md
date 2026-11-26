# block-appearance Specification

## Purpose
Define los campos de apariencia que cada bloque de contenido ofrece al editor (fondo, color de texto, tamaño del título y espacio vertical) y cómo se aplican a la página.

## Requirements

### Requirement: Content blocks offer appearance fields
Todo bloque de contenido SHALL ofrecer, en su área de ajustes junto a Ancla, Estilo y Visible,
cinco campos opcionales: color de fondo, color de texto, tamaño del título en píxeles, tamaño
del texto en píxeles y espacio vertical (compacto, normal, amplio). Un campo vacío MUST
significar "como el diseño del sitio".

#### Scenario: Fields in the settings area
- **WHEN** el editor abre los ajustes de un bloque
- **THEN** ve los cinco campos de apariencia, vacíos, junto a los demás ajustes

### Requirement: A block without values looks as before
Un bloque que no tenga ningún valor de apariencia MUST renderizarse igual que antes de este
cambio, y el contenido ya guardado SHALL seguir siendo válido sin migrarse.

#### Scenario: Existing content
- **WHEN** se renderiza una página guardada antes de este cambio
- **THEN** su HTML no incluye ninguna marca de apariencia

### Requirement: Colors are validated
Los colores SHALL elegirse con un selector de color y ser hexadecimales de seis dígitos; un
valor distinto MUST rechazarse al guardar.

#### Scenario: Invalid color
- **WHEN** el cuerpo de una página incluye un fondo que no es hexadecimal
- **THEN** la validación del bloque falla y no se guarda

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

### Requirement: Readable text is chosen when only a background is set
Si un bloque tiene fondo y no color de texto, el texto SHALL elegirse solo, oscuro o claro,
según el contraste con el fondo.

#### Scenario: Dark background
- **WHEN** un bloque tiene un fondo oscuro y ningún color de texto
- **THEN** su texto se muestra claro

### Requirement: Appearance does not change the document outline
Los campos de apariencia MUST NOT alterar la estructura de encabezados, el orden de los
bloques ni su accesibilidad; el tamaño del título es solo visual.

#### Scenario: Large title
- **WHEN** un bloque usa un tamaño de título grande
- **THEN** su nivel de encabezado en el documento no cambia

### Requirement: Appearance fields stay in the collapsible settings area
Los campos de apariencia SHALL aparecer solo en el área de ajustes plegable del bloque, para
no alargar el formulario de contenido.

#### Scenario: Collapsed by default
- **WHEN** el editor abre un bloque
- **THEN** los campos de apariencia están dentro del área de ajustes, cerrada por defecto

### Requirement: The editor's choice wins over the site's and the project's design
Lo que el editor elige para un bloque (fondo, color de texto, tamaño del título, espacio
vertical) SHALL prevalecer sobre el CSS de Orion y del proyecto para ese bloque, incluidos un
estilo propio del proyecto y un texto que fije su color. Un bloque sin valores MUST conservar el
diseño del proyecto sin cambios.

#### Scenario: A project style for the block
- **WHEN** el proyecto define un tamaño y un color para los títulos de un bloque con una regla
  más específica y el editor elige un tamaño de título y un color de texto para ese bloque
- **THEN** el título se muestra con lo que eligió el editor

#### Scenario: Text that fixes its own color
- **WHEN** una sección fija el texto en blanco y el editor elige un color de texto
- **THEN** los títulos y párrafos del bloque usan el color elegido

#### Scenario: No values
- **WHEN** un bloque no tiene valores de apariencia
- **THEN** se ve con el diseño del proyecto, sin cambios

### Requirement: A chosen text color does not reach the buttons
El color de texto elegido para un bloque MUST NOT cambiar el color de los botones del bloque,
aunque el proyecto pinte el texto de un botón con la variable de color de texto del sitio.

#### Scenario: Button text in a block with a text color
- **WHEN** un bloque con un botón tiene un color de texto elegido y el proyecto colorea el
  texto del botón con la variable de color de texto del sitio
- **THEN** el título usa el color elegido y el botón conserva el color de texto del sitio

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

### Requirement: The text size is a number of pixels
Cada bloque de contenido SHALL ofrecer el tamaño de su texto como un número entero de píxeles
entre 12 y 32, opcional y aplicado de forma proporcional al tamaño de letra del sitio. Un valor
fuera de ese rango o que no sea un número MUST rechazarse al guardar.

#### Scenario: A size is written
- **WHEN** el editor escribe 20 como tamaño del texto y guarda, con el tamaño de letra normal
- **THEN** los párrafos del bloque se muestran a 20 px

#### Scenario: Out of range
- **WHEN** el editor escribe 8 o 60
- **THEN** el bloque muestra un error de validación y no se guarda

#### Scenario: The site's text size is larger
- **WHEN** el sitio usa el tamaño de letra grande y un bloque tiene 20
- **THEN** su texto crece en la misma proporción que el resto

### Requirement: The text size applies to reading text only
El tamaño del texto SHALL aplicarse a los párrafos, citas, pies de foto, términos y listas del
texto enriquecido del bloque, ganando al diseño del sitio y del proyecto. MUST NOT cambiar los
títulos, los antetítulos, los botones ni las cifras grandes.

#### Scenario: Paragraphs and rich text lists
- **WHEN** un bloque de texto con una lista tiene tamaño 22
- **THEN** sus párrafos y elementos de lista se muestran a 22 px

#### Scenario: Titles, buttons and figures
- **WHEN** un bloque con título, antetítulo, botón y cifras tiene tamaño 14
- **THEN** esos elementos conservan su tamaño

#### Scenario: No value
- **WHEN** un bloque no tiene tamaño del texto
- **THEN** se ve igual que antes
