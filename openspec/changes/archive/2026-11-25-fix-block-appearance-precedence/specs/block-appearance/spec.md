## ADDED Requirements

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
