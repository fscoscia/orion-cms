# preview-appearance-panel Specification

## Purpose
Define el panel flotante con el que, desde la vista previa del editor de páginas, se cambia la apariencia de un bloque sin buscarlo en el formulario.

## Requirements

### Requirement: A block chosen in the preview opens its panel
En la vista previa del editor, hacer clic en un bloque SHALL resaltarlo y abrir un panel con el
nombre del bloque y sus campos de apariencia, con los valores que el formulario tiene en ese
momento.

#### Scenario: Click on a block
- **WHEN** el editor hace clic en un bloque de la vista previa
- **THEN** el bloque queda resaltado y se abre el panel con sus valores actuales

#### Scenario: Another block
- **WHEN** con el panel abierto hace clic en otro bloque
- **THEN** el panel pasa a ese bloque y muestra sus valores

#### Scenario: Click on a link inside a block
- **WHEN** hace clic en un botón o un enlace de un bloque
- **THEN** la vista previa no navega y se abre el panel de ese bloque

### Requirement: The panel writes into the page form
Cada cambio del panel SHALL escribirse en el campo correspondiente del bloque en el formulario,
de modo que la vista previa se actualice y la página registre cambios como con cualquier
edición, incluido el autoguardado del borrador. El panel MUST NOT publicar ni usar una vía de
guardado propia.

#### Scenario: A color is chosen
- **WHEN** el editor elige un color de fondo en el panel
- **THEN** el campo del bloque en el formulario tiene ese color y la vista previa lo muestra

#### Scenario: Not published
- **WHEN** el editor cambia valores en el panel y no publica
- **THEN** la página publicada no cambia

#### Scenario: Saving
- **WHEN** guarda el borrador después de usar el panel
- **THEN** la revisión tiene los valores elegidos

### Requirement: The panel can clear a block's appearance
El panel SHALL ofrecer una acción que deja vacíos todos los campos de apariencia del bloque.

#### Scenario: Clear
- **WHEN** el editor usa la acción de quitar en un bloque con valores
- **THEN** todos sus campos de apariencia quedan vacíos y el bloque vuelve al diseño del sitio

### Requirement: The panel survives the preview refreshing
El panel SHALL seguir abierto, sobre el mismo bloque y con el resaltado, cuando la vista previa
se vuelve a dibujar; si el bloque ya no existe MUST cerrarse.

#### Scenario: Refresh
- **WHEN** la vista previa se actualiza tras un cambio
- **THEN** el panel sigue abierto y el bloque resaltado

#### Scenario: Block removed
- **WHEN** el editor elimina del formulario el bloque del panel
- **THEN** el panel se cierra

### Requirement: The panel exists only in the editor's preview
El panel y los identificadores de bloque MUST limitarse a la vista previa; el sitio público
SHALL verse y servirse igual que antes, y la vista previa compartible y la abierta en otra
pestaña MUST NOT permitir cambiar nada.

#### Scenario: Public page
- **WHEN** un visitante pide una página publicada
- **THEN** su HTML no incluye identificadores de bloque ni el script del panel

#### Scenario: Shared preview
- **WHEN** alguien abre un enlace de vista previa compartible y hace clic en un bloque
- **THEN** no aparece ningún panel ni cambia nada

### Requirement: The panel is accessible and translated
El panel SHALL operarse con teclado, cerrarse con Escape y con un botón visible, tener cada
campo con su etiqueta y mostrar sus textos en el idioma del admin.

#### Scenario: Escape
- **WHEN** el foco está en el panel y se pulsa Escape
- **THEN** el panel se cierra y se quita el resaltado

#### Scenario: Spanish admin
- **WHEN** el admin está en español
- **THEN** el panel muestra sus etiquetas en español

### Requirement: Narrow screens keep the form
En pantallas angostas, donde el editor alterna entre formulario y vista previa, el panel MUST
NOT mostrarse; los campos siguen en los ajustes de cada bloque.

#### Scenario: Phone
- **WHEN** el editor hace clic en un bloque de la vista previa en un teléfono
- **THEN** no se abre el panel
