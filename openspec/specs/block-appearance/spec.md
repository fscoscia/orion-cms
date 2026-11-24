# block-appearance Specification

## Purpose
Define los campos de apariencia que cada bloque de contenido ofrece al editor (fondo, color de texto, tamaño del título y espacio vertical) y cómo se aplican a la página.

## Requirements

### Requirement: Content blocks offer appearance fields
Todo bloque de contenido SHALL ofrecer, en su área de ajustes junto a Ancla, Estilo y Visible,
cuatro campos opcionales: color de fondo, color de texto, tamaño del título (chico, mediano,
grande) y espacio vertical (compacto, normal, amplio). Un campo vacío MUST significar "como
el diseño del sitio".

#### Scenario: Fields in the settings area
- **WHEN** el editor abre los ajustes de un bloque
- **THEN** ve los cuatro campos de apariencia, vacíos, junto a los demás ajustes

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
- **WHEN** un bloque tiene título grande y espacio amplio
- **THEN** su envoltura lo indica y el título es más grande y el bloque tiene más espacio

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
- **WHEN** un bloque usa título grande
- **THEN** su nivel de encabezado en el documento no cambia

### Requirement: Appearance fields stay in the collapsible settings area
Los campos de apariencia SHALL aparecer solo en el área de ajustes plegable del bloque, para
no alargar el formulario de contenido.

#### Scenario: Collapsed by default
- **WHEN** el editor abre un bloque
- **THEN** los campos de apariencia están dentro del área de ajustes, cerrada por defecto
