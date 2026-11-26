## ADDED Requirements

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

## MODIFIED Requirements

### Requirement: Content blocks offer appearance fields
Todo bloque de contenido SHALL ofrecer, en su área de ajustes junto a Ancla, Estilo y Visible,
cinco campos opcionales: color de fondo, color de texto, tamaño del título en píxeles, tamaño
del texto en píxeles y espacio vertical (compacto, normal, amplio). Un campo vacío MUST
significar "como el diseño del sitio".

#### Scenario: Fields in the settings area
- **WHEN** el editor abre los ajustes de un bloque
- **THEN** ve los cinco campos de apariencia, vacíos, junto a los demás ajustes
